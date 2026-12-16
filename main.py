"""Write the cold-email formula entry to /output/entry.txt."""

import os

ENTRY = """SUBJECT (pick one)
1. {name}, one idea for {company}'s {pain}
2. Quick question on {team}'s {metric}
3. {trigger} made me think of {company}

OPENER
Saw {trigger: launch/hire/post} at {company}. Teams then tell me {pain} starts costing {hours/money} a week. Congrats on {specific_detail}, too; most skip that step.

BODY
I'm {your_name} at {product}. We help {peer_type} {outcome} without {tradeoff}: {peer} cut {metric} {before} to {after} in {timeframe}, with {setup} of setup and no {thing_they_fear}.
Not a priority this quarter? No reply needed; I will close the loop.

CTA
Worth 15 minutes? Reply "send" for a 2-minute teardown of {their_process}, or pick {day/time A} / {day/time B} {tz} for a live walkthrough. The teardown is yours either way.
P.S. Wrong person? A name is plenty; I will do the rest.

FOLLOW-UP (day 3, same thread)
{name}, floating this up once. If {metric} is handled, say "handled" and I will disappear. If not, reply "send" for the {peer} numbers — no call required.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
