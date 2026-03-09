#!/usr/bin/env python3

import requests
import argparse
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
import sys

requests.packages.urllib3.disable_warnings()

def check_endpoint(base_url, path, only_redirect, timeout):
    url = urljoin(base_url + "/", path.strip())

    try:
        r = requests.get(
            url,
            allow_redirects=False,
            timeout=timeout,
            verify=False
        )

        status = r.status_code

        if only_redirect:
            if 300 <= status < 400:
                location = r.headers.get("Location", "")
                print(f"[REDIRECT] {status} -> {url}  --> {location}")
        else:
            if status < 500:
                location = r.headers.get("Location", "")
                if location:
                    print(f"[{status}] {url}  --> {location}")
                else:
                    print(f"[{status}] {url}")

    except requests.exceptions.RequestException:
        pass


def main():
    parser = argparse.ArgumentParser(description="Endpoint Discovery Tool")

    parser.add_argument(
        "-u",
        "--url",
        required=True,
        help="Target URL (es: http://target.com)"
    )

    parser.add_argument(
        "-w",
        "--wordlist",
        required=True,
        help="Wordlist file"
    )

    parser.add_argument(
        "-t",
        "--threads",
        type=int,
        default=20,
        help="Numero thread (default 20)"
    )

    parser.add_argument(
        "-redirect",
        action="store_true",
        help="Mostra solo endpoint con redirect"
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=5,
        help="Timeout richieste"
    )

    args = parser.parse_args()

    try:
        with open(args.wordlist) as f:
            paths = [line.strip() for line in f if line.strip()]
    except:
        print("Errore wordlist")
        sys.exit(1)

    print(f"Scanning {len(paths)} endpoints...\n")

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        for path in paths:
            executor.submit(
                check_endpoint,
                args.url,
                path,
                args.redirect,
                args.timeout
            )


if __name__ == "__main__":
    main()