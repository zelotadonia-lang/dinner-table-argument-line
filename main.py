"""The Dinner Table Argument Line.

One unpopular food opinion, one sentence, built to start an argument
over dinner: beans in chili make it soup. The judge weighs a real
opinion, wit, originality, relatability and brevity, in that order.
The program writes that exact line, 58 characters with no trailing
newline, to /output/entry.txt.
"""

import os

# Gate: 1-180 chars, single sentence, UTF-8, no trailing newline.
TEXT = "If your chili has beans, it's soup with confidence issues."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
