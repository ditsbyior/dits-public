#!/usr/bin/env python3
# =====================================================================
# mtu2gmail.py  |  DITS D20625  |  SCRIPT REV C  |  12-28-2026  |  CMAX
# Duplicate every email in a school Google (Gmail) account into a
# personal Gmail account, under ONE label, with no duplicates on rerun.
#
# VERIFY BEFORE RUNNING (compare to the SHA256 printed in the DITS and
# in mtu2gmail.py.sha256):
#   Windows : Get-FileHash .\mtu2gmail.py -Algorithm SHA256
#   Mac     : shasum -a 256 mtu2gmail.py
#   Linux   : sha256sum mtu2gmail.py
#
# REV C 12-28-2026: messages with accented letters or curly quotes failed
#   on Windows ("ascii codec can't encode"). Non-ASCII messages now use
#   the resumable upload. Fix and report by u/Jafranci715 on r/MTU. Thank you.
#
# PROBLEMS: github.com/ditsbyior/dits-public/issues (never post passwords,
#   codes, tokens, credentials.json or token_*.json files).
#
# RUN IN A NORMAL (NOT ADMIN / NOT ROOT) TERMINAL. The script refuses root.
#
# WHAT IT DOES
#   - SOURCE (school) account: READ ONLY (gmail.readonly scope). Never changes it.
#   - DEST (personal) account: ADD ONLY. Imports messages (messages.import,
#     not insert, so Gmail scans them like normal mail) and creates labels.
#     It never deletes, trashes, sends or removes labels.
#   - All copies go under one label = the school address, e.g.
#       you@mtu.edu            (root label)
#       you@mtu.edu/_INBOX     (was in Inbox)
#       you@mtu.edu/_SENT      (was Sent)
#       you@mtu.edu/<label>    (your school labels, nested)
#   - Before each import it searches the personal account for the same
#     Message-ID; if found it only adds labels (no duplicate).
#   - done.tsv  = every finished message (so reruns skip it)
#   - failed.tsv + failed_eml/ = anything Gmail refused (kept as .eml)
#
# SETUP (once): pip install google-api-python-client google-auth-oauthlib
#   Put YOUR OWN OAuth "Desktop app" client file next to this script as
#   credentials.json (see the DITS, section 5B). No one else's keys.
#
# USE
#   python3 mtu2gmail.py login            # sign in SOURCE, then DEST (browser)
#   python3 mtu2gmail.py count            # dry run: how many would be duplicated
#   python3 mtu2gmail.py copy --limit 50  # test on 50 messages first
#   python3 mtu2gmail.py copy             # full run (safe to stop/restart)
#   python3 mtu2gmail.py copy --after 2026/12/20   # catch-up before cutoff
#   python3 mtu2gmail.py check            # counts: source vs personal label
# =====================================================================
import argparse, base64, csv, json, os, sys, time, random
from email.parser import BytesHeaderParser

REV = 'C'
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
DST_SCOPES = ['https://www.googleapis.com/auth/gmail.modify']  # import + labels + search, no send
SYSTEM_MAP = {'INBOX': '_INBOX', 'SENT': '_SENT', 'DRAFT': '_DRAFTS'}
KEEP_FLAGS = ('UNREAD', 'STARRED', 'IMPORTANT')
SKIP_QUERY = '-in:spam -in:trash'


def refuse_root():
    if hasattr(os, 'geteuid') and os.geteuid() == 0:
        sys.exit('STOP: do not run as root/sudo. Open a normal terminal.')
    if os.name == 'nt':
        try:
            import ctypes
            if ctypes.windll.shell32.IsUserAnAdmin():
                sys.exit('STOP: do not run as Administrator. Open a normal terminal.')
        except Exception:
            pass


