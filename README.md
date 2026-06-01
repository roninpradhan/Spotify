# Spotify Rewinded

## Overview

Rather than waiting a year for the Spotify Wrapped this software pulls your top tracks from the Spotify API. These are split across three time ranges — last 4 weeks, last 6 months, and all time — switchable via tabs. Each track shows its rank, song name, artist, duration, and a popularity bar reflecting how frequently you've played it relative to your #1.


## Tools

- Python 3: Language
- Spotipy: Spotify Web API client library
- Spotify Web API: remote API
- FlaskSessionCacheHandler: stores OAuth token
- Sessions/cookies (Flask session) — used to keep OAuth token between requests
- HTML via Flask return strings — the app builds simple HTML strings

## Features

- Top Songs along with artists of those songs
- Time ranges
- Login authentification
- Logout upon refresh
- Spotify Account management 

## Project Structure

Describe important files and directories. Fill in details specific to this project.

```
/Spotify
  ├─ main.py        
  ├─ requirements.txt
  ├─ README.md     
  └─ <other files>
```

## Testing

Describe how to run tests (unit/integration) and any testing frameworks used.

```
# Example: run tests
# pytest
```

## Contact

[Ronin Pradhan] — [ronin.pradhan@gmail.com]