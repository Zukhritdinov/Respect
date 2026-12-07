"""Eski FastAPI darslaridagi interaktiv simulyatorlarni zaxiradan ajratib, simulyatorlar.json ga yozadi.

Qayta yozilgan darslarda simulyatorlar yo'qolgan edi. Ularning HTML'i zaxira arxivida (respect-school.zip), ishlatadigan JavaScript
kodi esa frontend/public/legacy.js da. Bu skript bloklarni ajratadi va yangi darslarga moslaydi; yig'uvchi (build.py) ularni
dars xulosasidan oldin joylaydi. "To'g'ri/noto'g'ri" o'yinlari olinmaydi: ularning javoblari brauzerga ochiq yuboriladi.

    backend\\.venv\\Scripts\\python.exe -X utf8 tools\\fastapi_course\\simulyatorlarni_ajratish.py [arxiv.zip]
"""
import json
import re
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
ZIP = Path(sys.argv[1] if len(sys.argv) > 1 else r"D:\respect-school.zip")
VOID = {"input", "br", "img", "hr", "meta", "link", "source", "wbr"}

# Eski dars -> yangi dars (ko'rsatilmaganlari o'z raqamida qoladi)
MAP = {
    "3.3": "3.2", "3.4": "3.3", "3.5": "3.3", "3.6": "3.1", "3.7": "3.4", "3.8": "3.4",
    "4.2": "4.1", "4.3": "4.1", "4.4": "4.2", "4.5": "4.3", "4.6": "4.4", "4.7": "4.2", "4.8": "4.4",
    "5.2": "5.1", "5.3": "5.2", "5.4": "5.2", "5.5": "5.3", "5.6": "5.2", "5.7": "5.4", "5.8": "5.4",
    "6.2": "6.1", "6.3": "6.2", "6.4": "6.2", "6.5": "6.3", "6.7": "6.4", "6.8": "6.2",
    "7.3": "7.2", "7.4": "7.2", "7.5": "7.3", "7.6": "7.4", "7.7": "7.4", "7.8": "7.4",
    "8.3": "8.1", "8.5": "8.3", "9.4": "9.1", "9.5": "9.2", "10.4": "10.3", "10.5": "10.4",
    "11.2": "11.1", "11.4": "11.2", "11.5": "11.3", "12.2": "12.1", "12.3": "12.2", "12.5": "12.4", "12.6": "12.3",
    "13.4": "13.3", "14.2": "14.3", "14.3": "14.2", "15.3": "15.2", "16.3": "16.2", "16.5": "16.3",
    "17.3": "17.1", "17.4": "17.2", "18.3": "18.1", "18.4": "18.2", "18.5": "18.1",
    "19.2": "19.1", "19.4": "19.2", "19.5": "19.3", "20.2": "20.1", "20.3": "20.2", "21.3": "21.1", "22.3": "22.1",
    "23.4": "23.1", "23.5": "23.2", "26.2": "26.3", "31.2": "31.1", "36.2": "36.1", "42.2": "42.1",
    "50.2": "50.1", "62.2": "35.3", "87.2": "87.1",
    "105.2": "105.1", "105.3": "105.1", "105.4": "105.2", "105.5": "105.2", "105.6": "105.3", "105.7": "105.4", "105.9": "105.5", "105.10": "105.6",
    "106.2": "106.1", "106.5": "106.1", "106.6": "106.2", "106.7": "106.2", "106.8": "106.3", "106.10": "106.5", "106.11": "106.5",
    "107.2": "107.1", "107.6": "107.2", "107.7": "107.3", "107.8": "107.4", "107.9": "107.5", "107.10": "107.5", "107.11": "107.6",
    "108.5": "108.1", "108.6": "108.2", "108.7": "108.2", "108.8": "108.3", "108.9": "108.5", "108.10": "108.5",
    "109.3": "109.1", "109.5": "109.2", "109.6": "109.2", "109.7": "109.2", "109.8": "109.3", "109.9": "109.3", "109.10": "109.3", "109.11": "109.4", "109.12": "109.5",
}
# Yangi darsga mos kelmaydigan yoki noto'g'ri deb topilgan eski simulyatorlar: {eski dars: sabab}
TASHLANDI = {
    "2.4": "test o'yini (javoblari ochiq)",
    "6.6": "test o'yini (javoblari ochiq)", "7.2": "test o'yini (javoblari ochiq)", "16.4": "test o'yini (javoblari ochiq)", "26.4": "test o'yini (javoblari ochiq)",
    "100.1": "FastAPI 0.162 da noto'g'ri: standart qiymat sxemani ajratmaydi",
}


