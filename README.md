# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/hechenkai31-byte/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/hechenkai31-byte/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up Sunday 6 December 2026 in six verified stories: an F-16 down over the Strait of Hormuz, pilot rescued by drone boat (Associated Press); 26 killed in a tunnel fire in Fujian (Agence France-Presse); Gaza flooding raising health risks (Manila Times); gunmen attacking a mine camp in Balochistan, 5 killed and over 950 secured (Manila Times); Trump naming Mike Waltz press secretary (Daily Jagran / AP); and a missile bound for Riyadh shot down (Manila Times). A 1024x1024 PNG drawn from scratch, no photos reused.

## Run it

```sh
python3 main.py
```

This copies `entry.png` from the repository root to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). Python 3.13, standard library only, no network, no randomness.

## The six stories

1. **Hormuz — F-16 down over the Strait of Hormuz.** A US F-16 went down over the strait; a drone boat helped rescue the pilot off Oman. Source: Associated Press, 6 Dec 2026.
2. **China — 26 killed in tunnel fire in Fujian.** A truck tyre caught fire in the Jikeng tunnel. Source: Agence France-Presse, 6 Dec 2026.
3. **Gaza — Gaza flooding raises health risks.** Flood water is spreading disease risk for families still living in tents in Gaza. Source: Manila Times, 6 Dec 2026.
4. **Pakistan — Gunmen attack mine camp in Balochistan.** Gunmen hit the Barrick Reko Diq mine camp. Five people were killed and over 950 were secured. Source: Manila Times, 6 Dec 2026.
5. **USA — Trump names Mike Waltz press secretary.** President Trump picked UN Ambassador Mike Waltz as White House press secretary from 1 Jan 2027. Source: Daily Jagran / AP, 6 Dec 2026.
6. **Saudi Arabia — Missile bound for Riyadh shot down.** A Saudi-led coalition downed a missile bound for Riyadh. Source: Manila Times, 6 Dec 2026.

## Verification

Verified 2026-12-06 after the competition opened, in a clean environment without Pillow:

- `main.py` uses only the Python standard library (`hashlib`, `os`, `shutil`, `struct`, `sys`, `pathlib`); no `PIL`, `urllib`, `requests` or `socket` import. After copying it reads the copy back and re-checks its SHA-256.
- `entry.png`: 1024x1024 PNG, 111,885 bytes, SHA-256 `e40cf54b599995d94d1a9a6b6be2e6859a174485def496cae98a858ed1b0b793`, under the 1 MiB / 1024x1024 limits.
- Three runs in a clean venv without Pillow (two with `$MAKEFUN_OUTPUT_DIR`, one with the default `/output`) all wrote byte-identical `entry.png` with that SHA-256; the venv's `import PIL` fails with `ModuleNotFoundError`, proving the entry point needs no Pillow.
- Competition: `news-image-20261206`, prize $100, top 50 paid — 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20. Deadline 2026-12-08T00:00:00Z (2026-12-08 08:00 CST). Bounty page: https://make.fun/bounty/news-image-20261206

## Files

- `main.py` — the entry point: standard-library-only copy program.
- `entry.png` — the finished image, at the repository root.
- `README.md` — this file.
- `LICENSE` — MIT License.

---

<sub>Entered on [make.fun](https://make.fun/?ref=7qabmw74&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
