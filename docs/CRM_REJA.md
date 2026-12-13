# Respect School CRM — reja

> Holat: **0–5, 6A va 7 (hisobotlar) tayyor** (2026-12-09). Qoldi: 6B (Telegram bot — keyinga qoldirildi) va 7-ning qolgani (zaxira nusxa, ma'lumot importi). Jarayon xaritasi: `docs/arxitektura.html` → https://claude.ai/artifact/KTZfy27eyGNi5axRiYKt8d
> Belgilar: ✅ qaror qabul qilingan · ❓ ochiq savol · ⚠️ xavf yoki taxmin.

## 1. Maqsad

Respect School'ni bitta tizimda boshqarish: ariza qoldirgan odamdan to'lov qilib o'qiyotgan o'quvchigacha,
o'qituvchi maoshidan ota-onaga yuboriladigan eslatmagacha. O'quvchi esa xuddi shu tizimga kirib,
mavjud onlayn kurslardan (Python, JavaScript, FastAPI, PostgreSQL) o'qiydi.

## 2. Qabul qilingan qarorlar

| # | Qaror | Holat |
|---|---|---|
| 1 | Bo'limlar: arizalar (lidlar), guruhlar va davomat, to'lovlar va qarzdorlik, o'qituvchilar va maosh | ✅ |
| 2 | Rollar: direktor/admin, menejer, o'qituvchi, ota-ona, o'quvchi | ✅ |
| 3 | O'quvchi tizimga kiradi va onlayn kurslardan o'qiydi (mavjud sayt) | ✅ |
| 4 | To'lov **qo'lda qayd etiladi** (naqd, karta, o'tkazma); Click/Payme keyinroq | ✅ |
| 5 | Eslatmalar **Telegram bot** orqali | ✅ |
| 6 | Bu — uzoq muddatli, boshqariladigan loyiha: bosqichlar, testlar, migratsiyalar, audit | ✅ |

## 3. Arxitektura (taklif)

- **Bitta backend** (FastAPI) — mavjud loyihaga `app/crm/` moduli qo'shiladi. Alohida servis qilmaymiz:
  foydalanuvchi, kirish va kurslar bir joyda, o'quvchi ikki marta ro'yxatdan o'tmaydi.
- **Bitta frontend** (React) — `/crm/...` bo'limi, faqat kerak bo'lganda yuklanadi; menyu rolga qarab o'zgaradi.
- **Baza — PostgreSQL** (ishlab chiqishda ham). Hozirgi SQLite pul va ko'p foydalanuvchili ish uchun yetarli emas.
  Har o'zgarish **alembic migratsiyasi** bilan.
- **Telegram bot** — aiogram, alohida jarayon; backend bilan bitta bazani ishlatadi, xabarlar navbat jadvali orqali yuboriladi.
- **Fon vazifalari** (oylik hisoblash, eslatmalar): avval oddiy rejalashtiruvchi (APScheduler yoki cron), kerak bo'lsa keyin navbat.

## 4. Rollar va huquqlar

Bir odamda bir nechta rol bo'lishi mumkin (masalan, direktor ham dars beradi) → `user_role` jadvali.

| Imkoniyat | Direktor | Menejer | O'qituvchi | Ota-ona | O'quvchi |
|---|---|---|---|---|---|
| Arizalar | ✔ | ✔ | — | — | — |
| O'quvchi qo'shish, guruhga yozish, arxivlash | ✔ | ✔ | — | — | — |
| O'qituvchi qo'shish (teacher roli berish/olish) | ✔ | ✔ | — | — | — |
| Guruhlar, jadval | ✔ | ✔ | o'z guruhlari (ko'rish) | — | o'z guruhi |
| Davomat, baho | ✔ | ko'rish | o'z guruhlari | farzandiniki | o'ziniki |
| To'lov qabul qilish | ✔ | ✔ | — | — | — |
| To'lovni bekor qilish (storno) | ✔ | — | — | — | — |
| Qarzdorlik | ✔ | ✔ | — | farzandiniki | o'ziniki |
| Maosh | ✔ (hammaniki) | — | o'ziniki | — | — |
| Hisobotlar, sozlamalar | ✔ | qisman | — | — | — |
| Onlayn kurslar | ✔ | ✔ | ✔ | farzandining natijasi | ✔ |

Qoida: huquq **serverda**, har so'rovda tekshiriladi (faqat menyuni yashirish yetarli emas).
O'qituvchi faqat o'z guruhini, ota-ona faqat o'z farzandini ko'radi.

## 5. Ma'lumotlar modeli (birinchi taxmin)

```
User ─┬─ UserRole (admin | manager | teacher | parent | student)
      ├─ StudentProfile (telefon, tug'ilgan sana, maktab/ish, izoh)
      ├─ TeacherProfile (fanlar, maosh qoidasi)
      └─ ParentLink (ota-ona ↔ o'quvchi)

Lead (ism, telefon, manba, qiziqqan kurs, holat, mas'ul menejer)
  └─ LeadActivity (qo'ng'iroq, izoh, sinov darsi, keyingi aloqa sanasi)

Course (nomi, oylik narx, davomiyligi, bog'liq onlayn kurslar: python, sql…)
Room (xona, sig'imi)
Group (kurs, o'qituvchi, xona, hafta kunlari va vaqt, boshlanish/tugash, holat)
  ├─ Enrollment (o'quvchi, boshlagan/to'xtatgan sana, chegirma, holat)
  └─ Session (dars sanasi, mavzu, o'tildi/bekor)  ← jadvaldan avtomatik
       └─ Attendance (keldi | kelmadi | sababli, baho, izoh)

Charge (hisoblangan to'lov: o'quvchi, guruh, oy, summa, chegirma)
Payment (summa, usul, sana, qabul qilgan xodim, chek raqami, storno belgisi)
   qarz = Σ Charge − Σ Payment  (har doim hisoblanadi, alohida saqlanmaydi)

SalaryRule (belgilangan | o'quvchi boshiga % | dars boshiga)
Payroll (o'qituvchi, oy, hisoblangan, to'langan)

TelegramLink (user ↔ chat_id), Notification (navbat: kimga, matn, holat)
AuditLog (kim, qachon, qaysi yozuv, nima o'zgardi)  ← pul va shaxsiy ma'lumot uchun majburiy
```

Pul **butun so'mda** (`bigint`) yoki `numeric` saqlanadi, hech qachon `float` emas.
Pul yozuvlari o'chirilmaydi — faqat storno (teskari yozuv), sababi bilan.

## 6. Bosqichlar

Har bosqich oxirida: testlar o'tadi, saytda tekshiriladi, shu reja yangilanadi. Muddatlar — **taxmin** ⚠️.

| # | Bosqich | Nima tayyor bo'ladi | Taxmin |
|---|---|---|---|
| 0 ✅ | **Poydevor** | PostgreSQL (dev ham), alembic, ko'p rolli tizim, huquq tekshiruvi, audit log, CRM sahifa karkasi; mavjud xavfsizlik qarzlarini yopish (refresh rotatsiyasi, IP soxtalashtirish, maxfiy kalitlar, requirements) | 1–2 hafta |
| 1 ✅ | **Kurslar, guruhlar, o'quvchilar** | Kurs, xona, guruh, jadval; o'quvchi qo'shish va guruhga yozish; o'quvchi akkaunti (kirish ma'lumoti); yozilgan kursiga qarab onlayn darslarga kirish | 2–3 hafta |
| 2 ✅ | **Davomat va o'qituvchi kabineti** | Jadvaldan darslar avtomatik; davomat va baho; o'qituvchi o'z guruhi o'quvchilarining onlayn o'zlashtirishini ko'radi | 2 hafta |
| 3 ✅ | **To'lovlar va qarzdorlik** | Oylik hisoblash, chegirma, to'lov qabul qilish, chek (PDF), storno, qarzdorlar ro'yxati, kassa hisoboti | 2–3 hafta |
| 4 ✅ | **Arizalar** | Saytda «Ariza qoldirish» formasi (ism, telefon, kurs), arizalar ro'yxati (4 holat: yangi → bog'lanildi → o'quvchi bo'ldi / rad etdi), izohlar tarixi, arizani o'quvchiga aylantirish; bildirishnoma faqat CRM panelida. Sinov darsi alohida qilinmadi (qaror: qisqa holatlar) | 1–2 hafta |
| 5 ✅ | **O'qituvchi maoshi** | Tushumdan foiz (FIFO taqsim: har o'quvchining to'lovi eng eski qarzdan boshlab oylarga bo'linadi), foiz tarixi, oylik hisob, to'lov belgisi (bir oyga bir marta), o'qituvchiga o'z maoshi guruhlar kesimida ko'rinadi | 1–2 hafta |
| 6 | **Ota-ona kabineti va Telegram bot** | **6A ✅** Ota-ona kabineti (veb): menejer ota-ona akkauntini farzandga biriktiradi (`ParentLink`), ota-ona kabinetida faqat o'z farzandining davomati, bahosi, to'lovi va qarzini ko'radi. **6B** Telegram bot: botga ulanish, eslatmalar (to'lov kuni, qarz, darsga kelmadi, yangi baho) — navbatda | 2–3 hafta |
| 7 | **Hisobotlar va ishga tushirish** | **✅** Direktor hisobotlari (`/crm/hisobotlar`): so'nggi 6 oy tushumi, qarz, shu oy davomati, arizalar konversiyasi. **✅** Serverga chiqarish (Render + Neon). Qoldi: zaxira nusxa, ma'lumot importi | 1–2 hafta |

