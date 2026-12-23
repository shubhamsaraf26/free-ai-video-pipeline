# Free AI-to-YouTube Video Pipeline

This repository creates a short narrated video from a story brief and can upload it to YouTube through GitHub Actions.

## What is free

- Script generation: local Ollama model, with a deterministic fallback when Ollama is unavailable.
- Video assembly: FFmpeg and Pillow.
- Narration: optional `espeak-ng` system voice.
- Automation: GitHub Actions. Standard GitHub-hosted runners are free for public repositories; private repositories use the account's included Actions allowance.
- YouTube upload: YouTube Data API v3 with OAuth. Google may require a Cloud project, but the upload API itself is not a paid video-rendering service.

## Important limitation

The default workflow creates a narrated storyboard/animatic from generated scene cards. It does not claim to be a full generative live-action film. For cinematic AI images, run the workflow on your own GPU runner and add scene images under `assets/scenes/`, or connect the optional ComfyUI image-generation step described below. This avoids hidden paid APIs.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python scripts/generate_script.py \
  --brief "A rainy railway station mystery about a woman waiting for her brother" \
  --output work/screenplay.json

python scripts/render_video.py \
  --screenplay work/screenplay.json \
  --output output/video.mp4 \
  --workdir work
```

Install FFmpeg and, optionally, `espeak-ng` before rendering.

## Local AI script generation with Ollama

Install Ollama, then pull a small free model:

```bash
ollama pull llama3.2:3b
```

Set `OLLAMA_MODEL` if you prefer another local model. No API key is required.

## YouTube setup

1. Create a Google Cloud project and enable **YouTube Data API v3**.
2. Create an OAuth 2.0 Desktop App credential and download `client_secrets.json`.
3. Run the one-time authorization locally:

```bash
python scripts/youtube_auth.py --client-secrets client_secrets.json --token token.json
```

4. Base64 encode both JSON files and save them as GitHub Actions secrets:

```bash
base64 -i client_secrets.json | pbcopy
base64 -i token.json | pbcopy
```

Use secret names `YOUTUBE_CLIENT_SECRETS_B64` and `YOUTUBE_TOKEN_B64`.

The workflow defaults to `unlisted` for safety. Change the manual input to `public` only when you are ready.

## GitHub Actions

Run **Actions → AI Video Pipeline → Run workflow**. Inputs include the story brief, title, privacy status and whether to upload.

### Daily automatic stories

The workflow also runs automatically every day at **7:00 AM India Standard Time**. It selects a fresh original story prompt, generates the screenplay, renders the MP4, and uploads it to YouTube as **unlisted**. This is intentional for safety: review the first few videos before changing the scheduled privacy to `public` in `.github/workflows/ai-video.yml`.

GitHub may delay scheduled jobs by a few minutes during busy periods. The schedule runs from the repository's default branch, and the repository must remain enabled for GitHub Actions.

For local Ollama or GPU image generation, use a self-hosted runner with labels `self-hosted`, `linux`, `x64`, `video-ai`. The workflow still works on `ubuntu-latest` by using the deterministic script fallback and scene cards.

## Optional cinematic scene images

Place images at:

```text
assets/scenes/scene_01.png
assets/scenes/scene_02.png
...
```

The renderer automatically uses them instead of generated cards. This is the safest way to keep character continuity without paying for an API.
