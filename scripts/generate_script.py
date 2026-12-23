#!/usr/bin/env python3
import argparse
import json
import os
from pathlib import Path

import requests


def fallback(brief: str) -> dict:
    title = "The Last Train from Platform 4" if "train" in brief.lower() else "A Small Story in the Rain"
    return {
        "title": title,
        "description": brief,
        "scenes": [
            {"duration": 8, "title": "The station", "visual": "A quiet station at night in heavy rain.", "narration": brief},
            {"duration": 8, "title": "The waiting", "visual": "A lone figure waits beneath a practical station light.", "narration": "Some promises survive because nobody says they are over."},
            {"duration": 8, "title": "The arrival", "visual": "Footsteps approach from a dim footbridge.", "narration": "Then, at the hour they remembered, someone arrives."},
            {"duration": 8, "title": "The answer", "visual": "Two people sit together and share food in silence.", "narration": "No apology is needed when the waiting finally ends."},
        ],
        "tags": ["short film", "cinematic story", "emotional drama", "rainy night", "human story"],
    }


def ask_ollama(brief: str, model: str, url: str) -> dict:
    prompt = f"""Create a concise production plan for a free 32-second narrated cinematic animatic.
Return JSON only with keys: title, description, scenes, tags.
scenes must be an array of 4 objects with integer duration seconds, title, visual and narration.
Keep the story grounded, emotionally restrained, and suitable for all audiences.
Story brief: {brief}"""
    response = requests.post(
        f"{url.rstrip('/')}/api/generate",
        json={"model": model, "prompt": prompt, "stream": False, "format": "json"},
        timeout=180,
    )
    response.raise_for_status()
    text = response.json().get("response", "")
    data = json.loads(text)
    if not isinstance(data.get("scenes"), list) or not data["scenes"]:
        raise ValueError("Ollama returned no scenes")
    return data


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--brief", required=True)
    parser.add_argument("--output", default="work/screenplay.json")
    args = parser.parse_args()
    model = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    url = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
    try:
        data = ask_ollama(args.brief, model, url)
        data["generator"] = f"ollama:{model}"
    except Exception as exc:
        print(f"Ollama unavailable; using free deterministic fallback: {exc}")
        data = fallback(args.brief)
        data["generator"] = "deterministic-fallback"
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()

