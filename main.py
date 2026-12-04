"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: a drop of blood.

The wallet is bleeding. Every trader knows what "bleeding" means:
money leaking out, day after day, nothing left to stop it. It is
funny because it hurts, painfully accurate, and instantly understood
with no words at all.
"""

import os

# U+1FA78 DROP OF BLOOD -- the wallet is bleeding.
EMOJI = "\U0001FA78"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EMOJI)
