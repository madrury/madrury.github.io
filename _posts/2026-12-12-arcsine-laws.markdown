---
layout: post
title:  "Who's Ahead? The Arcsine Law"
abstract: "Between two evenly matched players, the score tends to end up near a tie, yet the most likely outcome is that one player leads the whole time."
date:   2026-12-12
categories: statistics
---

## Simple Coinflip Games

When I was young, people carried around small metal disks in their pocket. The main use of these disks was to exchange with merchants for goods and services: you could trade one disk for a candy bar, and if the merchant accumulated a lot of disks they could in turn use them to pay their rent. These disks are called **coins**, they are thin and very close to circular.

The coin has two sides, and each side is conventionally called a **face**, because one or the other of them literally has someone's face printed on it. The face with a face on it (two different senses of the word "face"!) is conventionally called **heads**, and the other is conventionally called **tails**. The American quarter dollar is a pleasant size and weight, has a picture of [George Washington](https://en.wikipedia.org/wiki/George_Washington) on the heads side, and has some random picture on the tails side (it varies according to when the coin was manufactured).

Coins have off-label uses. Because they are thin circular disks, they can be thrown into the air off your thumb where they will tumble in an arc. When caught, one or the other sides of the coin will be facing upwards. It is a basic fact of physics that each side ends up facing upwards (about) half the time. This is called **flipping** the coin, the whole process is a **coinflip**.

This makes them good for making choices between two options when you are stuck between them: assign each option to one face of the coin, then flip the coin, whichever side results is the choice made. If you do so, and find yourself disappointed, then your true preference is revealed. Either way, you have your decision.

Another use for flipping a coin, which this essay does not endorse aside from its statistical study, is **gambling**. The simplest case is a bet between friends on a single coinflip: heads you give me a dollar and tails you get mine. This gets boring fast, so we quickly try to invent more interesting bets, we flip the coin over and over and bet on various properties of the entire **sequence**. This is still not so interesting, and it's arguable that the account of people betting on flipping coins is fictional, but it serves a purpose: it is the simplest possible account of a "game" between two evenly matched players. There is no need to account for player skill, besides magicians who skillfully *pretend* to flip a coin, there is no influence of the skill of the flipper on the outcome. If we want to study evenly matched games, coinflips are an evocative playground.

This essay is about patterns that emerge in sequences of coin flips, or equivalently and more usefully, patterns that emerge in sequences of games between evenly matched players. It may be surprising that there are any patterns at all to find, a single coin flip is perfectly random and its outcome unknowable. But it is so, there *are* interesting patterns to find.

### Simple Random Walk

Let's take a look at a single sequence of coin flips:

![A single simple random walk of 50 steps, with each step labeled H or T]({{ site.url }}/img/arcsine-single-walk.png){: .center-img}

This sort of plot is called a **simple random walk**, the image in mind is that as you read left to right the line "walks" up and down at random. It's really a visual representation of a repeated coin flipping game. Each tick on the horizontal axis is a single coin flip, and the value we track on the vertical axis is *how many more heads than tails we've seen so far*.

We've annotated the horizontal axis with the outcome of the flip, and you can check that:

- Each time we flip `H` the line goes up one tick.
- Each time we flip `T` the line goes down one tick.

This is a single example of what true randomness looks like, the flip here is equally likely to go heads or tails, there is *no bias* towards one or the other outcome. If you were presented with such a plot, would you believe this is so? The line meanders upwards, it tempts the conclusion that `H` is more likely than `T`, it's not.

### Simple Random Walks (Plural)

There's not much use looking for clear patterns in a single random walk, it's much more productive to look for patterns in *aggregates*. This is a general truth about randomness, a single random event is very difficult to draw meaningful conclusions from, but aggregates are often more interesting.

![500 simple random walks of 100 steps each, fanning out from zero]({{ site.url }}/img/arcsine-many-walks.png){: .center-img}

Here we show 500 repetitions of a coin flip game. In each of the 500 repetitions we flip the coin 100 times. The original single sequence of flips is highlighted in *orange*, that's just to orient us; it's an extended version of our original game[^fifty-flips].

This takes some getting used to, there are always two numbers in play:

- The number of times we flip the coin in a single game (here: 100).
- The number of times we repeat the entire game (here: 500).

In all, we've flipped the coin 50,000 times in this plot, grouped into "games" of 100 flips each.

Here we see some interesting patterns, notably a characteristic "fanning out" of the paths. The center of the fan seems to be more dense, and the outer folds of the fan are thinner (fewer paths).

We can annotate the plot with counts: how many paths end up at the various totals at the final flip?

![The same 500 random walks, annotated with the number of walks ending at each final score]({{ site.url }}/img/arcsine-many-walks-counts.png){: .center-img}

The patterns in the numbers are as anticipated:

- The edges of the fan have a very small, single digit, number of paths that end there.
- The center of the fan is much more dense, many paths end up at the same place.

It's hard to spot patterns in a list of numbers, so there's a better way to visualize this data, here's a *histogram*:

