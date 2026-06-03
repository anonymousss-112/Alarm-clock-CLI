#!/usr/bin/env python3
"""
Alarm Clock CLI — Bettr HQ Build Exercise
Author: Tiya Kansal
"""

import time
import threading
import argparse
import sys
from datetime import datetime, timedelta


def ring_alarm(label: str, snooze_minutes: int = 5):
    """Ring the alarm and offer snooze."""
    print("\n" + "=" * 40)
    print(f"  🔔  ALARM: {label}")
    print(f"  ⏰  Time: {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 40)

    # Terminal bell
    for _ in range(5):
        sys.stdout.write("\a")
        sys.stdout.flush()
        time.sleep(0.5)

    print(f"\n[S] Snooze for {snooze_minutes} mins   [D] Dismiss")
    choice = input(">> ").strip().lower()

    if choice == "s":
        snooze_until = datetime.now() + timedelta(minutes=snooze_minutes)
        print(f"💤 Snoozed until {snooze_until.strftime('%H:%M:%S')}")
        return snooze_until
    else:
        print("✅ Alarm dismissed.")
        return None


def schedule_alarm(alarm_time: datetime, label: str, repeat: bool, snooze_minutes: int):
    """Wait until alarm time then ring."""
    now = datetime.now()
    wait_seconds = (alarm_time - now).total_seconds()

    if wait_seconds < 0:
        if repeat:
            # Schedule for next day
            alarm_time += timedelta(days=1)
            wait_seconds = (alarm_time - now).total_seconds()
        else:
            print(f"⚠️  Alarm '{label}' time has already passed.")
            return

    print(f"⏳ Alarm '{label}' set for {alarm_time.strftime('%H:%M:%S')} "
          f"({'repeating daily' if repeat else 'one-time'})")

    while True:
        time.sleep(max(0, wait_seconds))
        snooze_until = ring_alarm(label, snooze_minutes)

        if snooze_until:
            wait_seconds = (snooze_until - datetime.now()).total_seconds()
        elif repeat:
            alarm_time += timedelta(days=1)
            wait_seconds = (alarm_time - datetime.now()).total_seconds()
            print(f"🔁 Next alarm at {alarm_time.strftime('%H:%M:%S')}")
        else:
            break


def parse_time(time_str: str) -> datetime:
    """Parse HH:MM time string into today's datetime."""
    try:
        t = datetime.strptime(time_str, "%H:%M")
        return datetime.now().replace(hour=t.hour, minute=t.minute, second=0, microsecond=0)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid time format '{time_str}'. Use HH:MM (24hr).")


def interactive_mode():
    """Interactive menu to add/manage alarms."""
    alarms = []
    print("\n🕐 Alarm Clock CLI")
    print("=" * 40)

    while True:
        print("\n[1] Add alarm  [2] List alarms  [3] Start  [4] Exit")
        choice = input(">> ").strip()

        if choice == "1":
            time_str = input("Time (HH:MM, 24hr): ").strip()
            label = input("Label (e.g. Wake up): ").strip() or "Alarm"
            repeat = input("Repeat daily? (y/n): ").strip().lower() == "y"
            snooze = input("Snooze duration (mins, default 5): ").strip()
            snooze = int(snooze) if snooze.isdigit() else 5
            try:
                alarm_dt = parse_time(time_str)
                alarms.append((alarm_dt, label, repeat, snooze))
                print(f"✅ Alarm '{label}' added for {time_str}")
            except Exception as e:
                print(f"❌ {e}")

        elif choice == "2":
            if not alarms:
                print("No alarms set.")
            for i, (dt, label, repeat, snooze) in enumerate(alarms, 1):
                print(f"  {i}. {dt.strftime('%H:%M')} — {label} "
                      f"({'daily' if repeat else 'once'}, snooze {snooze}m)")

        elif choice == "3":
            if not alarms:
                print("No alarms to start.")
                continue
            print(f"\n▶️  Starting {len(alarms)} alarm(s). Press Ctrl+C to stop.\n")
            threads = []
            for alarm_dt, label, repeat, snooze in alarms:
                t = threading.Thread(
                    target=schedule_alarm,
                    args=(alarm_dt, label, repeat, snooze),
                    daemon=True
                )
                t.start()
                threads.append(t)
            try:
                for t in threads:
                    t.join()
            except KeyboardInterrupt:
                print("\n⛔ Alarm clock stopped.")
            break

        elif choice == "4":
            print("👋 Goodbye!")
            break


def main():
    parser = argparse.ArgumentParser(
        description="🔔 Alarm Clock CLI — set alarms from the terminal",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("--time", "-t", type=str,
                        help="Alarm time in HH:MM (24hr) format")
    parser.add_argument("--label", "-l", type=str, default="Alarm",
                        help="Alarm label/name")
    parser.add_argument("--repeat", "-r", action="store_true",
                        help="Repeat alarm daily")
    parser.add_argument("--snooze", "-s", type=int, default=5,
                        help="Snooze duration in minutes (default: 5)")

    args = parser.parse_args()

    if args.time:
        # Direct CLI mode
        try:
            alarm_dt = parse_time(args.time)
            schedule_alarm(alarm_dt, args.label, args.repeat, args.snooze)
        except argparse.ArgumentTypeError as e:
            print(f"❌ {e}")
            sys.exit(1)
    else:
        # Interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()