class Bloklar(HTMLParser):
    """Dars HTML'ini eng yuqori darajadagi elementlarga bo'ladi (matnning o'zi o'zgartirilmaydi)."""

    def __init__(self, text: str):
        super().__init__(convert_charrefs=False)
        self.text, self.depth, self.out, self.start = text, 0, [], 0
        self.offsets = [0]
        for line in text.split("\n"):
            self.offsets.append(self.offsets[-1] + len(line) + 1)
        self.feed(text)

    def _pos(self) -> int:
        line, col = self.getpos()
        return self.offsets[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        if self.depth == 0:
            self.start = self._pos()
        self.depth += 1

    def handle_endtag(self, tag):
        if tag in VOID or self.depth == 0:
            return
        self.depth -= 1
        if self.depth == 0:
            self.out.append(self.text[self.start: self.text.index(">", self._pos()) + 1])


def main() -> None:
    legacy = (ROOT / "frontend" / "public" / "legacy.js").read_text(encoding="utf8")
    oyin_idlari = set(re.findall(r"\b[jc]init\('(\w+)'", legacy))
    yangi = {l.stem for l in (ROOT / "backend/content/fastapi/lessons").glob("*.json")}
    natija: dict[str, list] = {}
    soni = 0
    with zipfile.ZipFile(ZIP) as z:
        for name in z.namelist():
            m = re.search(r"content[\\/]fastapi[\\/]lessons[\\/]([\d.]+)\.json$", name)
            if not m or not (HERE / f"f{int(m[1].split('.')[0]):03}.py").exists() or m[1] in TASHLANDI:
                continue
            bloklar = []
            for b in Bloklar(json.loads(z.read(name).decode("utf8"))["html"]).out:
                handler = re.search(r"<[a-z][^>]*\son[a-z]+=\"", b)
                ids = re.findall(r"<[a-z][^>]*\bid=\"([^\"]+)\"", b)
                if not b.startswith("<div") or "To'g'ri/Noto'g'ri" in b[:120]:
                    continue
                if not handler and (not ids or set(ids) & oyin_idlari):
                    continue
                if set(ids) & oyin_idlari:
                    print("e'tibor: aralash blok", m[1], set(ids) & oyin_idlari)
                bloklar.append(b)
            if bloklar:
                # onclick="..." ichidagi haqiqiy qator uzilishi JavaScript'ni buzadi — \n ga almashtiriladi
                bloklar = [re.sub(r"(\son[a-z]+=\")([^\"]*)(\")", lambda h: h[1] + h[2].replace("\n", "\\n") + h[3], b) for b in bloklar]
                if m[1] == "4.3":  # legacy.js da fl4 nomi ikki marta ishlatilgan edi
                    bloklar = [b.replace("fl4()", "fl4a()") for b in bloklar]
                joy = MAP.get(m[1], m[1])
                if joy not in yangi:
                    raise SystemExit(f"{m[1]} uchun yangi dars topilmadi: {joy}")
                natija.setdefault(joy, []).append({"eski": m[1], "html": "\n".join(bloklar)})
                soni += len(bloklar)
    def kalit(x):
        return [int(i) for i in x.split(".")]
    natija = {k: sorted(v, key=lambda s: kalit(s["eski"])) for k, v in sorted(natija.items(), key=lambda p: kalit(p[0]))}
    for k, v in natija.items():
        ids = [i for s in v for i in re.findall(r"<[a-z][^>]*\bid=\"([^\"]+)\"", s["html"])]
        if len(ids) != len(set(ids)):
            print("takror id", k, sorted({i for i in ids if ids.count(i) > 1}))
    (HERE / "simulyatorlar.json").write_text(json.dumps(natija, ensure_ascii=False, indent=1), encoding="utf8", newline="\n")
    print(f"{soni} ta blok, {sum(map(len, natija.values()))} ta eski darsdan {len(natija)} ta yangi darsga")


if __name__ == "__main__":
    main()
