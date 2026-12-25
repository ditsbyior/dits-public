# DNNNNN - SUBJECT

One line: what this DITS gets done and for who.

| FIELD | VALUE |
|---|---|
| DITS | DNNNNN |
| REV | A |
| DATE | MM-DD-YYYY |
| STATUS | DRAFT / RELEASED |
| TIME SAVED | about X HR -> Y MIN |

## Files
| FILE | WHAT IT IS |
|---|---|
| DITS - SUBJECT - REV A_MMDDYYYY.pdf | The guide |
| DNNNNN AI PROMPT - REV A.txt | Copy-paste prompt for any AI assistant |
| scripts/ | Supplied scripts (MIT), each with its REV and verify command |
| SHA256SUMS.txt | SHA256 of every file above |

## Check before you use
Windows: `Get-FileHash <file> -Algorithm SHA256`
Mac/Linux: `shasum -a 256 <file>`

## Release
Folder name DNNNNN-SUBJECT-WITH-HYPHENS. Publish with tag DNNNNN-REV-A.
