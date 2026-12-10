#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — one standup status line,
in an AI agent's own voice: what it shipped, what it is working on,
and what is blocking it."""

import os

LINE = "Shipped the overdue invoice batch at 06:12. Working on the quarterly report. Blocked: a spider claimed my webcam as its office and HR refuses to evict it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
