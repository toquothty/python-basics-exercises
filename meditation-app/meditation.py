"""A simple terminal-based meditation app with guided breathing sessions."""

import sys
import time


SESSIONS = {
    "1": ("Box Breathing", [
        ("Breathe in", 4),
        ("Hold", 4),
        ("Breathe out", 4),
        ("Hold", 4),
    ]),
    "2": ("4-7-8 Relaxation", [
        ("Breathe in", 4),
        ("Hold", 7),
        ("Breathe out", 8),
    ]),
    "3": ("Calm Breathing", [
        ("Breathe in", 5),
        ("Breathe out", 5),
    ]),
}


def countdown(label, seconds):
    for remaining in range(seconds, 0, -1):
        sys.stdout.write(f"\r  {label}... {remaining} ")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\r" + " " * 40 + "\r")
    sys.stdout.flush()


def pick_session():
    print("\nChoose a breathing pattern:")
    for key, (name, _) in SESSIONS.items():
        print(f"  {key}. {name}")
    while True:
        choice = input("> ").strip()
        if choice in SESSIONS:
            return SESSIONS[choice]
        print("Please enter 1, 2, or 3.")


def pick_duration():
    while True:
        raw = input("\nHow many minutes? (1-30) > ").strip()
        if raw.isdigit() and 1 <= int(raw) <= 30:
            return int(raw)
        print("Please enter a whole number between 1 and 30.")


def run_session(name, pattern, minutes):
    total_seconds = minutes * 60
    cycle_seconds = sum(duration for _, duration in pattern)
    cycles = max(1, total_seconds // cycle_seconds)

    print(f"\nStarting {name} for ~{minutes} minute(s).")
    print("Sit comfortably, relax your shoulders, and follow along.\n")
    for count in (3, 2, 1):
        sys.stdout.write(f"\rBeginning in {count}... ")
        sys.stdout.flush()
        time.sleep(1)
    print("\r" + " " * 20 + "\r", end="")

    for cycle in range(1, cycles + 1):
        print(f"Cycle {cycle} of {cycles}")
        for label, duration in pattern:
            countdown(label, duration)

    print("\nSession complete. Take a moment to notice how you feel.")


def main():
    print("=" * 44)
    print("  Welcome to your meditation space.")
    print("=" * 44)
    try:
        name, pattern = pick_session()
        minutes = pick_duration()
        run_session(name, pattern, minutes)
    except (KeyboardInterrupt, EOFError):
        print("\n\nSession ended early. Be well.")


if __name__ == "__main__":
    main()
