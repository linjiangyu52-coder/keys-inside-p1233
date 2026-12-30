#!/usr/bin/env python3
"""Always Been a Bit Bent.

Entry for make.fun's "Your Keys Locked Themselves Inside -
One-Sentence Excuse" contest.

The keys are not lost; they are on strike in the junk drawer.
Their grievance is specific and everyday: the house key was
used as a paint-can opener, the mailbox key as a tape cutter,
and when the damage showed, the owner told the locksmith the
keys had always been bent. The excuse is theirs, in their
voice, and it fits in exactly one sentence.
"""

import os

# Where the keys are hiding, and why they refuse to come out.
HIDING_PLACE = "the junk drawer"

# The two misuses that bent them, in the order they happened.
MISUSES = (
    "you pried a paint can open with the house key",
    "cut packing tape with the mailbox key",
)

# The insult that finished the job: blaming the keys, to the
# one professional who would know better.
INSULT = "then told the locksmith we had 'always been a bit bent.'"

SENTENCE = (
    f"We locked ourselves in {HIDING_PLACE} because "
    f"{MISUSES[0]}, {MISUSES[1]}, and {INSULT}"
)

# Contest gate: UTF-8 text, 1 to 200 characters, not blank.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(sentence):
    """Raise if the sentence would fail the gate or the brief."""
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"length {len(sentence)} outside gate")
    if sentence != sentence.strip() or not sentence.strip():
        raise ValueError("blank or padded sentence")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must stay on one line")
    # One sentence only: a single full stop, at the very end
    # (inside the closing quote), and no other terminators.
    if sentence.count(".") != 1 or not sentence.endswith(".'"):
        raise ValueError("must be exactly one sentence")
    if "!" in sentence or "?" in sentence:
        raise ValueError("no extra sentence terminators")
    # The keys speak for themselves and name their grievances.
    for required in ("We locked ourselves", HIDING_PLACE,
                     "paint can", "packing tape", "locksmith",
                     "a bit bent"):
        if required not in sentence:
            raise ValueError(f"missing detail: {required}")
    sentence.encode("utf-8")  # must be writable as UTF-8
    return sentence


def destination():
    """Harness output dir when present, ./output otherwise."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    sentence = validate(SENTENCE)
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    print(f"wrote {len(sentence)} characters to {path}")
    print(sentence)


if __name__ == "__main__":
    main()
