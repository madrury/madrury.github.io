#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Draft a blog post from a Jupyter notebook.

Writes a first draft of a post to _posts/, for editing by hand. Only the
mechanical parts of the translation are done here:

- Markdown cells are copied across, and code cells are dropped.
- Each `save_figure(fig, "name")` call in a code cell becomes an image line
  for img/name.png, at the position of that cell.
- Informal "(footnote: ...)" asides become kramdown footnotes. An aside
  standing as its own paragraph is attached to the end of the paragraph of
  prose before it.
- A leading "# Title" heading becomes the post's title.

The draft is a starting point: once the post has been edited, it is the
source of truth, not the notebook. So the script refuses to write if a post
with the same slug already exists in _posts/, whatever its date, unless
--force is given.

Usage
-----
    uv run scripts/notebook_to_post.py path/to/notebook.ipynb --slug my-post
"""

import argparse
import datetime
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

type Markdown = str
"""Markdown text, as it appears in the notebook or the post."""

type ImageName = str
"""File name of a figure in img/, without the .png extension."""

REPO_ROOT = Path(__file__).resolve().parent.parent

FOOTNOTE_OPENER = re.compile(r"\(footnote:\s*", re.IGNORECASE)
SAVE_FIGURE_CALL = re.compile(r"""save_figure\(\s*\w+\s*,\s*["']([\w.-]+)["']""")
TITLE_HEADING = re.compile(r"\A#\s+(.+?)\s*(?:\n|\Z)")
POST_FILE_NAME = re.compile(r"\A\d{4}-\d{2}-\d{2}-(.+)\.(?:markdown|md)\Z")


@dataclass
class Footnote:
    """A footnote collected from a "(footnote: ...)" aside.

    Attributes
    ----------
    label : str
        The kramdown label, as in [^label].
    text : Markdown
        The footnote's content. May run over several paragraphs.
    """

    label: str
    text: Markdown

    def render(self) -> Markdown:
        """The footnote's definition, with continuation lines indented."""
        first, *rest = self.text.split("\n")
        lines = [f"[^{self.label}]: {first}"]
        for line in rest:
            if line.strip():
                lines.append("    " + line)
            else:
                lines.append("")
        return "\n".join(lines)


@dataclass
class Draft:
    """A draft post, before rendering to a file.

    Attributes
    ----------
    title : str
        The post's title.
    body : Markdown
        The post's text, with footnote references in place.
    footnotes : list[Footnote]
        Footnote definitions, in order of reference.
    images : list[ImageName]
        Figures referenced by the body, in order.
    """

    title: str
    body: Markdown
    footnotes: list[Footnote]
    images: list[ImageName]

    def render(
        self,
        date: datetime.date,
        category: str,
    ) -> str:
        """The full post: front matter, body, then footnote definitions."""
        title = self.title.replace('"', '\\"')
        front_matter = "\n".join([
            "---",
            "layout: post",
            f'title:  "{title}"',
            'abstract: "TODO"',
            f"date:   {date.isoformat()}",
            f"categories: {category}",
            "---",
        ])
        sections = [front_matter, self.body]
        if self.footnotes:
            sections.append("\n\n".join(f.render() for f in self.footnotes))
        return "\n\n".join(sections) + "\n"


def read_cells(notebook: Path) -> list[dict]:
    """The cells of a notebook, as parsed JSON."""
    return json.loads(notebook.read_text())["cells"]


def cell_source(cell: dict) -> str:
    source = cell["source"]
    if isinstance(source, list):
        return "".join(source)
    return source


def image_line(name: ImageName) -> Markdown:
    return (
        f"![TODO alt text: {name}]"
        + "({{ site.url }}"
        + f"/img/{name}.png)"
        + "{: .center-img}"
    )


def cells_to_markdown(cells: list[dict]) -> tuple[Markdown, list[ImageName]]:
    """Join markdown cells, with an image line for each saved figure.

    Returns
    -------
    body : Markdown
        The joined text, blocks separated by blank lines.
    images : list[ImageName]
        The figures referenced, in order.
    """
    blocks = []
    images = []
    for cell in cells:
        source = cell_source(cell).strip()
        if cell["cell_type"] == "markdown" and source:
            blocks.append(source)
        elif cell["cell_type"] == "code":
            for name in SAVE_FIGURE_CALL.findall(source):
                blocks.append(image_line(name))
                images.append(name)
    return "\n\n".join(blocks), images


def split_title(body: Markdown) -> tuple[str, Markdown]:
    """Remove a leading "# Title" heading, returning the title and the rest."""
    match = TITLE_HEADING.match(body)
    if match is None:
        return "TODO", body
    return match.group(1), body[match.end():].lstrip("\n")


@dataclass
class FootnoteSpan:
    """Where a "(footnote: ...)" aside sits in the text.

    Attributes
    ----------
    start : int
        Index of the opening parenthesis.
    end : int
        Index just past the closing parenthesis.
    text : Markdown
        The aside's content, without the "(footnote:" opener and the
        closing parenthesis.
    """

    start: int
    end: int
    text: Markdown


def find_footnotes(body: Markdown) -> list[FootnoteSpan]:
    """Locate each "(footnote: ...)" aside, matching nested parentheses."""
    spans = []
    for opener in FOOTNOTE_OPENER.finditer(body):
        depth = 1
        i = opener.end()
        while i < len(body) and depth > 0:
            if body[i] == "(":
                depth += 1
            elif body[i] == ")":
                depth -= 1
            i += 1
        if depth > 0:
            line = body.count("\n", 0, opener.start()) + 1
            raise ValueError(f"Unclosed (footnote: ...) aside, at line {line} of the joined text.")
        text = body[opener.end():i - 1].strip()
        spans.append(FootnoteSpan(start=opener.start(), end=i, text=text))
    return spans


def is_standalone(
    body: Markdown,
    span: FootnoteSpan,
) -> bool:
    """Whether an aside is a paragraph of its own."""
    before = body[:span.start]
    after = body[span.end:]
    paragraph_start = before.rfind("\n\n")
    paragraph_end = after.find("\n\n")
    if paragraph_end == -1:
        paragraph_end = len(after)
    return (
        before[paragraph_start + 1:].strip() == ""
        and after[:paragraph_end].strip() in ("", ".")
    )


def attachment_point(
    body: Markdown,
    position: int,
) -> int:
    """Index just past the last paragraph of prose before a position.

    Image lines and headings are skipped, so a footnote that follows a
    figure attaches to the text leading into the figure.
    """
    blocks_end = position
    while True:
        text = body[:blocks_end].rstrip()
        block_start = text.rfind("\n\n") + 1
        block = text[block_start:].lstrip()
        if block == "":
            raise ValueError("A standalone footnote has no paragraph before it to attach to.")
        if block.startswith("![") or block.startswith("#"):
            blocks_end = block_start
            continue
        return len(text)


def convert_footnotes(body: Markdown) -> tuple[Markdown, list[Footnote]]:
    """Replace "(footnote: ...)" asides with kramdown footnote references."""
    spans = find_footnotes(body)
    footnotes = []
    for number, span in enumerate(spans, start=1):
        text = span.text
        if text[:1].islower():
            text = text[0].upper() + text[1:]
        if text[-1:].isalnum():
            text += "."
        footnotes.append(Footnote(label=str(number), text=text))

    # Work from the end, so edits leave earlier indices valid.
    for footnote, span in reversed(list(zip(footnotes, spans))):
        marker = f"[^{footnote.label}]"
        if is_standalone(body, span):
            end = span.end
            if body[end:end + 1] == ".":
                end += 1
            before = body[:span.start].rstrip()
            body = before + "\n\n" + body[end:].lstrip("\n")
            point = attachment_point(body, len(before))
            body = body[:point] + marker + body[point:]
        else:
            start = span.start
            while start > 0 and body[start - 1] == " ":
                start -= 1
            body = body[:start] + marker + body[span.end:]

    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    return body, footnotes


def draft_post(notebook: Path) -> Draft:
    """Translate a notebook into a draft post."""
    body, images = cells_to_markdown(read_cells(notebook))
    title, body = split_title(body)
    body, footnotes = convert_footnotes(body)
    return Draft(
        title=title,
        body=body,
        footnotes=footnotes,
        images=images,
    )


def existing_posts(
    slug: str,
    output: Path,
) -> list[Path]:
    """Posts that a new draft would clobber or duplicate.

    These are the posts in _posts/ with the same slug, whatever their date,
    since running again on a later day gives a new file name; and the output
    path itself, if it exists.
    """
    posts = []
    for path in sorted((REPO_ROOT / "_posts").iterdir()):
        match = POST_FILE_NAME.match(path.name)
        if match is not None and match.group(1) == slug:
            posts.append(path)
    if output.exists() and output.resolve() not in [p.resolve() for p in posts]:
        posts.append(output)
    return posts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("notebook", type=Path, help="The notebook to translate.")
    parser.add_argument("--slug", help="The post's slug. Defaults to the notebook's file name.")
    parser.add_argument("--date", type=datetime.date.fromisoformat, default=datetime.date.today(), help="The post's date, as YYYY-MM-DD. Defaults to today.")
    parser.add_argument("--category", default="statistics", help="The post's category. Defaults to statistics.")
    parser.add_argument("--output", type=Path, help="Where to write the post. Defaults to _posts/<date>-<slug>.markdown.")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing post.")
    args = parser.parse_args()

    slug = args.slug or args.notebook.stem
    output = args.output or REPO_ROOT / "_posts" / f"{args.date.isoformat()}-{slug}.markdown"
    clashes = existing_posts(slug=slug, output=output)
    if clashes and not args.force:
        print(f"A post for {slug!r} already exists:", file=sys.stderr)
        for path in clashes:
            print(f"    {path}", file=sys.stderr)
        print("Pass --force to write the draft anyway.", file=sys.stderr)
        return 1

    draft = draft_post(args.notebook)
    output.write_text(draft.render(date=args.date, category=args.category))

    print(f"Wrote {output}")
    print(f"  {len(draft.images)} images, {len(draft.footnotes)} footnotes")
    missing = [
        name for name in draft.images
        if not (REPO_ROOT / "img" / f"{name}.png").exists()
    ]
    if missing:
        print("  Not yet in img/ (run the notebook to save them):")
        for name in missing:
            print(f"    {name}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
