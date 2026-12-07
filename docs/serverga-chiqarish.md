# Saytni tekin serverga chiqarish: Render + Neon

| Qism | Qayerda | Izoh |
|---|---|---|
| Backend (FastAPI) | Render, Free web service (Docker) | 15 daqiqa so'rov bo'lmasa uxlaydi, birinchi so'rovda ~1 daqiqada uyg'onadi |
| Frontend (React) | Render, Static Site | `/api/*` so'rovlarini backendga uzatadi — brauzer uchun bitta sayt |
| Ilova bazasi | Neon, `respect-app` loyihasi | foydalanuvchilar, natijalar, CRM |
| O'quv bazasi «maktab» | Neon, `respect-maktab` loyihasi | PostgreSQL kursidagi so'rovlar; ilova bazasidan **alohida** |

Sozlamalar `render.yaml` da (Render Blueprint). Parol va manzillar faylga yozilmaydi — Render panelida kiritiladi.

## 1. Neon: ikkita loyiha
1. https://neon.com da ro'yxatdan o'ting (GitHub bilan kirish mumkin).
2. **New project** → nomi `respect-app`, Postgres versiyasi 17 yoki 18, region **AWS Europe Central 1 (Frankfurt)**.
3. Loyiha panelida **Connect** → **Connection pooling** ni o'chiring → `postgresql://...` qatorini nusxalang.
   Bu — `DATABASE_URL`. Hech kimga yubormang, chatga ham yozmang.
4. Yana **New project** → `respect-maktab` (xuddi shu region). Uning ham pooler'siz manzilini nusxalang.

## 2. O'quv bazasini yuklash (kompyuterda, o'zingiz)
```powershell
cd D:\respect-school
backend\.venv\Scripts\python.exe -X utf8 tools\postgresql_course\neon_setup.py
```
Skript `respect-maktab` manzilini so'raydi (yozganingiz ko'rinmaydi), bazani yaratadi, `oquvchi` rolini ochadi va
oxirida **PG_SANDBOX_DSN** qatorini chiqaradi — uni 3-qadamda Render'ga qo'yasiz. Neon superuser bermagani uchun
1–2 ta ⚠️ ogohlantirish chiqishi mumkin (masalan `temp_file_limit`) — bu kutilgan.

## 3. Render: Blueprint
1. https://render.com da GitHub bilan ro'yxatdan o'ting va `Zukhritdinov/Respect` repo'siga ruxsat bering.
2. **New → Blueprint** → repo'ni tanlang. Render `render.yaml` ni o'qib, ikkita xizmatni ko'rsatadi:
   `respect-api` va `respect`.
3. So'ralgan qiymatlarni kiriting:
   | Kalit | Qiymat |
   |---|---|
   | `DATABASE_URL` | Neon `respect-app` manzili |
   | `PG_SANDBOX_DSN` | 2-qadam chiqargan qator |
   | `FRONTEND_URL`, `CORS_ORIGINS` | frontend manzili (hozir `https://respect-iy7y.onrender.com`) |
   | `ADMIN_EMAIL`, `ADMIN_USERNAME`, `ADMIN_PASSWORD` | birinchi admin (kuchli parol!) |
   | `RESEND_API_KEY` | hozircha bo'sh qoldirsa bo'ladi |
   `SECRET_KEY` ni Render o'zi yaratadi.
4. **Apply**. Backend birinchi marta 5–10 daqiqa yig'iladi; ishga tushishda jadvallar o'zi yaratiladi (`alembic upgrade head`).

## 4. Tekshirish
- `https://respect-api-yjoi.onrender.com/health` → `{"status":"ok"}`
- `https://respect-iy7y.onrender.com` → sayt ochiladi, kurslar ro'yxati chiqadi, admin bilan kirish ishlaydi.
- PostgreSQL kursida «▶ Ishga tushirish» natija qaytaradi.

**Nom band bo'lsa:** Render manzilga qo'shimcha qo'shadi (masalan `respect-api-x1y2.onrender.com`). Unda `render.yaml` dagi
`destination: https://respect-api.onrender.com/api/*` qatorini haqiqiy manzilga almashtirib, push qiling; `FRONTEND_URL`
va `CORS_ORIGINS` ni ham frontendning haqiqiy manziliga to'g'rilang.

## Keyin
- Har `git push` dan keyin ikkala xizmat o'zi yangilanadi.
- Domen (masalan respectschool.uz): Render → xizmat → **Custom Domains**, DNS'da ko'rsatilgan yozuvni qo'shing;
  keyin `FRONTEND_URL`/`CORS_ORIGINS` ni yangilang.
- Tekin rejaning chegaralari: backend uxlaydi; Neon har loyihada 1 GB joy va oyiga ~100 soat hisoblash beradi
  (bo'sh turganda soat sarflanmaydi). Sayt daromad keltira boshlaganda Render Starter (~$7/oy) — backend uxlamaydi.
