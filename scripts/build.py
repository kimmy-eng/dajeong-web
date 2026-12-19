#!/usr/bin/env python3
"""dajeong-web 정적 사이트 빌드.

src/index.template.html + src/styles.css + src/styles-overrides.css + src/sprite.svg
+ src/sections/voucher.html + src/config.json  ->  index.html

사용:
    python3 scripts/build.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"


def main() -> None:
    cfg = json.loads((SRC / "config.json").read_text(encoding="utf-8"))
    template = (SRC / "index.template.html").read_text(encoding="utf-8")
    styles = (SRC / "styles.css").read_text(encoding="utf-8").strip()
    overrides = (SRC / "styles-overrides.css").read_text(encoding="utf-8").strip()
    sprite = (SRC / "sprite.svg").read_text(encoding="utf-8").strip()
    voucher = (SRC / "sections" / "voucher.html").read_text(encoding="utf-8").strip()

    html = template
    html = html.replace("{{STYLES}}", styles + "\n" + overrides)
    html = html.replace("{{SPRITE}}", sprite)
    html = html.replace("{{VOUCHER_SECTION}}", voucher)

    replacements = {
        "{{KAKAO_URL}}": cfg["kakao_url"],
        "{{PHONE_TEL}}": cfg["phone_tel"],
        "{{PHONE_DISPLAY}}": cfg["phone_display"],
        "{{EMAIL}}": cfg["email"],
        "{{STUDY_URL}}": cfg["study_url"],
        "{{STUDY_DATA_URL}}": cfg["study_data_url"],
        "{{STUDY_ADULT_EXCLUDE_JSON}}": json.dumps(cfg.get("study_adult_exclude_ids", []), ensure_ascii=False),
        "{{TEXTBOOK_LEAD}}": cfg["textbook_lead"],
    }
    for key, value in replacements.items():
        html = html.replace(key, value)

    leftover = [line for line in html.splitlines() if "{{" in line]
    if leftover:
        raise SystemExit("치환되지 않은 placeholder가 있습니다:\n" + "\n".join(leftover))

    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"built {out} ({len(html):,} chars)")


if __name__ == "__main__":
    main()
