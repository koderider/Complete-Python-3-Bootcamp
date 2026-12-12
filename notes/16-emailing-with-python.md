# 16 · Emailing with Python

> **Original notebooks:** [`16-Emailing-with-Python/`](../16-Emailing-with-Python/)
> [Index](README.md) · **Previous:** [15 · PDFs & CSV](15-pdfs-and-spreadsheets.md) · **Next:** [17 · Advanced data structures](17-advanced-data-structures.md)

Python's standard library speaks the two classic mail protocols: **SMTP** for sending (`smtplib`) and **IMAP** for reading (`imaplib`). The `email` package builds and parses the messages themselves.

```mermaid
flowchart LR
    subgraph Send
        Y["your script"] -->|"smtplib<br/>SMTP over TLS, port 465/587"| S["SMTP server<br/>smtp.example.com"]
    end
    S -->|"delivery"| MB[("recipient's mailbox")]
    subgraph Read
        MB -->|"imaplib<br/>IMAP over TLS, port 993"| R["your script"]
    end
```

## ⚠️ Authentication in 2026: read this first

The course logs in with your normal email password. **That no longer works with the big providers:**

| Provider | What you need |
|---|---|
| Gmail | 2-Step Verification turned on, then an **App Password** (16 characters), or OAuth2. "Less secure app access" was removed in 2022 |
| Outlook.com / Microsoft 365 | Microsoft is retiring password ("basic") authentication for SMTP. Plan on **OAuth2**, or use the Microsoft Graph API |
| Yahoo, iCloud, others | usually an app-specific password |

**Never hard-code credentials.** The course uses `getpass.getpass()` (it prompts without echoing the password). For scripts, read from an environment variable or a secrets manager.

## Building a message (the modern `EmailMessage` API)

```python
from email.message import EmailMessage

msg = EmailMessage()
msg["From"] = "me@example.com"
msg["To"] = "you@example.com"
msg["Subject"] = "Weekly report"
msg.set_content("Hi,\n\nThe report is attached.\n")              # plain-text body
msg.add_alternative("<p>Hi,</p><p>The report is <b>attached</b>.</p>", subtype="html")
msg.add_attachment(b"id,total\n1,42\n", maintype="text", subtype="csv",
                   filename="report.csv")

assert msg["Subject"] == "Weekly report"
assert msg.is_multipart()
assert [p.get_filename() for p in msg.iter_attachments()] == ["report.csv"]
```

> **Outdated in older tutorials:** manually composing `"Subject: ...\n\nbody"` strings, or stacking `MIMEMultipart`/`MIMEText` objects. `EmailMessage` (3.6+) handles headers, encoding and attachments for you.

## Sending

```py
import os
import smtplib
import ssl

context = ssl.create_default_context()
with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:   # implicit TLS
    server.login("me@gmail.com", os.environ["SMTP_APP_PASSWORD"])
    server.send_message(msg)

# Port 587 alternative: start in plain text, then upgrade the connection to TLS
with smtplib.SMTP("smtp.example.com", 587) as server:
    server.starttls(context=context)
    server.login(user, password)
    server.send_message(msg)
```

The course's step-by-step version (`ehlo()`, `starttls()`, `login()`, `sendmail()`, `quit()`) does the same thing. The `with` block replaces the manual `quit()`.

## Reading and searching mail

```py
import email
import imaplib
from email import policy

with imaplib.IMAP4_SSL("imap.gmail.com") as mail:
    mail.login("me@gmail.com", os.environ["IMAP_APP_PASSWORD"])
    mail.select("inbox")
    status, data = mail.search(None, '(FROM "boss@example.com" SINCE "01-Dec-2026")')
    for num in data[0].split():
        _, msg_data = mail.fetch(num, "(RFC822)")
        message = email.message_from_bytes(msg_data[0][1], policy=policy.default)
        print(message["Subject"], message.get_body(preferencelist=("plain",)).get_content())
```

| IMAP search key | Example |
|---|---|
| `FROM` / `TO` / `SUBJECT` | `'SUBJECT "invoice"'` |
| `SINCE` / `BEFORE` / `ON` | `'SINCE "01-Dec-2026"'` (format DD-Mon-YYYY) |
| `UNSEEN` / `SEEN` | unread / read messages |
| `BODY "text"` | text anywhere in the body |
| combine | `'(UNSEEN FROM "x@example.com")'` (a space means AND) |

Parsing works offline too:

```python
import email
from email import policy

raw = msg.as_bytes()                                         # the message built above
parsed = email.message_from_bytes(raw, policy=policy.default)  # policy.default = modern API
assert parsed["To"] == "you@example.com"
assert "attached" in parsed.get_body(preferencelist=("plain",)).get_content()
```

## Testing without spamming real people

- Run a local fake SMTP server that just prints the mail it receives: `uvx aiosmtpd -n -l localhost:8025`, then `smtplib.SMTP("localhost", 8025)`. (The old standard-library `smtpd` module was removed in Python 3.12.)
- Or use a mail-catcher tool such as Mailpit.

## Exercise ideas (from the course, reworded)

- A scheduled script that emails you a daily summary: the weather, top headlines, or a CSV report from [15](15-pdfs-and-spreadsheets.md).
- An inbox watcher that saves attachments from a given sender into a folder.
- A "reminder" script that sends birthday emails from a CSV of names and dates.

> **For anything beyond personal scripts:** transactional email services (Amazon SES, SendGrid, Postmark and others) have proper APIs, deliverability tooling and bounce handling. Raw SMTP from a home server mostly ends up in spam folders.
