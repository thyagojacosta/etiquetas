import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(".")
ASSETS_DIR = ROOT / "assets"

THEMES = {
    "em-alta": [
        ("stitch", "#2563eb", "#bae6fd"),
        ("angel", "#ec4899", "#fbcfe8"),
        ("mario", "#e11d48", "#fecdd3"),
        ("capivara", "#92400e", "#fde68a"),
        ("fini", "#d946ef", "#fae8ff"),
        ("kpop", "#7c3aed", "#ede9fe"),
        ("boiadeirinha", "#b45309", "#fed7aa"),
        ("mascote", "#0d9488", "#99f6e4"),
        ("gabby", "#db2777", "#fbcfe8"),
        ("wandinha", "#1e1b4b", "#cbd5e1"),
    ],
    "disney": [
        ("frozen", "#0284c7", "#bae6fd"),
        ("mickey", "#dc2626", "#fecaca"),
        ("barbie", "#ec4899", "#fbcfe8"),
        ("ariel", "#0891b2", "#a5f3fc"),
        ("cinderela", "#3b82f6", "#dbeafe"),
        ("unicornio", "#a855f7", "#f3e8ff"),
        ("sereia", "#06b6d4", "#cffafe"),
    ],
    "herois-games": [
        ("aranha", "#dc2626", "#fecaca"),
        ("capitao", "#1d4ed8", "#bfdbfe"),
        ("ferro", "#b91c1c", "#fde68a"),
        ("thor", "#475569", "#cbd5e1"),
        ("liga", "#1e3a8a", "#bfdbfe"),
        ("hotwheels", "#ea580c", "#fed7aa"),
        ("gamer", "#6366f1", "#c7d2fe"),
        ("skate", "#0f766e", "#99f6e4"),
        ("amongus", "#ef4444", "#fecaca"),
    ],
    "animes": [
        ("naruto", "#f97316", "#fed7aa"),
        ("dragonball", "#ea580c", "#fde68a"),
        ("minions", "#eab308", "#fef08a"),
        ("cobrakai", "#111827", "#fef08a"),
    ],
    "futebol": [
        ("palmeiras", "#15803d", "#bbf7d0"),
        ("flamengo", "#b91c1c", "#fecaca"),
        ("vasco", "#18181b", "#e4e4e7"),
        ("esportes", "#0284c7", "#bae6fd"),
    ],
    "neutro": [
        ("dino", "#16a34a", "#bbf7d0"),
        ("safari", "#a16207", "#fef08a"),
        ("espaco", "#312e81", "#c7d2fe"),
        ("arcoiris", "#ec4899", "#fef08a"),
        ("geometrico", "#334155", "#e2e8f0"),
    ],
}

W, H = 1200, 600
themes_json = {"themes": {}}
font = ImageFont.load_default()

for folder, items in THEMES.items():
    out_dir = ASSETS_DIR / folder
    out_dir.mkdir(parents=True, exist_ok=True)

    for slug, accent, soft in items:
        img = Image.new("RGB", (W, H), soft)
        draw = ImageDraw.Draw(img)

        # Faixa decorativa lateral (deixa margem segura na esquerda para o texto da etiqueta)
        draw.ellipse((760, 70, 1140, 530), fill=accent)
        draw.rectangle((40, 40, W - 40, H - 40), outline=accent, width=6)
        draw.text((80, 90), f"{folder}/{slug}", fill="#0f172a", font=font)
        draw.text((80, 130), "1200x600 placeholder (sangria)", fill="#334155", font=font)

        rel_path = f"./assets/{folder}/{slug}.webp"
        img.save(ROOT / rel_path, "WEBP", quality=85)
        themes_json["themes"][slug] = {"url": rel_path, "accent": accent, "soft": soft}

(ROOT / "themes.json").write_text(
    json.dumps(themes_json, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)
print(f"Gerados {len(themes_json['themes'])} arquivos em assets/ e themes.json atualizado.")