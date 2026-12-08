# Playwright Reload Testing

Two small Python scripts for comparing browser navigation milestones in an isolated, authorized test environment using Playwright and Chromium.

## Scripts

| File | Navigation milestone |
| --- | --- |
| `reload_domcontentloaded.py` | Waits for the DOMContentLoaded event. |
| `reload_commit.py` | Waits for the navigation response and for the document to start loading. |

Both scripts use one visible browser page, perform sequential navigations, and log the main navigation HTTP status. Press Enter to request a stop; the current navigation may finish first. A second Enter closes the browser.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Local test example

In a separate terminal, start a local test server in a directory containing only non-sensitive test files:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Run either script in the activated environment:

```bash
python reload_domcontentloaded.py http://127.0.0.1:8000/
python reload_commit.py http://127.0.0.1:8000/
```

## Safety and scope

These scripts are intended for isolated local browser behavior experiments, not production load testing. They have no artificial interval or maximum iteration count and do not stop automatically on HTTP 429 or 503. They can generate excessive traffic. Never use them against third-party or shared services without explicit authorization. For production or shared environments, use bounded tests with rate limits, backoff, and automatic stops on overload signals instead.

Navigation errors and timeouts terminate the reload loop. Each navigation has a 15-second timeout. The scripts do not measure throughput or validate all subresource responses. Browser behavior and timing depend on the target and environment.

## Validation

No end-to-end browser execution or performance benchmark is claimed.
