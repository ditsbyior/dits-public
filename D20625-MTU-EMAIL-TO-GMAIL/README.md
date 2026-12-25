# D20625 - MTU EMAIL TO GMAIL (REV C)

Michigan Tech retires alumni email accounts on 01-04-2027. Forwarding sign-up closes 12-31-2026 (apps.mtu.edu > Alumni Email Address).

This DITS duplicates your whole mtu.edu Google mailbox into your personal Gmail, keeps a 3-2-1 backup, and moves your logins. Done in 13 steps.

- PATH A (the method that worked for CMAX, about 370,000 messages): `scripts/mtu2gmail.py`. Read only on MTU, add only on Gmail, one label with your folders nested, no duplicates on rerun.
- PATH B (no code): Google Takeout of the MTU account, kept offline; optional GYB restore-mbox into Gmail.
- The MTU-listed Google Transfer tool did not bring over everything for CMAX in three tries. If you use it, check your counts.

## How this DITS works
1. **Today:** register forwarding at apps.mtu.edu so mail sent to your mtu.edu address keeps reaching you after 01-04-2027.
2. **Copy:** pick Path A or Path B. Path A copies every message into your Gmail under one label named for your mtu.edu address, with your MTU labels nested under it. Nothing in MTU is changed or deleted.
3. **Check:** compare message counts between MTU and Gmail. The DITS shows how.
4. **Back up:** download a Google Takeout of MTU and keep it offline. With the Gmail copy, that is your 3-2-1 backup.
5. **Move logins:** list every account that uses your mtu.edu address and switch it to your Gmail, banks and government first.
6. **Until 01-04-2027:** rerun Path A to catch new mail. Reruns skip what is already copied.

New to code? Attach the PDF to any AI assistant and paste `D20625 AI PROMPT - REV B.txt`. It goes one step at a time and asks before every change.

Independent guide by a Michigan Tech alumnus. Not affiliated with or endorsed by Michigan Technological University or Google. Official pages win:
- https://blogs.mtu.edu/alumni/2026/12/08/changes-to-alumni-mtu-edu-email-accounts/
- https://servicedesk.mtu.edu/TDClient/1801/Portal/KB/Article/147616/Michigan-Tech-Google-Account-Access-Eligibility-and-Data-Transfer
- MTU IT help: it-help@mtu.edu

## Files
| FILE | WHAT |
|---|---|
| DITS - MTU EMAIL TO GMAIL - REV C_12252026.pdf | The DITS |
| D20625 AI PROMPT - REV B.txt | The whole AI prompt, plain text (same as PDF section 9) |
| scripts/mtu2gmail.py | Path A script |
| SHA256SUMS.txt | SHA256 of every file above |

## Check before you run
- Windows: `Get-FileHash .\scripts\mtu2gmail.py -Algorithm SHA256`
- Mac: `shasum -a 256 scripts/mtu2gmail.py`
- Linux: `sha256sum -c SHA256SUMS.txt`

## Something not working?
Open an issue (use the "DITS step did not work" form). Never post passwords, codes, tokens, credentials.json or token files.

## What CMAX uses (referral disclosure)
Any AI assistant works with this DITS. I use Hark, the AI assistant that helped me run this whole move. Friend link: https://hark.com/r/DNWYS7 (referral link; if you join, I may get a free month). A DITS on how I set up Hark safely is coming next.