def service(which):
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    scopes = SRC_SCOPES if which == 'source' else DST_SCOPES
    tok = os.path.join(HERE, f'token_{which}.json')
    creds = Credentials.from_authorized_user_file(tok, scopes) if os.path.exists(tok) else None
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
        except Exception:
            creds = None
    if not creds or not creds.valid:
        cj = os.path.join(HERE, 'credentials.json')
        if not os.path.exists(cj):
            sys.exit('Missing credentials.json (your own OAuth Desktop client). See DITS section 5.')
        print(f'\n>>> Sign in to the {which.upper()} account in the browser window that opens.')
        print('    SOURCE = school account. DEST = personal Gmail. Pick the right one.\n')
        creds = InstalledAppFlow.from_client_secrets_file(cj, scopes).run_local_server(port=0)
        open(tok, 'w').write(creds.to_json())
    return build('gmail', 'v1', credentials=creds, cache_discovery=False)


def call(req, tries=7):
    from googleapiclient.errors import HttpError
    for n in range(tries):
        try:
            return req.execute()
        except HttpError as e:
            code = getattr(e.resp, 'status', 0)
            if code in (429, 500, 502, 503) or (code == 403 and 'RateLimitExceeded' in str(e).replace('rate','Rate')):
                time.sleep(min(60, 2 ** n) + random.random())
                continue
            raise
        except (OSError, TimeoutError):
            time.sleep(min(60, 2 ** n) + random.random())
    return req.execute()


def me(svc):
    return call(svc.users().getProfile(userId='me'))['emailAddress']


def list_ids(svc, query):
    ids, tok = [], None
    while True:
        r = call(svc.users().messages().list(userId='me', q=query, maxResults=500,
                                             pageToken=tok, includeSpamTrash=False))
        ids += [m['id'] for m in r.get('messages', [])]
        tok = r.get('nextPageToken')
        print(f'\r  listed {len(ids):,}', end='', flush=True)
        if not tok:
            print()
            return ids


def read_done():
    p = os.path.join(HERE, 'done.tsv')
    if not os.path.exists(p):
        return set()
    return {row[0] for row in csv.reader(open(p), delimiter='\t') if row}


def log(name, row):
    with open(os.path.join(HERE, name), 'a', newline='') as f:
        csv.writer(f, delimiter='\t').writerow(row)


class Labels:
    def __init__(self, dst, root):
        self.dst, self.root = dst, root
        self.ids = {l['name']: l['id'] for l in call(dst.users().labels().list(userId='me'))['labels']}

    def get(self, name):
        parts = name.split('/')
        for k in range(1, len(parts) + 1):
            p = '/'.join(parts[:k])
            if p not in self.ids:
                body = {'name': p, 'labelListVisibility': 'labelShow', 'messageListVisibility': 'show'}
                self.ids[p] = call(self.dst.users().labels().create(userId='me', body=body))['id']
        return self.ids[name]


def message_id(raw):
    try:
        head = raw.split(b'\r\n\r\n', 1)[0][:600000]
        mid = (BytesHeaderParser().parsebytes(head).get('Message-ID') or '').strip().strip('<>').strip()
        return mid if mid and '"' not in mid and ' ' not in mid else None
    except Exception:
        return None


def cmd_login(_):
    s, d = service('source'), service('dest')
    a, b = me(s), me(d)
    print(f'SOURCE (read only): {a}\nDEST   (add only) : {b}')
    if a.lower() == b.lower():
        sys.exit('STOP: source and dest are the same account. Run login again with the right accounts.')


def cmd_count(a):
    s = service('source')
    q = SKIP_QUERY + (f' after:{a.after}' if a.after else '')
    ids = list_ids(s, q)
    done = read_done()
    left = [i for i in ids if i not in done]
    print(f'Source {me(s)}: {len(ids):,} messages match. Not yet duplicated: {len(left):,}')


