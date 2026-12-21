#!/usr/bin/env python3
"""dajeong-web 정적 사이트 빌드.

src/index.template.html + src/styles.css + src/styles-overrides.css + src/sprite.svg
+ src/config.json  ->  index.html
src/study.template.html + src/config.json       ->  study/index.html  (DJ Tutor 미니노트)
src/privacy.template.html + src/config.json     ->  privacy/index.html (개인정보처리방침)
src/terms.template.html + src/config.json       ->  terms/index.html   (이용약관)

사용:
    python3 scripts/build.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"


def replacements_for(cfg: dict) -> dict:
    return {
        "{{KAKAO_URL}}": cfg["kakao_url"],
        "{{PHONE_TEL}}": cfg["phone_tel"],
        "{{PHONE_DISPLAY}}": cfg["phone_display"],
        "{{EMAIL}}": cfg["email"],
        "{{STUDY_URL}}": cfg["study_url"],
        "{{STUDY_DATA_URL}}": cfg["study_data_url"],
        "{{STUDY_ADULT_EXCLUDE_JSON}}": json.dumps(cfg.get("study_adult_exclude_ids", []), ensure_ascii=False),
        "{{TEXTBOOK_LEAD}}": cfg["textbook_lead"],
        "{{BIZ_NAME}}": cfg["biz_name"],
        "{{BIZ_CEO}}": cfg["biz_ceo"],
        "{{BIZ_REG_NO}}": cfg["biz_reg_no"],
        "{{BIZ_ADDRESS}}": cfg["biz_address"],
        "{{BIZ_LIFELONG_REG}}": cfg["biz_lifelong_reg"],
        "{{BIZ_MAIL_ORDER_NO}}": cfg["biz_mail_order_no"],
        "{{BIZ_COPYRIGHT}}": cfg["biz_copyright"],
    }


def apply_replacements(html: str, replacements: dict, name: str) -> str:
    for key, value in replacements.items():
        html = html.replace(key, value)
    leftover = [line for line in html.splitlines() if "{{" in line]
    if leftover:
        raise SystemExit(f"[{name}] 치환되지 않은 placeholder가 있습니다:\n" + "\n".join(leftover))
    return html


def main() -> None:
    cfg = json.loads((SRC / "config.json").read_text(encoding="utf-8"))
    repl = replacements_for(cfg)

    template = (SRC / "index.template.html").read_text(encoding="utf-8")
    styles = (SRC / "styles.css").read_text(encoding="utf-8").strip()
    overrides = (SRC / "styles-overrides.css").read_text(encoding="utf-8").strip()
    sprite = (SRC / "sprite.svg").read_text(encoding="utf-8").strip()

    html = template
    html = html.replace("{{STYLES}}", styles + "\n" + overrides)
    html = html.replace("{{SPRITE}}", sprite)
    html = apply_replacements(html, repl, "index.html")

    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"built {out} ({len(html):,} chars)")

    study_tpl = SRC / "study.template.html"
    if study_tpl.exists():
        study_html = apply_replacements(study_tpl.read_text(encoding="utf-8"), repl, "study/index.html")
        study_out = ROOT / "study" / "index.html"
        study_out.parent.mkdir(parents=True, exist_ok=True)
        study_out.write_text(study_html, encoding="utf-8")
        print(f"built {study_out} ({len(study_html):,} chars)")

    # 법적 고지 페이지: /privacy/ · /terms/
    for name in ("privacy", "terms"):
        legal_tpl = SRC / f"{name}.template.html"
        if legal_tpl.exists():
            legal_html = apply_replacements(legal_tpl.read_text(encoding="utf-8"), repl, f"{name}/index.html")
            legal_out = ROOT / name / "index.html"
            legal_out.parent.mkdir(parents=True, exist_ok=True)
            legal_out.write_text(legal_html, encoding="utf-8")
            print(f"built {legal_out} ({len(legal_html):,} chars)")


if __name__ == "__main__":
    main()
