#!/usr/bin/env python3
import argparse
import threading
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

WAIT_UNTIL = "domcontentloaded"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url", help="Vollständige HTTP(S)-URL")
    args = parser.parse_args()

    parsed = urlparse(args.url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        parser.error("Bitte eine vollständige HTTP(S)-URL angeben.")

    stop = threading.Event()

    def listen_for_enter():
        try:
            input("Enter stoppt die Reloads. ")
        except EOFError:
            pass
        stop.set()

    threading.Thread(
        target=listen_for_enter,
        daemon=True
    ).start()

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)

        try:
            page = browser.new_page()
            number = 0

            try:
                response = page.goto(
                    args.url,
                    wait_until=WAIT_UNTIL,
                    timeout=15000
                )

                status = response.status if response else None
                print(f"Start: HTTP {status}", flush=True)

                while not stop.is_set():
                    number += 1

                    response = page.reload(
                        wait_until=WAIT_UNTIL,
                        timeout=15000
                    )

                    status = response.status if response else None

                    print(
                        f"Reload {number}: HTTP {status}",
                        flush=True
                    )

            except Exception as error:
                print(f"Navigation fehlgeschlagen: {error}")

            print(f"Reloads beendet. Insgesamt: {number}")
            print("Das Browserfenster bleibt offen.")

            if not stop.is_set():
                stop.wait()

            try:
                input("Enter schließt den Browser. ")
            except EOFError:
                pass

        finally:
            browser.close()


if __name__ == "__main__":
    main()
