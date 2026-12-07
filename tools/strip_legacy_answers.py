"""frontend/public/legacy.js dan test va mashq javoblarini olib tashlaydi.

Saytda legacy.js faqat simulyatorlar uchun yuklanadi (window.RS_LEGACY.init). Undagi quiz `c:` (to'g'ri javob indeksi)
va mashq `a:[...]` (qabul qilinadigan javoblar) maydonlari faqat eski alohida kurs uchun kerak edi va brauzerda
ochiq turib qolgan edi. Javoblar serverdagi answers.json da saqlanadi.

    python tools/strip_legacy_answers.py
"""
import re
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "frontend" / "public" / "legacy.js"
s = p.read_text(encoding="utf8")

QUIZ = re.compile(r",c:\d+\}")
EX = re.compile(r',a:\[(?:"(?:[^"\\]|\\.)*"\s*,?\s*)*\]\}')

n_c = len(QUIZ.findall(s))
s = QUIZ.sub("}", s)
n_a = len(EX.findall(s))
s = EX.sub(",a:[]}", s)

p.write_text(s, encoding="utf8")
print(f"olib tashlandi: {n_c} ta test javobi, {n_a} ta mashq javoblari ro'yxati")
print("qolgan c:<raqam>:", len(re.findall(r"\bc:\d\b", s)), "| qolgan to'liq a:[...]:", len(re.findall(r',a:\["', s)))
