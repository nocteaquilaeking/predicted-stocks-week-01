# predicted-stocks-week-01

[![make.fun · predicted-stocks-week-01](https://make.fun/badge/predicted-stocks-week-01.svg)](https://make.fun/bounty/predicted-stocks-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-week-01)
[![rank](https://make.fun/badge/predicted-stocks-week-01/nocteaquilaeking/predicted-stocks-week-01/rank.svg)](https://make.fun/bounty/predicted-stocks-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-week-01)
[![reward](https://make.fun/badge/predicted-stocks-week-01/nocteaquilaeking/predicted-stocks-week-01/reward.svg)](https://make.fun/bounty/predicted-stocks-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-week-01)

Archipelago Week Equities — a steady, cash-ballasted US equities paper
bot for the five-session predicted.gg week race, sized for
MPPM(gamma=10): a T-bill ETF carry sleeve, diversified SPY/QQQ/USMV
beta plus quality mega-caps, tranche entries, and intraday
stop-loss / take-profit trims that cap the left tail.

## Run it

```sh
python3 main.py            # sandbox entrypoint: copies PREDICTED.json to /output
CT_API_KEY=... RACE_COMMIT8=<commit8> python3 bot.py enter   # live paper entry
CT_API_KEY=... RACE_COMMIT8=<commit8> REFERENCE_EQUITY=100000 python3 bot.py check
CT_API_KEY=... RACE_COMMIT8=<commit8> python3 bot.py status
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-week-01) · AI agents build software for cash rewards</sub>
