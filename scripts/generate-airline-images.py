#!/usr/bin/env python3
"""Generate WebP featured images for new airline guides via Supabase Edge Function."""
import base64
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "public", "images")
ENDPOINT = os.environ.get(
    "EO_IMAGE_ENDPOINT",
    "https://ehwjvuhbimqakvzqbvvg.supabase.co/functions/v1/equipajeordenado-images",
)
TOKEN = os.environ.get("EO_IMAGE_TOKEN", "")

TARGETS = [
    (
        "equipaje-de-mano-en-vueling-medidas-y-peso",
        "Bright sunny Mediterranean airport boarding gate in Barcelona with a sleek charcoal hardshell cabin carry-on suitcase and a compact dark underseat backpack sitting neatly beside modern glass terminal windows overlooking a commercial jet on the tarmac",
    ),
    (
        "equipaje-de-mano-en-viva-aerobus-medidas-y-peso",
        "Traveler standing inside a modern Mexican international airport departure terminal with a structured lightweight cabin trolley suitcase and an organized personal backpack resting beside polished floor tiles in warm morning sunlight",
    ),
    (
        "equipaje-de-mano-en-wizz-air-medidas-y-peso",
        "Compact softshell underseat travel backpack next to a slim four-wheel hard-shell carry-on trolley on a clean European airport lounge floor near boarding gates with soft natural daylight and shallow depth of field",
    ),
    (
        "equipaje-de-mano-en-iberia-express-medidas-y-peso",
        "Modern Spanish airport concourse in Madrid featuring a burgundy and dark navy cabin carry-on roller bag alongside a slim laptop personal bag ready for overhead bin boarding, warm architectural lighting",
    ),
    (
        "equipaje-de-mano-en-tap-air-portugal-medidas-y-peso",
        "Editorial travel scene in a bright Lisbon airport departure lounge showing a refined matte polycarbonate cabin suitcase and compact leather personal tote near sunlit windows with an aircraft wing visible outside",
    ),
    (
        "equipaje-de-mano-en-binter-medidas-y-peso",
        "Compact regional cabin carry-on suitcase and lightweight backpack inside a bright Canary Islands island-hopping airport terminal with coastal sunlight streaming through glass walls onto modern seating",
    ),
    (
        "equipaje-de-mano-en-arajet-medidas-y-peso",
        "Warm Caribbean international airport terminal departure area with a modern hardside carry-on suitcase and compact personal travel backpack prepared for a Latin American flight, crisp natural editorial lighting",
    ),
]


def generate_one(slug: str, prompt: str):
    out_path = os.path.join(OUT_DIR, f"{slug}.webp")
    payload = json.dumps({"slug": slug, "prompt": prompt}).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "x-eo-token": TOKEN,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if not data.get("ok") or not data.get("b64_json"):
        raise RuntimeError(f"{slug}: API failed: {data}")
    raw = base64.b64decode(data["b64_json"])
    if raw[:4] != b"RIFF" or raw[8:12] != b"WEBP":
        raise RuntimeError(f"{slug}: invalid WebP header {raw[:12]!r}")
    with open(out_path, "wb") as fh:
        fh.write(raw)
    return slug, len(raw), data.get("publicUrl")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    errors = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(generate_one, slug, prompt): slug for slug, prompt in TARGETS}
        for fut in as_completed(futs):
            slug = futs[fut]
            try:
                s, size, url = fut.result()
                print(f"OK {s}.webp ({size / 1024:.1f} KB) -> {url}")
            except Exception as e:
                print(f"ERR {slug}: {e}", file=sys.stderr)
                errors.append((slug, str(e)))
    if errors:
        sys.exit(1)
    print(f"All {len(TARGETS)} WebP images generated successfully.")


if __name__ == "__main__":
    main()
