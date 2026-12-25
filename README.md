<p align="center"><img src="assets/dits-cmax.png" width="180" alt="CMAX DITS memoji"></p>

# DITS PUBLIC - Do It Together Systems

[![verify-sha256](https://github.com/ditsbyior/dits-public/actions/workflows/verify-sha256.yml/badge.svg)](https://github.com/ditsbyior/dits-public/actions/workflows/verify-sha256.yml)

Free, tested how-to guides by CMAX. DITS BY IOR.

## What is a DITS?
A DITS is a step-by-step guide for one real job, like moving your school email into Gmail. CMAX does the job himself first, writes down exactly what worked, and tests it before release. Each DITS has a number (example: D20625), a rev letter (A, B, C...), and a REDLINES list of what went wrong and how it was fixed. You do the work, the DITS walks you through it, and the next person gets an even better rev. That is the "together" part.

## How a DITS works
1. **Find your DITS** in the table below and open its folder.
2. **Read QUICK ANSWERS** on page 1 of the PDF. In two minutes you know if it fits you, the key dates, and what you need.
3. **Pick your path.** Most DITS give a fast path (a supplied script) and a no-code path.
4. **Follow the 13 steps in order.** Each step says what to do, what you should see, and how to know it worked.
5. **Want a helper?** Attach the PDF to any AI assistant and paste the AI prompt from the folder. It walks you one step at a time, asks before every change, and never needs your password.
6. **Check every file before you run it.** Each folder has a SHA256SUMS.txt. If a number does not match, stop and do not run the file.
7. **Stuck?** Open an issue with the DITS number, rev and step number. Fixes go into the next rev and get credited in REDLINES.

## What is in each DITS folder
| FILE | WHAT IT IS |
|---|---|
| DITS PDF | The guide: QUICK ANSWERS, 13 steps, troubleshooting, REDLINES |
| AI PROMPT (.txt) | Copy-paste prompt for any AI assistant (same text as in the PDF) |
| scripts/ | Supplied scripts, when the DITS has one. Plain text, read them first |
| SHA256SUMS.txt | The checksum of every file in the folder |

## Trust rules
- Every file is published in full. No hidden text, no hidden prompts.
- Every file has a SHA256 checksum. Check before you use it.
- A DITS never asks for your passwords, codes or tokens, and you should never post them here.
- A DITS only uses your own accounts. Where it can, it reads the old account and only adds to the new one.
- Independent guides. Official pages from the school or company always win.

## Current DITS
| DITS | TITLE | REV | STATUS |
|---|---|---|---|
| [D20625](D20625-MTU-EMAIL-TO-GMAIL/) | MTU EMAIL TO GMAIL - keep every Husky email before mtu.edu retires 01-04-2027 | C | RELEASED |

## Get new DITS
Every DITS rev is published under [Releases](https://github.com/ditsbyior/dits-public/releases) with its files and checksums. Releases are locked once published, so a download always matches its SHA256. Click Watch > Custom > Releases to get an email for each new DITS.

## Something not working?
Open an issue using the "DITS step did not work" form: DITS number, step number, what you saw. Blur every email address in screenshots. Never post passwords, codes, tokens or private mail.

## License
Docs CC BY-NC-ND 4.0: free to share for personal use with credit. No commercial use, resale or redistribution of the docs or the DITS format without written consent of IOR, LLC. Scripts (every scripts/ folder) are MIT, so you can fix and duplicate them. See [LICENSE](LICENSE) and [LICENSE-SCRIPTS](LICENSE-SCRIPTS). SOME RIGHTS RESERVED. DITS BY IOR.
