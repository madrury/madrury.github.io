---
layout: post
title:  "The Improbability of the Real"
abstract: In an evenly matched game of skill each player should expect to lead half of the time, so never falling behind your opponent feels like proof that you are a better player. It is not; in the most common cases one or the other player will lead almost the entire time.
date:   2026-12-12
categories: statistics
scripts:
  - /js/random-walk-animation.js
---

In this essay we discuss sequences of games between evenly matched players. Our goal is to describe a statistical law, Lévy's arcsine law, which governs how long each player stays in the lead. The law's shape is unusual, and seems in tension with another statistical law: the normal law for the final score. The arcsine law says a record that looks dominant is only weak evidence that one is the better player.

The code for creating the simulations and plots included in this essay is [here](https://github.com/madrury/arcsine-laws).

## Coinflips

When I was young, people carried around small metal disks in their pocket. The main use of these disks was to exchange with merchants for goods and services: you could trade one disk for a candy bar, and if the merchant accumulated a lot of disks they could in turn use them to pay their rent. These disks are called **coins**, they are thin and very close to circular.

The coin has two sides, and each side is conventionally called a **face**, because one or the other of them literally has someone's face printed on it. The face with a face on it (two different senses of the word "face"!) is conventionally called **heads**, and the other is conventionally called **tails**. The American quarter dollar is a pleasant size and weight, has a picture of [George Washington](https://en.wikipedia.org/wiki/George_Washington) on the heads side, and has some random picture on the tails side (it varies according to when the coin was manufactured).

Coins have off-label uses. Because they are thin circular disks, they can be thrown into the air off your thumb where they will tumble in an arc. When caught, one or the other sides of the coin will be facing upwards. It is a basic fact of physics that each side ends up facing upwards (about) half the time. This is called **flipping** the coin, the whole process is a **coinflip**.

This makes coins useful for gambling[^gambling]. The simplest case is a bet between friends on a single coinflip: heads you give me a dollar and tails you get mine. This gets tedious quickly, so we may try to invent more interesting bets: we flip the coin over and over and bet on various properties of the entire **sequence**. 

<div class="walk-animation" data-steps="10" data-interval="1000"></div>

It's arguable that the account of people betting on flipping coins is fictional, but it does serve a purpose: it is the simplest possible example of a "game" between two **evenly skilled players**. There is no need to account for player skill since the coin comes up heads or tails equally likely regardless of the intent of the flipper[^magicians]. If we want to study evenly matched games, coinflips are an evocative playground.

## A Simple Random Walk

Let's take a look at a single sequence of coin flips:

![A single simple random walk of 50 steps, with each step labeled H or T]({{ site.url }}/img/arcsine-single-walk.png){: .center-img}

This sort of plot is called a **simple random walk**, it's a visual representation of a sequence of coin flipping games[^game-vs-sequence]. The image in mind is that as you read the plot left to right the line "walks" up and down at random. Each tick on the horizontal axis is a single coin flip, and the value we track on the vertical axis is *how many more heads than tails we've seen so far*.

We've annotated the horizontal axis with the outcome of the flip, and you can check that:

- Each time we flip `H` the line goes up one tick.
- Each time we flip `T` the line goes down one tick.

This is a single example of what true randomness looks like. The flip here is equally likely to go heads or tails, there is *no bias* towards one or the other outcome; but if you were presented with such a plot, would you believe this is so? The line meanders upwards, it tempts the conclusion that `H` is more likely than `T`, it's not.

## Simple Random Walk**s**

There's not much use looking for clear patterns in a single random walk, it's much more productive to look for patterns in *aggregates*. This is a general truth about randomness, a single random event is very difficult to draw meaningful conclusions from, but interesting phenomena emerge in aggregates.

![500 simple random walks of 50 steps each, fanning out from zero, with shaded bands that widen like the square root of time]({{ site.url }}/img/arcsine-many-walks.png){: .center-img}

Here we show 500 sequences of coin flips. In each of the 500 sequences we flip the coin 50 times. The original single sequence of flips is highlighted in <span>orange</span>{: .orange}.

This takes some getting used to, there are always two numbers in play:

- The number of games in a single sequence; that is, how many times we flip the coin (here: 50).
- The number of sequences we observe (here: 500).

In all, we've flipped the coin 500 × 50 = 25,000 times in this plot, grouped into sequences of 50 flips each.

We see some interesting patterns here, notably a characteristic "fanning out" of the paths. The center of the fan seems to be more dense, and the outer folds of the fan are thinner (fewer paths). We've <span>shaded the background</span>{: .highlight-grey} here to emphasize the fanning out shape, which maybe seems familiar from algebra textbooks: the shaded region is shaped proportional to $$\sqrt{t}$$.

This fanning is an example of what we mean by a **statistical pattern**: it would never be evident in a single sequence, it is only when we take many paths together in aggregate that the fanning out pattern is observable.

To see another statistical pattern, we focus attention on the endpoints of all the paths. The end of each path sits at a certain height, which represents the difference between the number of heads and tails flipped. We can annotate the plot with counts at the edge of the fan: how many paths end up at the various totals after the final flip?

![The same 500 random walks, annotated with the number of walks ending at each final score]({{ site.url }}/img/arcsine-many-walks-counts.png){: .center-img}

The patterns in the numbers are as anticipated:

- The edges of the fan have a very small, single digit, number of paths that end there.
- The center of the fan is much more dense, many paths end up at the same place.

There's a better way to visualize this data than as a list of numbers, here's a *histogram*:

![The 500 random walks beside a histogram of their final scores]({{ site.url }}/img/arcsine-many-walks-histogram.png){: .center-img}

This shows more clearly the tendencies at the end of the fan. The bars in the middle which represent an endpoint near zero, are larger, and those at the extremes are shorter. Many more paths tend to end up near where they started than at an extreme. We've colored one bar <span>orange</span>{: .orange}, that's the bucket our original path falls into. It's a bit to the right of center, but not far off into the extreme.

It would be ambitious to expect that much more can be confidently said than this sort of *qualitative* inference. But, miraculously, if we crank up the number of sequences to an extreme number, a very stable and remarkable pattern emerges:

![50,000 random walks beside a histogram of their final scores, with a normal curve overlaid]({{ site.url }}/img/arcsine-normal-law.png){: .center-img}

This shows 50,000 sequences, each of 50 flips. The histogram assumes a perfect and symmetric form, the **normal law**.

This is the first, and still the primary, example of a pattern emerging from randomness. It was discovered by [Abraham de Moivre](https://en.wikipedia.org/wiki/Abraham_de_Moivre), who wrote one of the first textbooks on probability, [The Doctrine of Chances](https://en.wikipedia.org/wiki/The_Doctrine_of_Chances). In 1733 he deduced a formula for the histogram's eventual shape, in our case it's:


$$
y = \frac{20}{\sqrt{\pi}} e^{-x^2 / 100}
$$

We've used de Moivre's formula to draw the <span>orange</span>{: .orange} bell shaped curve.

## Statistical Inference

Is there any utility to all this? Very much, it's the basic pattern that supports statistical inference.

For example, suppose we wanted to sort out something like: in our original sequence of 50 flips we ended up flipping heads 28 times, that's 6 more heads than tails, a noticeable imbalance. How unexpected is this? The normal law allows us to make good sense of this question, it completely describes what happens "in distribution", so we can ask it:

{% include question.html content="Out of 100 sequences, how many times would we expect to get six more heads than tails?" %}

The answer is visually evident in a plot like the one below: it's the height of the normal curve at our final score. 

![The original 50 step walk beside the normal curve, with the height at a final score of 6 marked]({{ site.url }}/img/arcsine-expected-endpoint.png){: .center-img}

The rough answer is about 8 out of 100 times. 

Is this extreme of a score unexpected? Well, not so much, if we asked:

{% include question.html content="Out of 100 sequences, how many times would we expect to observe a tie?" %}

The answer is about 11, the height of the peak of the normal curve. The trouble is how we posed the question: "how often does this or that outcome happen exactly, on the nose". Whenever we ask whether so and so happens on the nose, if there's a lot of possibilities, we'll always get a small answer. The conventional fix is to ask how often such and such a thing happens *or something even more extreme*. That is, the better question is:

{% include question.html content="Out of 100 sequences, how many times would we expect to get an imbalance of 6 or more heads over tails?" %}

Geometrically we're asking for an *area* under the normal curve. It's straightforward these days to ask a computer to calculate this area, classical textbooks included a table of the various areas for computerless readers.

Anyway, the area corresponding to six or more heads over tails looks like this[^continuity]:

![The normal curve with the area to the right of a final score of 6 shaded]({{ site.url }}/img/arcsine-tail-area.png){: .center-img}

The answer this time is about 24, so roughly 1 in 4 of the cases. We can reasonably conclude that there's *some* evidence we've observed something notable, but it's not strong. We can maybe look again for a different sort of evidence.

## Never Falling Behind

There's another quality of our sequence that *is* self-evidently extraordinary:

![The original 50 step walk, which never drops below zero, with the time spent positive highlighted]({{ site.url }}/img/arcsine-never-behind.png){: .center-img}

{% include display.html content="**Heads never fell behind!**" %}

Imagine you play a game of skill between yourself and another player, Chess, Magic: the Gathering, DOTA, whatever. You play 50 games and keep track of your relative record against the opponent. You never fall behind, the whole time. For all 50 games, you have at least as many wins as your opponent. Fifty games is a sizable number, so **this seems like good evidence that you're the stronger player.**

Let's look into this. From the perspective of the final score, we ended 6 points ahead. We've already determined how likely it is that we end with this positive a record in the scenario where the players are *evenly matched*. It's our 24% figure from before. That's a pretty common occurrence, so we don't have strong evidence that our winning score is due to our stronger play. We just can't conclude anything about our strength of play over the opponent.

But from the perspective of *we never fell behind, the entire time, over all 50 games*, that seems rather unlikely if we're evenly matched. We would imagine the lead should pass back and forth in such a case. We're tempted to conclude that we're playing well.

We can use the same sort of analysis we applied to the final score to hopefully turn this into something quantitative. Let's imagine we play many sequences of 50 games, and measure what proportion of each sequence we spend ahead. Here are six such sequences, we've <span>highlighted the horizontal axis in blue</span>{: .highlight-blue} at the times we lead:

![Six random walks, each with the stretches spent at or above zero highlighted and labeled with the proportion of time positive]({{ site.url }}/img/arcsine-six-games.png){: .center-img}

Let's ignore all the other information except the proportion of times we're ahead (more precisely, not behind). The walks themselves clutter the plot and make it difficult to spot patterns. Here are 50 sequences, with the proportion of <span>time we're not behind</span>{: .highlight-blue} annotated:

![Fifty sequences, one per row, showing the stretches where we lead and the proportion of time positive]({{ site.url }}/img/arcsine-time-ahead-unsorted.png){: .center-img}

Alright, that's still a mess, let's sort the rows so that the annotations run from 100% to 0%:

![The same fifty sequences, sorted by proportion of time positive]({{ site.url }}/img/arcsine-time-ahead-sorted.png){: .center-img}

Things are already a bit surprising here, there are a whole **eight** sequences where we never fall behind the opponent, and **five** where the opponent never falls behind us. That's **over a quarter** of all the sequences.

Same as before, we crank up the number of sequences and plot a histogram, hoping for a stable picture. Below we sample 20,000 sequences of 50 games each:

![Histogram of the proportion of time positive over 20,000 sequences of 50 flips, tallest at 0% and 100%]({{ site.url }}/img/arcsine-time-positive-histogram.png){: .center-img}

This is a surprising pattern. We argued intuitively that between evenly matched players, one never falling behind the other over a whole sequence of games is a rare event. But in fact, these extremes are statistically the **most likely outcomes**. It's weird, but **both of the following statements are true**:

- In a sequence of games between two evenly matched players, the most likely outcome is that a specific player never falls behind the other.
- In a sequence of games between two evenly matched players, the most likely outcome is a tie score.

In fact, these two outcomes are **equally likely**. It's a shocking theorem, equating the chance of something that seems pedestrian and usual, to the chance of something that seems extreme.

To put this in the context of our example: the chance that a specific player never falls behind in 50 evenly matched games is about 11%, exactly the same as the chance of the sequence ending in a tie. That's not a long shot, it's about 1 in 9. The chance that one or the other player never falls behind is twice that, about 22%. An observer would see it a little more than one time in five, and may be tempted to mistakenly conclude that the leading player is much more skilled.

[William Feller](https://en.wikipedia.org/wiki/William_Feller), in his classic textbook on probability theory[^textbook], put it like this:

> We shall encounter theoretical conclusions which not only are unexpected but actually come as a shock to intuition and common sense.

## The Arcsine Law

We can push this further.

When we cranked up the number of games in a sequence and the number of sequences observed, a very beautiful stable shape emerged in the final difference in scores (the normal law). A similar thing happens here:

![Histograms of the proportion of time positive for sequences of 50, 250, and 1,250 flips]({{ site.url }}/img/arcsine-time-positive-lengths.png){: .center-img}

The proportion of time ahead histograms stabilize to a specific shape, this is **Lévy's arcsine law**:

![The same three histograms with the arcsine density overlaid]({{ site.url }}/img/arcsine-law-fit.png){: .center-img}

The shape of the <span>orange</span>{: .orange} curves that trace the histograms above is given by the formula:

$$
y = \frac{1}{\pi \sqrt{p(1 - p)}}
$$

This is called the **arcsine distribution**[^arcsine-name]. The arcsine law says that in a long sequence of games between evenly matched players, the proportion of time a select player is ahead follows the arcsine curve.

Dissecting the arcsine law into parts allows us to make a quantitative statement about the extent of time each of two evenly matched players is expected to lead. Probably the most revealing dissection is into quarters:

![Quartiles of the Arcsine Distribution]({{ site.url }}/img/arcsine-quarters.png){: .center-img}

Each vertical cut segments off a quarter of the area. This means that a specific player is expected to lead about 85% or more of the time in about a **quarter** of sequences. If we consider either of the two players, in about **half** of the sequences one or the other player will lead over 85% of the time! **It is entirely common that one player's performance over the other's looks dominant, even when the players are evenly matched**. Almost no conclusion about the relative skill of the two players can be drawn.

The arcsine law was discovered by [Paul Lévy](https://en.wikipedia.org/wiki/Paul_L%C3%A9vy_(mathematician)) in 1939 in a more sophisticated setting. The version we're discussing here that arises from evenly matched games was discovered and dissected by [William Feller](https://en.wikipedia.org/wiki/William_Feller) and [Kai Lai Chung](https://en.wikipedia.org/wiki/Chung_Kai-lai) in 1949. Feller and Chung gave *exact* formulas for the height of the histogram bars. Feller included this computation as the *third chapter* in his beloved series of textbooks, a challenging read.

## The Improbability of the Real

> “Who do you think is lying to us?” Shevek demanded.
>
> Placid, Bedap met his gaze. “Who, brother? Who but ourselves?”
>
> The sister planet shone down upon them, serene and brilliant, a beautiful example of the improbability of the real.[^dispossessed]

The normal law tells us that the final score difference eventually assumes a bell shape centered around a tie, while the arcsine law says the time one player is ahead concentrates at the extremes.

![Side by side histograms: final score difference is bell shaped, proportion of time positive piles up at the extremes]({{ site.url }}/img/arcsine-normal-vs-arcsine.png){: .center-img}

The law of large numbers says the proportion of heads in a sequence of evenly matched games approaches $$\frac{1}{2}$$, and it's very tempting to read that as "the lead should keep changing hands". But no, it's rather uncommon that the lead changes hands repeatedly, the common case is that the lead wanders away from the axis in one or the other direction. Ties get less and less likely as the sequence gets longer, a tie after 50 flips has probability about 11%, after 100 it's about 8%, and after 250 it's about 5%. Every change in lead must pass through an increasingly rare tie.

That the two laws are both true and real and in tension is unsettling. We must be cautious in what we conclude from data, events that seem extraordinary may in fact be the common case. It is notoriously difficult to reason intuitively about random sequences of events.

Feller's complete quote is:

> We shall encounter theoretical conclusions which not only are unexpected but actually come as a shock to intuition and common sense. They will reveal that commonly accepted notions concerning chance fluctuations are without foundation and that the implications of the law of large numbers are widely misconstrued.

I hope I've explained his meaning.

[^gambling]: I want to state very clearly: I don't endorse gambling. It is used here as intellectual and historical motivation only.

[^magicians]: Besides magicians who skillfully *pretend* to flip a coin to deceive an audience.

[^game-vs-sequence]: We'll use "game" throughout to refer to a single flip of a coin or single matched contest with a win/lose point gained/lost outcome. We'll use "sequence" to mean a procession of such games. The distinction is important to keep clear, and it's tempting to use "game" to refer to both concepts. We've gone for consistency.

[^continuity]: We start the area a little to the left of the point 6 because in 50 coin flips, the difference between heads and tails must be even; but the normal law is a continuous approximation and assumes the outcome can assume any value. This is called a *continuity correction* and is not so important here.

[^textbook]: *Introduction to Probability Theory and Its Applications, Volume I*, 3rd edition, chapter three.

[^arcsine-name]: The *arcsine* naming is maybe not transparent from the formula. The name comes from the *integral*:

    $$
    P(\text{proportion} \leq x) = \int_{0}^x \frac{dp}{\pi \sqrt{p(1 - p)}} = \frac{2}{\pi} \arcsin( \sqrt{x} )
    $$

[^dispossessed]: Ursula K. Le Guin, [The Dispossessed](https://en.wikipedia.org/wiki/The_Dispossessed). Shevek and Bedap live on Anarres, the twin planet of Urras, generations after their anarchist forebears went into exile there. Bedap argues that their society has quietly rebuilt the hierarchy it fled, and that no one has noticed.
