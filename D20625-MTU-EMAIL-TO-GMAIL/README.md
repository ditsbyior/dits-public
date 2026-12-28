# D20625 - MTU EMAIL TO GMAIL (REV D)

<img src="../assets/d20625-it-setup.png" width="180" alt="DITS IT setup memoji" align="right">

Michigan Tech retires alumni email accounts on 01-04-2027. Forwarding sign-up closes 12-31-2026 (apps.mtu.edu > Alumni Email Address).

This DITS duplicates your whole mtu.edu Google mailbox into your personal Gmail, keeps a 3-2-1 backup, and moves your logins. Done in 13 steps.

- PATH A (DITS approved, how CMAX did it, about 370,000 messages): Hark, an AI assistant, with your MTU and personal Google accounts connected. Attach the PDF, paste the AI prompt, approve each step. No code, no Google key. Friend link: https://hark.com/r/DNWYS7 (referral link; if you join, I may get a free month).
- PATH B (do it yourself): `scripts/mtu2gmail.py`, same method on your own computer. Read only on MTU, add only on Gmail, one label with your folders nested, no duplicates on rerun. Needs your own Google key (PDF section 5B).
- PATH C (no code, offline copy, everyone): Google Takeout of the MTU account.
- Not used: the MTU-listed Google Transfer tool did not bring over everything for CMAX in three tries.

Independent guide by a Michigan Tech alumnus. Not affiliated with or endorsed by Michigan Technological University or Google. Official pages win:
- https://blogs.mtu.edu/alumni/2026/12/08/changes-to-alumni-mtu-edu-email-accounts/
- https://servicedesk.mtu.edu/TDClient/1801/Portal/KB/Article/147616/Michigan-Tech-Google-Account-Access-Eligibility-and-Data-Transfer
- MTU IT help: it-help@mtu.edu

## Files
| FILE | WHAT |
|---|---|
| DITS - MTU EMAIL TO GMAIL - REV D_12282026.pdf | The DITS |
| D20625 AI PROMPT - REV C.txt | The whole AI prompt, plain text (same as PDF section 9) |
| scripts/mtu2gmail.py | Path B script |
| SHA256SUMS.txt | SHA256 of every file above |

## Check before you run
- Windows: `Get-FileHash .\scripts\mtu2gmail.py -Algorithm SHA256`
- Mac: `shasum -a 256 scripts/mtu2gmail.py`
- Linux: `sha256sum -c SHA256SUMS.txt`

## What changed in REV D (12-28-2026)
- Script REV C: Windows "ascii codec can't encode" errors on emails with accented letters or curly quotes are fixed. If you hit them, download the new script, check its SHA256, and rerun `copy`; it retries only the failed ones. Thank you u/Jafranci715 on r/MTU for finding it, posting the fix and testing it.
- Sign-in or forwarding sign-up error: use an incognito window signed in only to your MTU account (tip from r/MTU readers).

## Something not working?
Open an issue (use the "DITS step did not work" form). Never post passwords, codes, tokens, credentials.json or token files.
