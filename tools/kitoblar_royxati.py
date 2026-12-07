"""O'qish papkasidagi kitob/darslik fayllarini ro'yxatga oladi va manbalar/kitoblar.json ga yozadi.

    python tools/kitoblar_royxati.py "C:/Users/zav/Desktop/O'qish uchun" D:/RespectSchool_AI_Baza

Har bir noyob fayl uchun: stek, til, sahifalar (taxminiy), matni ajraladimi (yoki faqat rasm), holat.
Bir xil fayllar (nusxalar) bitta yozuv bo'ladi. Faqat fayl nomlari va o'lchovlar saqlanadi — kitob matni emas.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2]) / "manbalar" / "kitoblar.json"
EXT = {".pdf", ".epub", ".pptx", ".docx"}
SKIP_WORDS = ["mehnat", "photoshop", "napoleon", "2_5397573117000323733", "warehouse"]

RULES = [
    ("aiogram", r"aiogram|telegram"), ("fastapi", r"fastapi|любанович|lyubanovich|jwt"), ("react", r"react|дронов"),
    ("typescript", r"typescript"), ("sass", r"sass"), ("css", r"css|flexbox"), ("html", r"html"),
    ("javascript", r"javascript|франческо|js_|array_methods|frontend"),
    ("python", r"python|oops|tuple|classes and objects|encapsulation|method overloading|access modifiers|break, continue|shart operator|string method|мэтиз"),
    ("postgresql", r"jadvallar|sql|postgres"), ("docker", r"docker"), ("csharp", r"васильев"),
    ("javascript", r"obyektga"),
]


def stack(name):
    n = name.lower()
    for s, pat in RULES:
        if re.search(pat, n):
            return s
    return "boshqa"


def lang(name, sample):
    if re.search(r"[а-яА-Я]{4,}", name + sample[:3000]):
        return "ru"
    if re.search(r"\b(va|uchun|bilan|nima|bo`l|bo'l)\b", (name + " " + sample[:3000]).lower()):
        return "uz"
    return "en"


def pdf_info(p):
    try:
        txt = subprocess.run(["pdftotext", "-enc", "UTF-8", "-l", "8", str(p), "-"], capture_output=True, timeout=120).stdout.decode("utf8", "replace")
    except Exception:
        txt = ""
    raw = p.read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", raw))
    return pages, txt


rows, seen = [], {}
for p in sorted(SRC.rglob("*")):
    if p.suffix.lower() not in EXT or "node_modules" in p.parts:
        continue
    if any(w in p.name.lower() for w in SKIP_WORDS):
        continue
    with p.open("rb") as f:
        h = hashlib.md5(f.read(1 << 20)).hexdigest() + str(p.stat().st_size)
    if h in seen:
        seen[h]["nusxalar"] += 1
        continue
    pages, sample = (pdf_info(p) if p.suffix.lower() == ".pdf" else (0, ""))
    chars_per_page = len(sample.strip()) / max(1, min(pages, 8)) if pages else 0
    if p.suffix.lower() != ".pdf":
        matn = "boshqa format (alohida o'qiladi)"
    elif chars_per_page > 400:
        matn = "matn ajraladi"
    elif chars_per_page > 50:
        matn = "qisman (asosan rasm/slayd)"
    else:
        matn = "faqat rasm (OCR kerak)"
    row = {"fayl": str(p.relative_to(SRC)), "stek": stack(p.name), "til": lang(p.name, sample),
           "hajm_mb": round(p.stat().st_size / 1048576, 1), "sahifalar": pages or None, "matn": matn,
           "holat": "o'qilmagan", "nusxalar": 1, "izoh": ""}
    if "oceanofpdf" in sample.lower():
        row["izoh"] = "OceanofPDF belgisi — ruxsatsiz tarqatilgan nusxa, ishlatilmaydi"
    seen[h] = row
    rows.append(row)

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf8")
from collections import Counter
print(len(rows), "ta noyob fayl")
print(Counter(r["stek"] for r in rows))
print(Counter(r["matn"] for r in rows))
