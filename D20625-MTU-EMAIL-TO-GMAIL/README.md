# D20625 - MTU EMAIL TO GMAIL (REV B)

Michigan Tech retires alumni email accounts on 01-04-2027. Forwarding sign-up closes 12-31-2026 (apps.mtu.edu > Alumni Email Address).

This DITS duplicates your whole mtu.edu Google mailbox into your personal Gmail, keeps a 3-2-1 backup, and moves your logins. Done in 13 steps.

- PATH A (the method that worked for CMAX, about 370,000 messages): `scripts/mtu2gmail.py`. Read only on MTU, add only on Gmail, one label with your folders nested, no duplicates on rerun.
- PATH B (no code): Google Takeout of the MTU account, kept offline; optional GYB restore-mbox into Gmail.
- The MTU-listed Google Transfer tool did not bring over everything for CMAX in three tries. If you use it, check your counts.

Independent guide by a Michigan Tech alumnus. Not affiliated with or endorsed by Michigan Technological University or Google. Official pages win:
- https://blogs.mtu.edu/alumni/2026/12/08/changes-to-alumni-mtu-edu-email-accounts/
- https://servicedesk.mtu.edu/TDClient/1801/Portal/KB/Article/147616/Michigan-Tech-Google-Account-Access-Eligibility-and-Data-Transfer
- MTU IT help: it-help@mtu.edu

## Files
| FILE | WHAT |
|---|---|
| DITS - MTU EMAIL TO GMAIL - PUBLIC - REV B_12232026.pdf | The DITS |
| D20625 AI PROMPT - REV B.txt | The whole AI prompt, plain text (same as PDF section 9) |
| scripts/mtu2gmail.py | Path A script |
| SHA256SUMS.txt | SHA256 of every file above |

## Check before you run
- Windows: `Get-FileHash .\scripts\mtu2gmail.py -Algorithm SHA256`
- Mac: `shasum -a 256 scripts/mtu2gmail.py`
- Linux: `sha256sum -c SHA256SUMS.txt`

## Something not working?
Open an issue (use the "DITS step did not work" form). Never post passwords, codes, tokens, credentials.json or token files.
