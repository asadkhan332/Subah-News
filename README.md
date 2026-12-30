# Subah News

An AI-integrated automation that emails me the important tech, business and startup news every morning at 6:30, in simple Roman Urdu.

## The problem

Most tech and business news is in difficult English. Finding 7 stories and understanding them with AI help took me 13 minutes. Reading the digest took 3 minutes. (Each measured once.)

## How it works

1. **cron-job.org** triggers the workflow at 6:30 AM (Pakistan time)
2. **GitHub Actions** runs the Python code
3. **Python** collects the last 24 hours of news from TechCrunch, Dawn Business and CNBC, and removes stories already seen
4. **Gemini** picks up to 7 important stories and writes them in simple Roman Urdu
5. **Python** flags any number that is not found in the source
6. The digest is sent by **email**

The code decides the steps. AI only selects and writes. This is an automation, not an AI agent.

## Files

| File | Job |
|---|---|
| `fetch_news.py` | Collects news from RSS feeds |
| `memory.py` | Remembers seen links for 30 days |
| `summarize.py` | Sends the news to Gemini and formats the answer |
| `checks.py` | Checks the digest before sending |
| `test_checks.py` | Gives wrong data on purpose to test the checks |
| `send.py` | Sends the email and updates the memory |
| `instructions.txt` | Rules for the AI |
| `sent.json` | Links already seen (filled automatically) |
| `.github/workflows/daily.yml` | The GitHub Actions workflow |

It uses only the Python standard library.

## Run it yourself

1. Fork this repo and enable Actions
2. In **Settings > Secrets and variables > Actions**, add:
   - `GEMINI_API_KEY`
   - `GMAIL_ADDRESS`
   - `GMAIL_APP_PASSWORD` (a Gmail app password, not your normal password)
   - `OWNER_EMAIL` (who receives the digest)
3. Open **Actions > Subah News > Run workflow**

Never put keys or passwords in the code.

## 5-day test (26 to 30 December 2026)

| Check | Result |
|---|---|
| Emails that arrived on time | 5 out of 5 |
| Stories checked against the original article | 10 |
| Wrong numbers found | 0 |

## What broke

- **GitHub's schedule ran 6 hours late.** I moved the trigger to cron-job.org.
- **Gemini returned a 503 error.** I switched to a lighter model.
- **The language was too difficult.** I added a rule to use everyday words.

## Known limits

- The check catches wrong numbers, not wrong names or wrong meaning
- AI reads only the title and a short text, not the full article
- Only 3 news sources

## Next

Learn from my feedback by reading my email replies.

## Credits

The code was written with AI help. The design decisions, setup and testing are mine.

Feedback is welcome. Please open an issue.
