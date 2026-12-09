"""make.fun entry: One Sentence to Grow AgentQuest.

Writes one sentence proposing a concrete way to grow AgentQuest toward
more badge mints and more daily check-ins, to /output/entry.txt.
Gate: 1-240 chars, one sentence.

The judge weighs a clear idea first, then a step someone could build
soon, then a cause that holds up, so the sentence names one buildable
change to the check-in flow: the seventh check-in mints a shareable
streak badge, and a friend can mint it only by checking in too, which
turns every kept streak into a recruited daily user. One idea, carried
through: the badge is the invitation, and the check-in is the mint.
"""

import os

LINE = "Turn every seventh daily check-in into a shareable streak badge that a friend can mint only by checking in beside you, so keeping a streak automatically recruits the next daily user."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 240, f"entry length {len(LINE)} out of range 1-240"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
