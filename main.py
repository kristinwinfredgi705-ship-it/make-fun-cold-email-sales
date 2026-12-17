"""Write the Cold Email Formula entry text to the output directory.

Deterministic and offline: the reusable cold email formula is fixed
below and the only effect is writing entry.txt, creating the output
folder if needed. The Trigger-Pain-Proof-Permission formula carries
subject line variants, a personalized opener template, one clear
call to action and a short follow-up, ready to copy, fill in and
send for any product.
"""

import os

ENTRY = """THE FORMULA: Trigger → Pain → Proof → Permission

SUBJECT — pick one:
1. [Company] + [trigger]: one idea
2. How [Peer] cut [pain] by [result]
3. [First name], is [pain] still on your plate?
4. 2-min example: [outcome] for [Company]

EMAIL:
Hi [First name] — saw [Company] [trigger: launched X / hired Y / opened Z]. Teams at that stage usually hit [pain] next. [Product] helps [role] [outcome] without [usual cost or effort]. [Peer] got [result] in [timeframe]; setup took [small effort].

Want a 2-minute example made for [Company]? Reply "send" and I'll share it — no call, no deck. Not relevant? Reply "no" and I'll close the loop.

— [Your name], [Title]

FOLLOW-UP (Day 3, same thread):
Hi [First name] — quick bump: shall I send the 2-minute [Company] example, or close the loop? A one-word reply works. — [Your name]

FILL IN 60 SECONDS: trigger = one true, recent fact; pain = their words, not yours; proof = one number you can defend; permission = ask, don't pitch a meeting.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
