#!/usr/bin/env python3
import argparse
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--client-secrets", required=True)
    parser.add_argument("--token", default="token.json")
    args = parser.parse_args()
    flow = InstalledAppFlow.from_client_secrets_file(args.client_secrets, SCOPES)
    creds = flow.run_local_server(port=0)
    with open(args.token, "w", encoding="utf-8") as handle:
        handle.write(creds.to_json())
    print(f"Saved authorized token to {args.token}")


if __name__ == "__main__":
    main()

