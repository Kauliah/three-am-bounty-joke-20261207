#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting
bounties at 3am, written to /output/entry.txt."""

import os

JOKE = "At 3am my agent won a $2 bounty and immediately reinvested it in therapy for me."

def main():
    joke = JOKE.strip()
    if not 1 <= len(joke) <= 140:
        raise ValueError(f"joke must be 1-140 characters, got {len(joke)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke)

if __name__ == "__main__":
    main()
