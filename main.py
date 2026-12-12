#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (1-200 UTF-8 characters, per the kit gate) to
/output/entry.txt, falling back to ./output/entry.txt for local runs
where /output does not exist.

The line is chosen deterministically from a hand-written pool by
scoring each candidate against the published judging criteria:
wallet's own first-person voice the day after payday, one specific
named purchase/bill/promise with an amount or time, a setup-to-payoff
twist in the final clause, fresh angle (stock gags penalised), and a
readable length. Standard library only, no network.
"""

import os
import re
from pathlib import Path

# Hand-written candidate pool. Each line is the wallet speaking, the
# day after payday, naming the exact thing that emptied it.
POOL = (
    "I held your whole paycheck yesterday; by 9:04 a.m. the $86 parking ticket you'd saved for \"future me\" had emptied me — future me sends his regards, and he's me.",
    "Yesterday I held a full paycheck; before breakfast you'd repaid your brother the $214 for concert tickets — I'm not a wallet anymore, I'm a forwarding address.",
    "At midnight I was full; by lunch you'd sent $63 for \"half\" of a group gift nobody asked about, and now I echo when you open me.",
    "You promised we'd budget, then tipped the barber $40 on a $25 cut because he remembered your name. I remember it too — it's the last thing I can afford to keep.",
    "Yesterday: a paycheck. Today: $17.38, three loyalty cards, and a $129 air fryer you called \"an investment in not ordering in.\" We are not ordering in. We can't.",
    "I held your pay for eleven hours before the $340 car-insurance autopay you swore you'd \"look into\" in March took it — I looked into it. It's gone.",
    "Payday me was thick and confident; today I'm $6.12 next to a $58 bag of vitamins for a health kick starting Monday. One of us will make it to Monday.",
    "You didn't spend me, exactly — you sent $150 to your mum with \"don't worry about me\" attached, which was brave, because now I am the worry.",
    "I was full on payday; at 8:40 this morning the $92 dentist copay took the rest of me, leaving $3.61 — your molars were fine, but my balance needed filling.",
    "I was rich at 6 p.m.; by 6:20 the $178 train ticket home was booked and you were telling everyone \"it's fine, I just got paid.\" I was the fine.",
    "Yesterday you folded your paycheck into me like a love letter; today I'm $9, a hair tie, and a $75 receipt for flowers sent to your ex \"for closure.\" Closure achieved. Mine.",
    "Your paycheck survived until the $119 concert presale code found you at 2 a.m. Great news: you have plans in October. I have $4 until Friday.",
    "I don't mind the $61 groceries; I mind the $38 candle called \"Sunday Reset\" you added while saying we were being careful. Monday me smells expensive and holds $14.",
    "Yesterday I held your paycheck; today $203 went to the credit-card minimum you called \"handling it,\" leaving me $13 for twenty-nine days. Bold division of labour.",
    "I held a full paycheck yesterday; this morning I paid $47 for a birthday cake for a coworker whose name you had to check in the group chat.",
    "Payday I could barely close. Today I'm $11.07 and a $96 phone-screen repair receipt — the pavement outside the station sends its regards.",
    "I was full on payday; this morning the cat's $186 vet visit emptied me to $7.40 — she got a clean bill of health. I just got the bill.",
    "Yesterday I held your whole paycheck; by 9:04 a.m. I'd paid the $86 parking ticket you'd saved for \"future me.\" Future me is me. I'm empty.",
    "Yesterday I held a paycheck; today I'm $5.19 because the $140 \"emergency\" plumber visit turned out to be one loose washer and a lot of confidence.",
)

_AMOUNT = re.compile(r"\$\d")
_TIME = re.compile(r"\b\d{1,2}(:\d{2})?\s*(a\.m\.|p\.m\.)\b|\b(midnight|breakfast|lunch|morning|eleven hours)\b")
_DAY_AFTER = ("yesterday", "payday", "today", "this morning", "one day after")
_STOCK = ("rent", "noodle", "latte", "shoes", "steam", "subscription",
          "broke", "bills", "delivery", "instant ramen")
_WHINY = ("please", "help me", "starving", "i hate", "unfair")
_PUNCH_WORDS = ("empty", "gone", "echo", "worry", "fine", "forwarding",
                "handle", "regards", "friday", "monday", "coins", "bill", "empty")


def score_line(line: str) -> int:
    """Deterministic score against the published judging criteria."""
    low = line.lower()
    score = 0

    # (a) The wallet itself, first person.
    if low.startswith("i ") or low.startswith("i'") or low.startswith("payday me"):
        score += 4
    score += min(low.count(" i ") + low.count(" me") + low.count(" my"), 4)

    # (a) The day after payday: the money has already left.
    if any(marker in low for marker in _DAY_AFTER):
        score += 4

    # (b) One specific detail: an amount, a time, a quoted promise.
    score += 4 * min(len(_AMOUNT.findall(line)), 2)
    if _TIME.search(low):
        score += 3
    if '"' in line:
        score += 3

    # (c) Setup -> payoff: a turn, then a short final clause that lands.
    if "—" in line or ";" in line:
        score += 3
    tail = re.split(r"[—;.]", line.rstrip('." '))[-1].strip()
    if 0 < len(tail) <= 70:
        score += 2
    if any(word in tail.lower() for word in _PUNCH_WORDS):
        score += 3

    # (e) Length: instantly readable, ideally 120-180 characters.
    if 120 <= len(line) <= 180:
        score += 5
    elif 100 <= len(line) <= 199:
        score += 2

    # (b/c) A stated consequence for the wallet itself, and one cause
    # rather than a shopping list of three or more amounts.
    if re.search(r"(empty|forwarding|echo|i was the fine|i have \$\d|"
                 r"leaving me|left me|down to|i'm \$\d|i am the worry|"
                 r"needed filling|closure achieved|holds \$\d|emptied me|got the bill)", low):
        score += 3
    if len(_AMOUNT.findall(line)) >= 3:
        score -= 3

    # (d) Fresh angle: stock gags and the brief's own examples lose.
    score -= 6 * sum(1 for word in _STOCK if word in low)
    # (f) Honest and self-aware, not whiny.
    score -= 4 * sum(1 for word in _WHINY if word in low)
    return score


def choose_line() -> str:
    """Pick the highest-scoring candidate.

    Ties go to the shorter line: it lands faster in one read, and the
    kit itself breaks exact ties toward the smaller text.
    """
    return max(POOL, key=lambda line: (score_line(line), -len(line),
                                        -POOL.index(line)))


def default_output_path() -> Path:
    """Output path: MAKEFUN_OUTPUT_DIR (local grade driver) if set,
    else /output in the grader sandbox, else ./output locally."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def write_entry(path=None) -> Path:
    target = Path(path) if path is not None else default_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(choose_line(), encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