def cmd_copy(a):
    s, d = service('source'), service('dest')
    src, dst = me(s), me(d)
    if src.lower() == dst.lower():
        sys.exit('STOP: source and dest are the same account.')
    root = a.label or src
    print(f'Duplicating {src} -> {dst} under label "{root}" (source read only, dest add only)')
    src_names = {l['id']: l['name'] for l in call(s.users().labels().list(userId='me'))['labels']
                 if l.get('type') == 'user'}
    L = Labels(d, root)
    done = read_done()
    q = SKIP_QUERY + (f' after:{a.after}' if a.after else '')
    ids = [i for i in list_ids(s, q) if i not in done]
    if a.limit:
        ids = ids[:a.limit]
    os.makedirs(os.path.join(HERE, 'failed_eml'), exist_ok=True)
    t0, ok, bad = time.time(), 0, 0
    for n, i in enumerate(ids, 1):
        if os.path.exists(os.path.join(HERE, 'STOP')):
            print('\nSTOP file found. Stopping cleanly. Rerun to continue.')
            break
        raw = b''
        try:
            m = call(s.users().messages().get(userId='me', id=i, format='raw'))
            raw = base64.urlsafe_b64decode(m['raw'] + '==')
            lab = {L.get(root)}
            for x in m.get('labelIds', []):
                if x in SYSTEM_MAP:
                    lab.add(L.get(f'{root}/{SYSTEM_MAP[x]}'))
                elif x in src_names:
                    lab.add(L.get(f'{root}/{src_names[x]}'))
                elif x in KEEP_FLAGS:
                    lab.add(x)
            mid = message_id(raw)
            hit = None
            if mid:
                r = call(d.users().messages().list(userId='me', q=f'rfc822msgid:{mid}', maxResults=1))
                hit = (r.get('messages') or [{}])[0].get('id')
            if hit:
                call(d.users().messages().modify(userId='me', id=hit,
                                                 body={'addLabelIds': sorted(lab - {'UNREAD'})}))
                log('done.tsv', [i, hit, 'already-there'])
            else:
                from googleapiclient.http import MediaInMemoryUpload
                media = MediaInMemoryUpload(raw, mimetype='message/rfc822', resumable=len(raw) > 5_000_000 or not raw.isascii())
                r = call(d.users().messages().import_(userId='me', body={'labelIds': sorted(lab)},
                                                     media_body=media, internalDateSource='dateHeader',
                                                     neverMarkSpam=True))
                log('done.tsv', [i, r['id'], 'imported'])
            ok += 1
        except Exception as e:
            bad += 1
            log('failed.tsv', [i, str(e)[:300]])
            if raw:
                open(os.path.join(HERE, 'failed_eml', f'{i}.eml'), 'wb').write(raw)
        if n % 25 == 0 or n == len(ids):
            rate = n / max(1, time.time() - t0)
            print(f'\r  {n:,}/{len(ids):,}  ok {ok:,}  failed {bad:,}  {rate:.1f}/s', end='', flush=True)
    print(f'\nDone this run: {ok:,} ok, {bad:,} failed (see failed.tsv and failed_eml/).')


def cmd_check(a):
    s, d = service('source'), service('dest')
    root = a.label or me(s)
    n_src = len(list_ids(s, SKIP_QUERY))
    L = {l['name']: l['id'] for l in call(d.users().labels().list(userId='me'))['labels']}
    if root not in L:
        sys.exit(f'Label "{root}" not found in personal Gmail yet.')
    tot = call(d.users().labels().get(userId='me', id=L[root])).get('messagesTotal')
    print(f'Source messages (no spam/trash): {n_src:,}\nPersonal label "{root}": {tot:,}')
    print('Label can be a little higher (older duplicates) or lower by the number in failed.tsv.')


if __name__ == '__main__':
    refuse_root()
    ap = argparse.ArgumentParser(description=f'mtu2gmail REV {REV} (DITS D20625)')
    ap.add_argument('cmd', choices=['login', 'count', 'copy', 'check'])
    ap.add_argument('--after', help='only mail after this date, YYYY/MM/DD (catch-up)')
    ap.add_argument('--limit', type=int, help='only this many messages (test run)')
    ap.add_argument('--label', help='root label name (default: the school address)')
    a = ap.parse_args()
    {'login': cmd_login, 'count': cmd_count, 'copy': cmd_copy, 'check': cmd_check}[a.cmd](a)
