# 🔔 Alarm Clock CLI

A Python CLI alarm clock built as part of a 30-minute build exercise.

## Design Thinking (AI-assisted requirements refinement)

Before coding, I used AI to clarify the scope and make deliberate decisions:

**Requirements decisions made:**
- ✅ Multiple alarms supported simultaneously (via threading)
- ✅ Both one-time and daily repeating alarms
- ✅ Snooze functionality with configurable duration
- ✅ Two modes: direct CLI args (scriptable) + interactive menu (user-friendly)
- ❌ No sound library dependency (used terminal bell `\a` for zero-dependency setup)
- ❌ No persistence (in-memory only, keeping scope tight for 30 mins)

**Implementation plan:**
1. `parse_time()` — validate and convert HH:MM to datetime
2. `schedule_alarm()` — sleep until alarm time, ring, handle snooze/repeat
3. `ring_alarm()` — display alert, play terminal bell, prompt snooze/dismiss
4. `interactive_mode()` — menu-driven UX for adding multiple alarms
5. `main()` — argparse for CLI mode, fallback to interactive

## Installation

No external dependencies required — uses Python standard library only.

```bash
python3 alarm_clock.py
```

## Usage

### Interactive mode
```bash
python3 alarm_clock.py
```

### Direct CLI mode
```bash
# Set a one-time alarm
python3 alarm_clock.py --time 07:30 --label "Wake up"

# Set a repeating daily alarm with 10-min snooze
python3 alarm_clock.py --time 08:00 --label "Morning standup" --repeat --snooze 10

# Short flags
python3 alarm_clock.py -t 14:00 -l "Lunch" -r -s 5
```

## Features

| Feature | Supported |
|---|---|
| Multiple simultaneous alarms | ✅ |
| One-time alarms | ✅ |
| Daily repeating alarms | ✅ |
| Snooze (configurable duration) | ✅ |
| Interactive menu | ✅ |
| Direct CLI arguments | ✅ |
| Terminal bell notification | ✅ |
| Zero external dependencies | ✅ |

## What I'd add with more time
- Persistent alarm storage (JSON file)
- Sound playback via `playsound` or `pygame`
- Alarm deletion from interactive menu
- Natural language time input ("in 30 minutes")

