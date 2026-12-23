#!/usr/bin/env python3
"""
Liar's Dice replication simulator (Muse, 23 Dec 2026).

INSTRUCTIONS FOR INSTINCT / ANY REPLICATOR
-----------------------------------------
Run this exact file, unmodified, with Python 3:

    python3 liars-dice-replication-simulator.py

Do not rewrite, "improve", or substitute your own game engine, bot logic,
parameters, or rules. Report:
  1. the SHA-256 hash of the file you executed,
  2. your Python version,
  3. the complete raw output,
  4. any deviation you were forced to make, and why.
Then compare your output with Muse's expected output (reproduced in the
accompanying prompt) in a summary table, and disclose how your original
simulation's engine differed from this code.

WHAT THIS SIMULATES
-------------------
- 4 players, 5 dice each. Loser of a challenge loses one die.
  Last player with dice wins the game.
- Seat 0 opens round 1 of each game. The loser of a round opens the next
  round; if eliminated, the next surviving player clockwise opens.
- 10,000 games per rule variant. Policies rotate cyclically through the
  seats each game, so each policy occupies each seat exactly 2,500 times.
- Variant A (hk_zhai=True): 1s are wild, but bidding 1s is zhai: wilds die
  for the rest of the round.
- Variant B (hk_zhai=False): wilds never die. A bid of 1s counts only
  actual 1s, and 1s stay wild for later bids on other faces.
- Four policies, differing only in face selection:
    Mode incl. 1s - allowed faces 1-6, scores faces by exact cup count
    Mode excl. 1s - allowed faces 2-6, scores faces by exact cup count
    Highest floor - allowed faces 2-6, scores bids by floor margin
    Random face   - uniform random legal bid, faces 2-6
- Shared logic for every bot: opening quantity = round(floor) - 2 (bounded),
  legal raises are (same quantity, higher face) or (quantity + 1, any
  allowed face), and a common challenge gate (see code). No bluffing, no
  inference from other players' bids.
- Floor(face) = m + U/d, where m is the bot's own matching dice (exact face
  plus own 1s if wilds are live and face != 1), U is other players' dice,
  and d is 3 if wilds are live and face != 1, else 6.
- Seed 20261223 for each variant, so a faithful run in Python reproduces
  Muse's numbers exactly.
"""

import math
import random
from collections import Counter

POLICIES = ["Mode incl. 1s", "Mode excl. 1s", "Highest floor", "Random face"]
TOLERANCE = 0.2  # shared challenge-gate tolerance for every bot
GAMES = 10_000
SEED = 20261223


def roll_counts(n, rng):
    """Roll n dice, returned as counts indexed by face (index 0 unused)."""
    counts = [0] * 7
    for _ in range(n):
        counts[rng.randint(1, 6)] += 1
    return counts