Tartib sababi: to'lov va davomat guruh va o'quvchisiz ishlamaydi; arizalarni keyinroq qo'shish oson;
bot hamma ma'lumot tayyor bo'lgandagina foydali.

## 7. Sifat va xavfsizlik

- Har modul uchun pytest: **huquqlar matritsasi** (kim nimani ko'ra/o'zgartira oladi) va **pul hisoblari** alohida testlanadi.
- Shaxsiy ma'lumot (telefon, tug'ilgan sana): faqat kerakli rolga; ro'yxatlarda qisqartirib ko'rsatish; eksportda audit.
- Kunlik zaxira nusxa va uni tiklashni sinash.
- ⚠️ O'zbekiston qonunchiligi bo'yicha fuqarolarning shaxsiy ma'lumotlari O'zbekiston hududidagi serverda saqlanishi talab qilinadi
  («Shaxsga doir ma'lumotlar to'g'risida»gi qonun, 27¹-modda) — hosting tanlashdan oldin yurist bilan aniqlashtiring.

## 8. Ochiq savollar ❓

1. ✅ Filial: hozir bitta, keyin bo'lishi mumkin — `branch` jadvali qo'shildi.
2. ✅ Oylik to'lov davomatga qarab: (narx − chegirma) × qatnashgan darslar ÷ oyning darslari. «Sababli» uchun ham to'lanmaydi; bekor qilingan darslar maxrajga kirmaydi (2026-11-28 tasdiqlangan).
3. ✅ Chegirma — belgilangan summa (so'm/oy).
4. ✅ O'qituvchi maoshi — tushumdan foiz: guruhiga haqiqatan to'langan puldan foiz (hisoblangan qarzdan emas). To'lov o'quvchiga bog'langani uchun FIFO bilan oylarga taqsimlanadi; foiz tarix bilan saqlanadi, eski oylar o'zgarmaydi (2026-12-08 tasdiqlangan).
5. ✅ O'quvchi saytda o'zi ro'yxatdan o'tadi, menejer CRM'da akkauntini bog'laydi. Ota-ona — 6-bosqichda.
6. ✅ Onlayn kurslar hammaga ochiq qoladi.
7. Hozir ma'lumotlar qayerda (Excel, daftar, boshqa CRM)? Import kerakmi?
8. Hosting: qaysi server (O'zbekistonda)? Domen bormi?
9. ✅ Chek hozircha kerak emas. To'lov usullari: naqd, karta, Click/Payme (qo'lda).

## 9. Keyinroq (hozir rejada emas)

Click/Payme, SMS, mobil ilova, onlayn video darslar, sertifikat chiqarish, bir nechta filial hisobotlari.
