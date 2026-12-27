"""Typing-dots one-liner entry for make.fun.

One English line, at most 140 characters: the thought of a tenant
watching a landlord type a reply and then stop. The frozen winning
line turns the silence into an auction the tenant loses to nobody:
he bids $50 more a month against no rival, eating cold noodles,
as if the silence itself had made a counteroffer. The wording is
final and byte-identical to the judged tournament winner.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. The landlord is who
can raise the rent, so his typing dots carry money; the $50 a
month is the permanent third beat, a cost the tenant inflicts on
himself because the dots stopped; the cold noodles are the single
woven personal detail, proof the waiter sat there long enough for
dinner to die while he negotiated with nobody. Delete the amount
and the loss vanishes; delete the noodles and the waiter becomes
anyone. The mechanism deliberately avoids the crowded typing-dots
clusters -- no guessing the deleted message, no writing a novel,
no Morse-code dots, no generic ex or mother cancelling, no three
dots spelling a confession, no waiting-and-aging -- because a man
outbidding silence is a scene strangers recognize from every
negotiation they have ever lost to an empty chat window.
"""

import hashlib
import os

ENTRY = (
    "My landlord typed, stopped, so I bid $50 more a month "
    "against nobody, eating cold noodles like the silence "
    "had a counteroffer."
)
MAX_ENTRY_CHARS = 140  # bounty gate: one line, 1-140 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "bd4659bd1351b524a9b9e3d55dbbcd78929c710724ef3d679993a575b7cae47e"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, and the SHA-256 pin are all checked
    here so any drift from the judged wording stops the run before
    entry.txt is written, rather than silently shipping a variant.
    The pin is over the UTF-8 bytes of the line (126 characters,
    126 bytes).
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_ENTRY_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one trimmed line")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry bytes drifted from the frozen judged line")


def main() -> None:
    """Validate the frozen line, then write it atomically.

    The write goes to a temp file in the output directory and is
    renamed over entry.txt, so the harness can never read a
    half-written entry if the run is interrupted mid-write. A
    later revision pass added the fsync before the rename and
    kept the judged line byte-identical, so the audit trail and
    the entry stay in step.
    """
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
