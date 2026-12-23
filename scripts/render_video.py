#!/usr/bin/env python3
import argparse
import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


W, H = 1280, 720


def font(size: int):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/Library/Fonts/Arial.ttf"):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    words, lines, line = text.split(), [], ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if draw.textbbox((0, 0), candidate, font=fnt)[2] <= max_width:
            line = candidate
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def card(scene: dict, path: Path, index: int):
    colors = [(19, 29, 43), (35, 43, 57), (50, 38, 45), (25, 49, 53)]
    image = Image.new("RGB", (W, H), colors[index % len(colors)])
    draw = ImageDraw.Draw(image)
    # Rain-like lines give the fallback card a coherent visual language.
    for x in range(0, W, 24):
        draw.line((x, 0, x - 120, H), fill=(95, 125, 143), width=2)
    title_font, body_font, small_font = font(52), font(28), font(20)
    draw.rectangle((70, 70, W - 70, H - 70), outline=(206, 169, 105), width=3)
    draw.text((110, 110), f"SCENE {index + 1:02d}", fill=(206, 169, 105), font=small_font)
    draw.text((110, 170), scene.get("title", "Untitled"), fill="white", font=title_font)
    y = 270
    for line in wrap(draw, scene.get("visual", ""), body_font, W - 220):
        draw.text((110, y), line, fill=(225, 232, 236), font=body_font)
        y += 42
    draw.text((110, H - 130), "FREE AI VIDEO PIPELINE", fill=(160, 190, 195), font=small_font)
    image.save(path)


def run(cmd):
    print("+", " ".join(map(str, cmd)))
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--screenplay", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--workdir", default="work")
    args = parser.parse_args()
    screenplay = json.loads(Path(args.screenplay).read_text(encoding="utf-8"))
    work = Path(args.workdir)
    cards = work / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    scenes = screenplay["scenes"]
    concat = work / "concat.txt"
    lines = []
    for i, scene in enumerate(scenes):
        supplied = Path("assets/scenes") / f"scene_{i + 1:02d}.png"
        image = supplied if supplied.exists() else cards / f"scene_{i + 1:02d}.png"
        if not supplied.exists():
            card(scene, image, i)
        lines.append(f"file '{image.resolve()}'")
        lines.append(f"duration {max(3, int(scene.get('duration', 8)))}")
    # concat demuxer needs the final file repeated to honor the last duration.
    if scenes:
        lines.append(f"file '{Path(image).resolve()}'")
    concat.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    silent = work / "silent.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat), "-vf", "fps=24,format=yuv420p", "-movflags", "+faststart", str(silent)])

    narration = work / "narration.txt"
    narration.write_text("\n".join(s.get("narration", "") for s in scenes), encoding="utf-8")
    voice = work / "voice.wav"
    if shutil.which("espeak-ng"):
        run(["espeak-ng", "-f", str(narration), "-w", str(voice), "-s", "145", "-v", "en-us"])
    elif shutil.which("espeak"):
        run(["espeak", "-f", str(narration), "-w", str(voice), "-s", "145"])

    if voice.exists():
        run(["ffmpeg", "-y", "-i", str(silent), "-i", str(voice), "-filter_complex", "[1:a]apad[a]", "-map", "0:v", "-map", "[a]", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", str(out)])
    else:
        shutil.copy2(silent, out)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()

