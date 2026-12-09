#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short, concrete plan (<=900 characters) for making $1,000
in the first week with an AI agent to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

PLAN = (
    "Day 1: pick one service local businesses already pay for - missed-call "
    "text-back. Build it in an afternoon with a free AI agent: it answers "
    "missed calls by text, books the caller in, and logs the job. Cost to "
    "start: $0 (free tiers, your phone, your laptop).\n"
    "Day 2: list 50 plumbers, dentists and salons that miss "
    "calls. The agent drafts a short, personal note to each owner showing "
    "their missed-call hours.\n"
    "Days 3-4: send 25 notes a day. Expect 8-10 replies and 4-6 demos from "
    "50 notes.\n"
    "Days 5-7: charge $250 setup per business, 50% upfront by card link "
    "before you switch it on. Four sign-ups = $1,000: $500 lands before "
    "delivery, $500 on go-live.\n"
    "Why it works: owners lose real bookings to voicemail every day, so "
    "$250 pays for itself in a week; the agent does the research, outreach "
    "and setup, you only take the calls.\n"
    "Start today: write down 10 businesses near you that never answer the "
    "phone."
)


def main() -> None:
    text = PLAN.strip()
    assert 1 <= len(text) <= 900, f"plan is {len(text)} chars, must be 1-900"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
