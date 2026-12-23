#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--metadata", required=True)
    parser.add_argument("--token", required=True)
    args = parser.parse_args()
    data = json.loads(Path(args.metadata).read_text(encoding="utf-8"))
    creds = Credentials.from_authorized_user_file(args.token, ["https://www.googleapis.com/auth/youtube.upload"])
    youtube = build("youtube", "v3", credentials=creds)
    body = {"snippet": {"title": data["title"], "description": data["description"], "tags": data.get("tags", []), "categoryId": "24"}, "status": {"privacyStatus": data.get("privacy", "unlisted"), "selfDeclaredMadeForKids": False}}
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(args.file, chunksize=-1, resumable=True))
    response = None
    while response is None:
        _, response = request.next_chunk()
    print(json.dumps({"video_id": response["id"], "url": f"https://youtu.be/{response['id']}"}, indent=2))


if __name__ == "__main__":
    main()