![The 500 random walks beside a histogram of their final scores]({{ site.url }}/img/arcsine-many-walks-histogram.png){: .center-img}

This shows more clearly the tendencies of the fan. The bars in the middle, with an endpoint near zero, are larger, and those at the extremes are shorter. Many more paths tend to end up near where they started than at an extreme. We've colored one bar *orange*, that's the bucket our original path falls into. It's a bit to the right of center, but not far off into the extreme.

It would be ambitious to expect that much more can be confidently said than this sort of *qualitative* inference. But, miraculously, if we crank up the number of repetitions of the game to an extreme number, a very stable and remarkable pattern emerges:

![50,000 random walks beside a histogram of their final scores, with a normal curve overlaid]({{ site.url }}/img/arcsine-normal-law.png){: .center-img}

At 50,000 repetitions of the game we find a beautiful pattern. The histogram assumes a perfect and symmetric form, the **normal law**.

This is the first, and still the primary, example of a pattern emerging from randomness. It was discovered by [Abraham de Moivre](https://en.wikipedia.org/wiki/Abraham_de_Moivre), who wrote one of the first textbooks on probability, [The Doctrine of Chances](https://en.wikipedia.org/wiki/The_Doctrine_of_Chances) (1718). In 1733 he deduced a formula for the resulting shape, which has stood the test of centuries as the **normal distribution** (less formally, the **bell curve**).

De Moivre's formula is familiar to anyone who sat through a statistics class in university. In our case, the formula for the orange curve (in games out of 100) is:

$$
y = \frac{20}{\sqrt{2 \pi}} e^{-x^2 / 200}
$$

Is there any utility to this? Very much, it's the basic pattern that all of modern statistics draws inspiration from.

For example, suppose we wanted to sort out something like: in our original game of 50 flips we ended up flipping heads 28 times, that's 6 more heads than tails, a noticeable imbalance. How unexpected is this? The normal law allows us to make good sense of this question, it completely describes what happens "on average", so we can ask it:

> Out of 100 games, how many times would we expect to get such an imbalance?

The answer is visually evident in a plot like the one above: it's the height of the normal curve at our final score. Here's that plot for our 50 flip game:

![The original 50 step walk beside the normal curve, with the height at a final score of 6 marked]({{ site.url }}/img/arcsine-expected-endpoint.png){: .center-img}

The rough answer is about 8 out of 100. Is this unexpected? Well, no, if we asked:

> Out of 100 games, how many times would we expect to observe a tie?

The answer is about 11. The trouble is how we pose the question: "how often does this or that thing happen exactly, on the nose". Whenever we ask whether so and so happens on the nose, if there's a lot of possibilities, we'll always get a small answer. The conventional fix is to ask how often such and such a thing happens *or something even more extreme*. That is, the better question is:

> Out of 100 games, how many times would we expect to get an imbalance of 6 or more heads over tails?

This sort of thing is the domain of calculus, geometrically we're asking for an *area* under the normal curve. It's easy these days to ask a computer to calculate this area, classical textbooks tabulated the values of the function for the computerless readers.

Anyway, that area looks like this[^continuity]:

![The normal curve with the area to the right of a final score of 6 shaded]({{ site.url }}/img/arcsine-tail-area.png){: .center-img}

The answer this time is about 24, so roughly 1 in 4 of the cases. So there's *some* evidence we've observed something notable, but it's not super strong.

## Time Ahead

Alright, so our final score gives some *weak* evidence that our sequence of flips was extreme, but we're not so confident. Maybe we should look for more solid evidence.

There's another quality of our sequence that *is* extraordinary, and needs no fancy analysis to present:

![The original 50 step walk, which never drops below zero, with the time spent positive highlighted]({{ site.url }}/img/arcsine-never-behind.png){: .center-img}

**Heads never fell behind!**

Imagine you play a game of skill between yourself and another player, chess, Magic: the Gathering, DOTA, whatever. You play 50 games and keep track of your relative record against the opponent. You never fall behind, the whole time, for all 50 games, you have at least as many wins as your opponent. Fifty games is a sizable number, so **this seems like good evidence that you're the stronger player.**

Let's look into this. From the perspective of the final score, we ended 6 points ahead. We've already determined how likely it is that we end with this positive a record in the scenario where the game is *evenly matched*. It's our 24% figure from before. To put a point to it:

*In an evenly matched game of skill between you and another player, over 50 games, there is a 24% chance that the score difference will be 6 or better in your favor.*

That doesn't seem like strong evidence to deduce that the game is *not* evenly matched. If it had been like, a 1% chance, well that's quite a bit more unlikely in the evenly matched case. It would probably not be so that things are equal; more likely, we are just the better player.

But from the perspective of *we never fall behind, the entire time, over all 50 games*, that seems rather unlikely. But, is it?

Let's imagine we played the game repeatedly, and measured what proportion of the time we are ahead. Here are six such games, we've highlighted the horizontal axis in blue at the times we lead the game:

![Six random walks, each with the stretches spent at or above zero highlighted and labeled with the proportion of time positive]({{ site.url }}/img/arcsine-six-games.png){: .center-img}

Let's ignore all the other information except the proportion of times we're ahead (more precisely, not behind). Here are 50 such games, with the time we lead annotated:

![Fifty games, one per row, showing the stretches where we lead and the proportion of time positive]({{ site.url }}/img/arcsine-time-ahead-unsorted.png){: .center-img}

Alright, that's a mess, let's sort the rows so that we run from 0% to 100%:

![The same fifty games, sorted by proportion of time positive]({{ site.url }}/img/arcsine-time-ahead-sorted.png){: .center-img}

Things are already a bit surprising here, there are a whole *eight* full games where we never fall behind the opponent, and **five** where the opponent never falls behind us. That's *over a quarter* of all the games.

Same as before, we can crank up the number of full games and plot a histogram to get a stable picture:

![Histogram of the proportion of time positive over 20,000 games of 50 flips, tallest at 0% and 100%]({{ site.url }}/img/arcsine-time-positive-histogram.png){: .center-img}

This is a surprising result. We argued **intuitively** that between evenly matched players, one never falling behind the whole game is a rare event. In fact, this is the **most likely outcome**. Even weirder, **both of the following statements are true**:

- In a sequence of games between two evenly matched players, the most likely outcome is that one or the other leads the entire time.
- In a sequence of games between two evenly matched players, the most likely outcome is a tie score.

In fact, these two outcomes are **equally likely**. That's a shocking theorem, equating the chance of something that seems pedestrian and usual, to the chance of something that seems extreme at first glance.

William Feller, in his classic textbook on probability theory, put it so:

> We shall encounter theoretical conclusions which not only are unexpected but actually come as a shock to intuition and common sense.

And, yah.

Let's investigate a bit more, we can push this further.

When we cranked up the number of games, a very beautiful stable shape emerged (the normal law). A similar thing happens here, if we also let each game run longer and longer:

![Histograms of the proportion of time positive for games of 50, 250, and 1,250 flips]({{ site.url }}/img/arcsine-time-positive-lengths.png){: .center-img}

The histograms stabilize to a specific shape, this is **Lévy's arcsine law**.

![The same three histograms with the arcsine density overlaid]({{ site.url }}/img/arcsine-law-fit.png){: .center-img}

The shape of the orange curves above is given by the formula:

$$
y = \frac{1}{\pi \sqrt{p(1 - p)}}
$$

This is called the *arcsine distribution*[^arcsine-name]. The arcsine law says that in a very long sequence of games between evenly matched players, the proportion of time a select player is ahead in games follows the arcsine curve.

We can get a heuristic for the time each player in an evenly matched game is expected to lead by disecting the arcsine law into parts. Probably the most revealing dissection is into quarters:

![Quartiles of the Arcsine Distribution]({{ site.url }}/img/arcsine-quarters.png){: .center-img}

Each orange vertical cut segments off a quarter of the area. This means that a specific player is expected to lead about 85% of the time in a quarter of long sequences of games. If we take either of the two players, in about **half** of the games one or the other player will lead over 85% of the time!

The law was discovered by [Paul Lévy](https://en.wikipedia.org/wiki/Paul_L%C3%A9vy_(mathematician)) in 1939 in a more sophisticated setting. The version we're discussing here that arises from evenly matched games was discovered and dissected by [William Feller](https://en.wikipedia.org/wiki/William_Feller) and [Kai Lai Chung](https://en.wikipedia.org/wiki/Chung_Kai-lai) in 1949. Feller and Chung gave *exact* formulas for the height of the blue bars, and Feller included this computation as the *third chapter* in his beloved series of textbooks, a challenging read.

The comparison between the normal and arcsine laws is striking.

The normal law says the final score difference eventually assumes a bell shape centered at a tie, the arcsine law says the time one player is ahead accumulates at the extremes.

![Side by side histograms: final score difference is bell shaped, proportion of time positive piles up at the extremes]({{ site.url }}/img/arcsine-normal-vs-arcsine.png){: .center-img}

That these two laws are both true and real is unsettling. We must be cautious in what we conclude from data, events that seem extraordinary may in fact be the common case. It is notoriously difficult to reason intuitively about random sequences of events. Feller put it well:

> [...] commonly accepted notions concerning chance fluctuations are without foundation and that implications of the law of large numbers [ed: that in the long run, heads and tails even out, a weaker version of the normal law] are widely misconstrued.

The code for the simulations and figures in this essay is in the [arcsine-laws](https://github.com/madrury/arcsine-laws) repository.

[^fifty-flips]: Which we stopped at 50 flips so as not to clutter the plot.

[^continuity]: We start the area a little to the left of the point 6 because in 50 coin flips, the difference between heads and tails must be even; but the normal law is a continuous approximation and assumes the outcome can assume any value. This is called a *continuity correction* and is not so important here.

[^arcsine-name]: The *arcsine* naming is maybe not transparent from the formula. The name comes from the *integral*:

    $$
    P(\text{proportion} \leq x) = \int_{0}^x \frac{dp}{\pi \sqrt{p(1 - p)}} = \frac{2}{\pi} \arcsin( \sqrt{x} )
    $$
