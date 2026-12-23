# Deriving the floor: Floor = m + U/3

## Setup

Bid on a face from 2 to 6 while 1s are wild.

- **m** = matching dice in your own cup: dice showing the bid face, plus your wild 1s.
  You can see these, so m is known exactly.
- **U** = unseen dice in everyone else's cups.
- **X** = matching dice among those U unseen dice. This is the unknown.
- **T = m + X** = total matching dice on the table. A bid of quantity q is true
  exactly when T ≥ q.

## Step 1: one unseen die matches with probability 1/3

An unseen die matches your bid face in two ways: it shows the face itself
(probability 1/6), or it shows a wild 1 (probability 1/6). These are mutually
exclusive, so:

$$P(\text{one unseen die matches}) = \frac{1}{6} + \frac{1}{6} = \frac{1}{3}$$

## Step 2: expected unseen matches are U/3

Write X as a sum of indicator variables, one per unseen die:

$$X = I_1 + I_2 + \dots + I_U, \qquad E[I_i] = \frac{1}{3}$$

By linearity of expectation — which needs no independence assumption:

$$E[X] = \sum_{i=1}^{U} E[I_i] = U \cdot \frac{1}{3} = \frac{U}{3}$$

## Step 3: add your known matches

$$E[T] = E[m + X] = m + E[X] = m + \frac{U}{3}$$

That expected total is the **floor**:

$$\boxed{\text{Floor} = m + \frac{U}{3}}$$

## What the floor is — and is not

- It is an **expected value**, not a minimum and not a guarantee. The actual
  total varies around it: X ~ Binomial(U, 1/3), so
  Var(X) = U · (1/3) · (2/3) = 2U/9 and SD(X) = √(2U/9).
  On a fresh 4-player table (U = 15) the standard deviation is about 1.83 dice.
- The exact probability that a bid q is true is P(X ≥ q − m), which is what the
  probability matrix tabulates and notebook 04 derives by Monte Carlo.
- Because dice are discrete, a bid exactly at an integer floor is somewhat
  better than a coin flip. Example: 4 players, m = 3, U = 15, floor = 8.
  Bid 8 is 59.59% true; bid 9 drops to 38.16%. One die crosses the line.

## Worked example

Four players, five dice each. Your cup: 4, 4, 1, 2, 6. Bidding 4s, your matches
are the two 4s plus the wild 1, so m = 3. The other three cups hold U = 15 dice.

$$\text{Floor} = 3 + \frac{15}{3} = 8$$

Expect about 8 fours (counting wilds) on the table: 3 you can see, 5 expected
among the unseen dice.

## When wilds die (叫齋)

If someone bids 1s (叫齋), wilds stop counting. An unseen die then matches only
by showing the face itself, probability 1/6, and m counts only your actual
dice of the face. The same derivation gives:

$$\text{Floor}_{\text{叫齋}} = m + \frac{U}{6}$$

## Assumptions

Fair dice; 1s wild and live; bid face 2–6; m includes your wild 1s; U is the
current number of unseen dice (it shrinks as players lose dice); and no
information taken from earlier bids. Bidding signals shift the true expectation
away from the floor — see notebook 03.
