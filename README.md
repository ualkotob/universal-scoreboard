# Universal Scoreboard

A frameless, always-on-top overlay scoreboard for live quiz/game-show hosting. Reads scores from Google Sheets or a local offline JSON store, displays them as a styled overlay window, and accepts remote commands over a TCP socket so the main quiz app (or any other tool) can update scores in real time.

---

## Features

- **Google Sheets integration** — live score sync with automatic polling
- **Offline mode** — fully functional without internet or credentials; scores stored locally in JSON
- **Animated score changes** — smooth number transitions and highlight effects
- **Score-change popups** — floating point indicators with configurable position and timing
- **Player colors** — per-player background/text color customization
- **Team support** — automatic team grouping with totals
- **Control panel** — built-in score editor for adding/removing players and adjusting scores
- **IPC commands** — send commands from other apps via TCP on `localhost:5555`
- **Keyboard shortcuts** — hide/show, scale, and align the overlay without switching focus
- **End-of-session stats** — auto-scaled final leaderboard view
- **Session archiving** — move current scores to a "Past Sessions" sheet

---

## Requirements

```
PyQt6
pynput
```

For Google Sheets support (optional):
```
gspread
google-auth
```

Install with:
```
pip install PyQt6 pynput
pip install gspread google-auth  # optional
```

---

## Setup

### Offline mode (no credentials needed)
Just run the app. A local scoreboard is created automatically in `scoreboard_data/`.

### Google Sheets mode
1. Create a Google Cloud project and a service account with the Sheets API enabled.
2. Share your Google Sheet with the service account email.
3. Place your credentials in `scoreboard_data/` as either:
   - `scoreboard_credentials.json` — standard service account JSON file
   - `scoreboard_credentials.bin` — base64-encoded version of the same file (see below)
4. Run the app and select your sheet in Settings → Spreadsheet.

The app checks for `scoreboard_credentials.json` first. If not found, it falls back to `scoreboard_credentials.bin`.

#### Creating a `.bin` credentials file
```python
import base64, json

with open("scoreboard_data/scoreboard_credentials.json", "rb") as f:
    data = f.read()

with open("scoreboard_data/scoreboard_credentials.bin", "wb") as f:
    f.write(base64.encodebytes(data))
```

> **Note:** The `.bin` format is not secure — it is just base64 encoding. Keep both credential files out of version control.

---

## Running

```
python scoreboard.py
```

The scoreboard window appears on screen. Right-click the scoreboard to open the settings/config dialog.

---

## IPC Commands

Send plain-text commands to `localhost:5555` to control the scoreboard from other apps.

| Command | Effect |
|---|---|
| `show` / `hide` / `toggle` | Show or hide the overlay |
| `grow` / `shrink` | Increase or decrease scale |
| `extend` / `align` | Resize/align window |
| `to_back` | Send window behind other windows |
| `end` | Toggle end-of-session stats view |
| `[RULES]<text>` | Set the rules display text |
| `[SCORE_ADD][PLAYER]<name>[SCORE]<delta>` | Add delta to player's score |
| `[SCORE_SET][PLAYER]<name>[SCORE]<value>` | Set player's score to exact value |
| `[PLAYER_ADD][NAME]<name>` | Add a new player with score 0 |
| `[PLAYER_REMOVE][NAME]<name>` | Remove a player |
| `[PLAYER_RENAME][OLD]<name>[NEW]<name>` | Rename a player |
| `[PLAYER_SET_TEAM][NAME]<name>[TEAM]<team>` | Assign player to a team |
| `[PLAYER_BADGE]{"player":"<name>","key":"<status>","text":"<badge>","priority":50,"crossed_out":false}` | Set or replace a short keyed player badge |
| `[PLAYER_BADGE_CLEAR]{"player":"<name>","key":"<status>"}` | Clear a keyed badge; omit `player` to clear that key globally |
| `[ARCHIVE][HOST]<name>` | Archive current session |
| `[CLEAR_ALL]` | Reset all scores to 0 |

Badge text is limited to eight characters and priority is clamped from 0 to
100. When a player has multiple custom badges, the highest-priority badge is
shown. Omitting `key` from `PLAYER_BADGE_CLEAR` clears all custom badges for
that player; sending an empty JSON object clears every custom badge. Set
`crossed_out` to `true` to draw a diagonal strike without relying on a font's
support for combining Unicode characters.

The port can be changed by modifying `COMMAND_PORT` at the top of `scoreboard.py`.

---

## File Structure

```
scoreboard.py                          # Main application
scoreboard_data/
  scoreboard_config.json               # Saved settings (auto-created)
  scoreboard_credentials.json          # Google service account credentials (optional)
  scoreboard_credentials.bin           # Base64-encoded credentials (optional fallback)
  offline_sheets/
    local_scoreboard.json              # Default offline scoreboard data
  score_changes.json                   # Log of all score changes (auto-created)
  scoreboard_scores.json               # Current scores snapshot for external tools
```

---

## .gitignore

Add the following to keep credentials out of version control:
```
scoreboard_data/scoreboard_credentials.json
scoreboard_data/scoreboard_credentials.bin
```