def run_tournament(games=GAMES, hk_zhai=True, seed=SEED):
    rng = random.Random(seed)
    wins = Counter()
    seat_wins = Counter()
    losses = Counter()
    bids = Counter()
    one_bids = Counter()
    challenges = Counter()
    challenge_wins = Counter()
    rounds = 0
    zhai_rounds = 0
    total_bids = 0

    for game in range(games):
        # Seat rotation: each policy occupies each seat exactly games/4 times.
        seat_policy = [POLICIES[(seat + game) % 4] for seat in range(4)]
        dice_n = [5, 5, 5, 5]
        cups = [roll_counts(5, rng) for _ in range(4)]
        turn = 0  # seat 0 opens the first round

        while sum(1 for n in dice_n if n > 0) > 1:
            rounds += 1
            wild = True
            bid = None  # (quantity, face, bidder seat)
            zhai = False

            while True:
                policy = seat_policy[turn]
                cup = cups[turn]
                total_dice = sum(dice_n)
                unknown = total_dice - dice_n[turn]

                def floor_for(face, wild_state):
                    # Wild state after a hypothetical bid of this face.
                    wild_after = False if (hk_zhai and face == 1) else wild_state
                    m = cup[face] + (cup[1] if (wild_after and face != 1) else 0)
                    denominator = 3 if (wild_after and face != 1) else 6
                    return m + unknown / denominator

                def advance(from_seat):
                    for step in range(1, 5):
                        seat = (from_seat + step) % 4
                        if dice_n[seat] > 0:
                            return seat

                if bid is None:
                    # Opening bid: face by policy, quantity = round(floor) - 2.
                    if policy == "Mode incl. 1s":
                        face = max(range(1, 7), key=lambda f: (cup[f], f))
                    elif policy == "Mode excl. 1s":
                        face = max(range(2, 7), key=lambda f: (cup[f], f))
                    elif policy == "Highest floor":
                        face = max(range(2, 7), key=lambda f: (floor_for(f, wild), f))
                    else:  # Random face
                        face = rng.randint(2, 6)
                    quantity = max(1, min(total_dice, round(floor_for(face, wild)) - 2))
                    bid = (quantity, face, turn)
                    bids[policy] += 1
                    total_bids += 1
                    if face == 1:
                        one_bids[policy] += 1
                        if hk_zhai:
                            wild = False
                            zhai = True
                    turn = advance(turn)
                    continue

                quantity, face, bidder = bid
                current_margin = floor_for(face, wild) - quantity

                # Candidate raise, chosen by policy from the same legal set:
                # (same quantity, higher face) or (quantity + 1, any allowed face).
                allowed = range(1, 7) if policy == "Mode incl. 1s" else range(2, 7)
                legal = [
                    (q, f)
                    for q in (quantity, quantity + 1)
                    for f in allowed
                    if not (q == quantity and f <= face)
                ]
                if policy == "Random face":
                    candidate_quantity, candidate_face = rng.choice(legal)
                elif policy == "Highest floor":
                    candidate_quantity, candidate_face = max(
                        legal,
                        key=lambda qf: (
                            floor_for(qf[1], wild) - qf[0] - 0.45 * (qf[0] - quantity),
                            -qf[0],
                            qf[1],
                        ),
                    )
                else:  # Mode policies: exact cup count, penalise quantity increase
                    candidate_quantity, candidate_face = max(
                        legal,
                        key=lambda qf: (
                            cup[qf[1]] - 0.45 * (qf[0] - quantity),
                            -qf[0],
                            qf[1],
                        ),
                    )
                candidate_margin = floor_for(candidate_face, wild) - candidate_quantity

                # Shared challenge gate (TOLERANCE = 0.2, so -0.5 - 0.2 = -0.7).
                if (
                    candidate_margin >= -current_margin - 0.5 - TOLERANCE
                    and candidate_margin >= -1.8
                    and candidate_quantity <= total_dice
                ):
                    bid = (candidate_quantity, candidate_face, turn)
                    bids[policy] += 1
                    total_bids += 1
                    if candidate_face == 1:
                        one_bids[policy] += 1
                        if hk_zhai and wild:
                            wild = False
                            zhai = True
                    turn = advance(turn)
                    continue

                # Challenge: reveal all cups.
                challenges[policy] += 1
                actual = sum(
                    c[face] + (c[1] if (wild and face != 1) else 0) for c in cups
                )
                loser = turn if actual >= quantity else bidder
                if actual < quantity:
                    challenge_wins[policy] += 1
                if zhai:
                    zhai_rounds += 1
                losses[seat_policy[loser]] += 1
                dice_n[loser] -= 1
                cups = [
                    roll_counts(n, rng) if n > 0 else [0] * 7 for n in dice_n
                ]
                turn = loser if dice_n[loser] > 0 else advance(loser)
                break

        champion = [seat for seat, n in enumerate(dice_n) if n > 0][0]
        wins[seat_policy[champion]] += 1
        seat_wins[champion] += 1

    return {
        "games": games,
        "rounds": rounds,
        "wins": wins,
        "seat_wins": seat_wins,
        "losses": losses,
        "bids": bids,
        "one_bids": one_bids,
        "challenges": challenges,
        "challenge_wins": challenge_wins,
        "zhai_rounds": zhai_rounds,
        "total_bids": total_bids,
    }


def paired_difference(results, policy_a, policy_b):
    """Win-rate difference in percentage points, with SE, z and p-value.

    Exactly one policy wins each game, so the difference of two win shares
    is a paired multinomial difference.
    """
    n = results["games"]
    pa = results["wins"][policy_a] / n
    pb = results["wins"][policy_b] / n
    se = math.sqrt(max(pa + pb - (pa - pb) ** 2, 0) / n)
    z = (pa - pb) / se if se else 0.0
    p = math.erfc(abs(z) / math.sqrt(2))
    return (pa - pb) * 100, se * 100, z, p


def report(label, results):
    games = results["games"]
    rounds = results["rounds"]
    print(
        f"\n{label} rounds={rounds} bids/round={results['total_bids'] / rounds:.2f} "
        f"zhai={results['zhai_rounds'] / rounds:.2%}"
    )
    print(
        "seat wins:",
        {seat: f"{results['seat_wins'][seat] / games:.2%}" for seat in range(4)},
    )
    for policy in POLICIES:
        print(
            f"{policy}: win={results['wins'][policy] / games:.2%} "
            f"lost_share={results['losses'][policy] / rounds:.2%} "
            f"one_bids={results['one_bids'][policy]} "
            f"({results['one_bids'][policy] / max(1, results['bids'][policy]):.2%} of bids) "
            f"challenge_win="
            f"{results['challenge_wins'][policy] / max(1, results['challenges'][policy]):.2%}"
        )
    for policy_a, policy_b in [
        ("Mode incl. 1s", "Mode excl. 1s"),
        ("Mode excl. 1s", "Random face"),
        ("Mode incl. 1s", "Highest floor"),
        ("Highest floor", "Random face"),
    ]:
        diff, se, z, p = paired_difference(results, policy_a, policy_b)
        print(f"  {policy_a} - {policy_b}: {diff:+.2f}pp SE{se:.2f} z={z:.2f} p={p:.4f}")


if __name__ == "__main__":
    report(
        "Variant A: HK rules, bidding 1s = zhai, wilds die.",
        run_tournament(games=GAMES, hk_zhai=True, seed=SEED),
    )
    report(
        "Variant B: wilds never die (bidding 1s is just a face).",
        run_tournament(games=GAMES, hk_zhai=False, seed=SEED),
    )
