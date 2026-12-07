# Respect

W3Schools uslubidagi (sariq–yashil) o'zbekcha dasturlash o'quv sayti.
**Backend:** FastAPI + SQLModel + PostgreSQL (dev'da SQLite). **Frontend:** React + TypeScript + Vite + React Router + TanStack Query.

## Nima tayyor
- Ro'yxatdan o'tish, kirish, token yangilash (aylanuvchi refresh), chiqish, **parolni tiklash** (email tasdiqlashsiz)
- Kurs katalogi (11 ta kurs). **FastAPI kursi to'liq ko'chirilgan:** 109 mavzu, 306 dars, 700 mashq, 766 test savoli, jonli simulyatorlar
- **JavaScript: boshlang'ich** (yangi, Abduvahobning DOM darsligidan): 33 mavzu, 506 dars, 511 jonli misol, 720 mashq (yechimi bilan). Har darsda 5 tadan test savoli (2530 ta)
- **CSS** (MDN asosidagi kurs, manba `D:\css-kurs`): 11 mavzu, 34 dars, 113 jonli misol (HTML/CSS muharriri, natija darhol ko'rinadi), 71 mashq va 34 amaliyot — brauzerda avtomatik tekshiriladi, 170 test savoli
- **HTML** (o'zbekcha, MDN asosida o'z so'zimiz bilan yozilgan): 8 mavzu, 21 dars, 46 jonli misol, 42 mashq va 21 amaliyot (HTML tuzilmasi brauzerda tekshiriladi), 105 test savoli
- **JavaScript: chuqur** (eski JavaScript kursi): 145 mavzu. 1–105 (Fundamental, Amaliy, Chuqur, Brauzer): 1028 nazariya bo'limi (jonli kod muharriri), 695 mashq, 3150 test savoli. 106–145 (hodisalar, formalar, tarmoq, saqlash, animatsiya, veb-komponentlar, regex, xavfsizlik, Node.js, 4 loyiha): 49 dars; `tools/js_course/build_js.py` (Node va Edge/Chrome kerak) misollarni bajarib tekshiradi
- **PostgreSQL kursi (boshlandi):** 7 mavzu, 11 dars (psql/pgAdmin, SELECT, numeric, WHERE va date, ORDER BY/LIMIT, LIKE/ILIKE/IN/BETWEEN, NULL va concat, agregatlar va FILTER, GROUP BY/HAVING). O'quv bazasi «maktab» (5 jadval). Har misol ostida «▶ Ishga tushirish»: so'rov **haqiqiy PostgreSQL 18** da, cheklangan `oquvchi` roli bilan bajariladi va oxirida ROLLBACK qilinadi (`backend/app/sqlrun.py`, `/api/sql/run`). Mashqlarda o'quvchi so'rovi natijasi namuna natijasi bilan solishtiriladi
- Test javoblari **serverda tekshiriladi** (to'g'ri javob brauzerga yuborilmaydi; variantlar imzolangan seed bilan aralashtiriladi)
- Shaxsiy kabinet: tugatilgan darslar, mavzu bo'yicha aniqlik, o'zlashtirish holati, takrorlash ro'yxati
- Admin panel: statistika, foydalanuvchilar (qidiruv, bloklash, admin qilish), foydalanuvchi progressi, eng qiyin savollar
- **CRM (0–4-bosqichlar tayyor):** ko'p rolli tizim, huquqlar jadvali (`backend/app/crm/perms.py`), o'zgarishlar jurnali; kurslar, xonalar, guruhlar (jadval to'qnashuvi tekshiriladi), o'quvchilar va guruhga yozish (`backend/app/crm/edu.py`), kabinetda «Mening guruhlarim»; davomat va baholar, oylik jurnal, bugungi darslar, o'quvchilarning onlayn natijasi (`backend/app/crm/attendance.py`); davomatga qarab oylik hisob, to'lovlar, bekor qilish, kassa, qarzdorlar (`backend/app/crm/finance.py`); saytdagi «Ariza qoldirish» formasi va arizalar (holatlar, izohlar, o'quvchiga aylantirish — `backend/app/crm/leads.py`); `/crm` paneli. Reja: `docs/CRM_REJA.md`, xarita: `docs/arxitektura.html` (https://claude.ai/artifact/KTZfy27eyGNi5axRiYKt8d)
- Backend testlari: 30 ta (`pytest`) — hammasi o'tadi; `TEST_DATABASE_URL=postgresql+asyncpg://…` bilan PostgreSQL'da ham

## O'zlashtirish qoidasi (men tanlagan standart — o'zgartirish mumkin)
Har savolning **oxirgi** javobi hisobga olinadi. Kamida 5 ta javob bo'lsa: ≥80% — *o'zlashtirilgan*, 50–79% — *qisman*, <50% — *takrorlash kerak*. Sozlash: `backend/app/mastery.py` (`MASTERED`, `PARTIAL`, `MIN_ANSWERED`).

## Mahalliy ishga tushirish
```bash
# 1) Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ENV=dev ADMIN_EMAIL=admin@example.com ADMIN_PASSWORD=kuchli-parol uvicorn app.main:app --reload   # :8000

# 2) Frontend (boshqa terminalda)
cd frontend
npm install
npm run dev        # :5173, /api avtomatik :8000 ga yo'naltiriladi
```
Testlar: `cd backend && pytest`.  Frontend tekshiruv: `npm run build` (tsc + vite).

## Serverga chiqarish (tavsiya: avval Render/Railway, keyin VPS)
**Tekin variant (tayyor):** Render (backend + statik frontend, `render.yaml`) va Neon (ikki baza) — qadamma-qadam: [docs/serverga-chiqarish.md](docs/serverga-chiqarish.md). `DATABASE_URL` ga Neon/Render bergan `postgresql://...?sslmode=require` manzilini to'g'ridan-to'g'ri qo'yish mumkin (`app/config.py` → `db_url()` drayverga moslaydi). O'quv bazasi: `tools/postgresql_course/neon_setup.py`.

1. `backend/.env.example` ni `backend/.env` qilib nusxalang va to'ldiring (`SECRET_KEY`, `ADMIN_*`, `DATABASE_URL`, `FRONTEND_URL`, `CORS_ORIGINS`).
2. **Backend:** `backend/Dockerfile` (ishga tushishda `alembic upgrade head` o'zi bajariladi). Postgres kerak. `docker-compose.yml` — backend + Postgres.
3. **Frontend:** `npm run build` → `dist/` ni statik hostingga (Render Static / Netlify / Nginx). Barcha yo'llarni `index.html` ga qaytaring (SPA). `/api` so'rovlarini backendga proksi qiling (Nginx `location /api`), yoki frontendni build qilishdan oldin `src/api.ts` dagi `/api` prefiksini to'liq URL qiling.
4. Email (parol tiklash): [Resend](https://resend.com) kaliti va tasdiqlangan domen → `RESEND_API_KEY`, `MAIL_FROM`. Kalit bo'lmasa xat yuborilmaydi, faqat logga yoziladi.
5. Domen kelganda (masalan respectschool.uz): DNS → hosting, `FRONTEND_URL` va `CORS_ORIGINS` ni yangilang. Orqada HTTPS bo'lsa `TRUST_PROXY=true`.

## Logo va uslub
Asl logo: **RESPECT IT EDUCATION · O'quv markazi**; saytdagi nom — **Respect**. Ranglar va shriftlar — https://claude.ai/artifact/4T5EuX7mKPtUezWr3j6k2F
Sarlavhadagi logo HTML/CSS bilan chizilgan (`Logo` — `frontend/src/components/Layout.tsx`, `.logo` — `styles.css`): yashil ustun chapda, marjon uchi va sariq qalam pastda, yozuv burchak ichida. Bosh sahifadagi katta ramka ham shu shaklda (`.hero-frame`). Logoni o'zgartirishdan oldin egasiga ko'rsatib tasdiqlating.
Vektor fayllar `frontend/public/brand/` da (asl rasmdan qayta chizilgan).
Ranglar `frontend/src/styles.css` boshida: eski nomlar (`--green`, `--yellow`) brend ranglariga ishora qiladi, `--coral`, `--display` (Poppins),
`--body` (Inter), `--mono` (Fira Code). Kodda ligaturalar o'chirilgan (`>=` ≥ bo'lib ko'rinmasin).

## Yangi kurs qo'shish
`backend/content/catalog.json` da `status: "ready"` qiling va `backend/content/<slug>/` ichiga `course.json`, `answers.json`, `lessons/<id>.json` joylang (FastAPI kursi namuna).

### Python kursi
Python kursi qo'lda JSON bilan emas, `tools/python_course/` dagi fayllardan yig'iladi (`t01.py` — 1-mavzu va h.k.).
Darsni o'zgartirgach:
```bash
python tools/python_course/build.py
```
Skript har bir kod misolini ishga tushirib, yozilgan natija bilan solishtiradi, "natija nima?" mashqlarining javobini tekshiradi,
test variantlarini aralashtiradi va to'g'ri javoblarni faqat `answers.json` ga yozadi. Xato bo'lsa, hech narsa yozilmaydi.

### JavaScript: boshlang'ich kursi
Manba: `tools/js_beginner/manba/` (darslik `js/*.js` fayllari nusxasi; o'zgartirishni shu yerda qiling). Test savollari `tools/js_beginner/savollar/tNN.py` da (`SAVOLLAR = {darslik dars raqami: [(savol, [to'g'ri, xato, xato, xato], izoh), ...]}`, har darsga 5–10 savol).
```bash
backend/.venv/Scripts/python.exe -X utf8 tools/js_beginner/build_beginner.py
```
Yig'uvchi har JS bo'lagi sintaksisini tekshiradi (ataylab xatoli misollardan tashqari), rasmlarni ishga tushiriladigan nusxaga data: URI qilib joylaydi (sandbox iframe saytdan fayl yuklay olmaydi) va to'g'ri javoblarni faqat `answers.json` ga yozadi. Backend kontentni keshlaydi — yig'gandan keyin qayta ishga tushiring.

### CSS kursi
Manba: `tools/css_course/manba/` (`D:\css-kurs\manba` nusxasi: `darslar/*.md` va ularni o'qiydigan `build.py`). Manba yangilansa, `darslar` ni qayta nusxalang.
```bash
backend/.venv/Scripts/python.exe -X utf8 tools/css_course/build_css.py
```
Darslarni `manba/build.py` ning o'zi o'qiydi (bitta tahlilchi). Misol, mashq va amaliyotlar `.css-live` bloki bo'lib chiqadi (`frontend/src/components/cssLive.ts`): kod sandbox iframe'da chiziladi, tekshiruv ham iframe ichida (`getComputedStyle`) bajariladi. Tekshiruv ekranga bog'liq bo'lmasin deb alohida yashirin 700px kenglikdagi iframe'da bajariladi (telefonda ham natija bir xil). O'quvchi kodi shu brauzerda saqlanadi (`localStorage`, kalit `rs-live:<sahifa>:<tartib>`), «↺ Asl holi» uni o'chiradi. Test javoblari faqat `answers.json` da. Asl kursda `index.html` ni ochib, konsolda `await KURS_TEST()` — har mashq yechimi o'tishini, boshlang'ich kod o'tmasligini tekshiradi.

### HTML kursi
Darslar `tools/html_course/darslar/*.md` da (CSS kursi bilan bir xil format), yig'uvchi `build_css.py` ni qayta ishlatadi:
```bash
backend/.venv/Scripts/python.exe -X utf8 tools/html_course/build_html.py
```
Tekshiruv qatori `selektor | xossa | kutilgan`; HTML uchun maxsus xossalar: `@soni` (elementlar soni, `>=3`), `@matn` (matni), `@attr:nom` (atribut qiymati, yo'q bo'lsa «yo'q»), `@bor` (ha/yo'q). Prefikslar: `=` aynan, `~` ichida bor, `!` emas. Ramkaning `<head>` qismida meta va title allaqachon bor — shuning uchun head darsida selektorlar `body ` bilan boshlanadi.

### PostgreSQL kursi
Darslar `tools/postgresql_course/s01.py`, `s02.py`… da. O'quv bazasi `baza.py` dan yaratiladi (`backend/content/postgresql/maktab.sql`).
Kurs uchun **alohida** PostgreSQL klasteri ishlatiladi (kompyuterdagi asosiy PostgreSQL xizmatiga tegilmaydi): `.pgdata/`, port 5433,
faqat 127.0.0.1, parolsiz — faqat ishlab chiqish uchun. PostgreSQL 18 dasturlari kerak (`PG_BIN` bilan boshqa joyni ko'rsatish mumkin).
```bash
python tools/postgresql_course/pg_local.py init    # bir marta
python tools/postgresql_course/pg_local.py start   # har kompyuter yoqilganda (backend'dan oldin)
python tools/postgresql_course/pg_local.py seed    # baza.py o'zgarganda
backend/.venv/Scripts/python.exe -X utf8 tools/postgresql_course/build_sql.py
```
Har misol haqiqiy PostgreSQL'da bajariladi; natija darsga jadval bo'lib tushadi va `natijalar.json` ga yoziladi.
Yangi natija ekranga chiqadi (ko'rib chiqing), keyin o'zgarsa — xato. Matnda «N ta chiqadi» deyilsa, blokka `"rows": N` yozing.
Serverda: o'quv bazasi uchun **alohida** PostgreSQL (ilova bazasidan ajratilgan), `PG_SANDBOX_DSN` muhit o'zgaruvchisi,
`pg_local.py` dagi `ROLES`/`GRANTS` qismlari (oquvchi roli) bajarilishi kerak.

### Ishlab chiqishda baza
Ilova bazasi dev'da ham **PostgreSQL**: mahalliy klasterdagi `respect_app` bazasi (`backend/.env`, git'ga kirmaydi).
Backend'dan oldin: `python tools/postgresql_course/pg_local.py start`. Yangi kompyuterda: `init`, `start`, keyin
`psql -h 127.0.0.1 -p 5433 -U rs_admin -d postgres -c "CREATE ROLE rs_app LOGIN" -c "CREATE DATABASE respect_app OWNER rs_app"` va
`DATABASE_URL=postgresql+asyncpg://rs_app@127.0.0.1:5433/respect_app alembic upgrade head` (backend papkasida).
SQLite'ga qaytish: `.env` da `DATABASE_URL=sqlite+aiosqlite:///./respect.db`.

## Bilishingiz kerak (halol eslatmalar)
- **FastAPI (109 mavzu), JavaScript (145), Python (39) va PostgreSQL (7, davom etadi) kurslarida dars matni bor.**
- PostgreSQL kursi: o'quvchi so'rovi uchun himoya — superuser bo'lmagan `oquvchi` roli (faqat maktab bazasi, set_config va fayl funksiyalari yopiq), har buyruq 2 s, umumiy 3 s (vaqt o'tsa bekor qilinadi), 200 qator, 4000 belgi, vaqtinchalik fayl 20 MB, COPY taqiq, oxirida doim ROLLBACK. **Ochiq qolgan xavf:** `repeat('x', 100000000)` kabi so'rov qisqa vaqt ichida ko'p xotira olishi mumkin — so'rovlar soni cheklangan (5 daqiqada 120), lekin serverda o'quv bazasini alohida, xotirasi cheklangan konteynerda yuritish tavsiya etiladi. Klaster `C` lokalida: saralash bayt tartibida; boshqa lokalli serverda matn tartibi farq qilishi mumkin.
- JS kursida **mashqlar brauzerda tekshiriladi** (kod brauzerda ishga tushadi), natijasi faqat shu brauzerda saqlanadi, kabinetga tushmaydi. **Testlar serverda** tekshiriladi va o'zlashtirishga qo'shiladi (har mavzuda 30 savoldan 20 tasi tasodifiy).
- JS kursi `public/js-runtime.js` (~3.5 MB, gzip bilan ancha kichik) orqali ishlaydi, faqat JS darsi ochilganda yuklanadi. Asl kurs fayli (`javascript-kursi.html`) dan avtomatik ajratib olingan; kurs matniga o'zgartirish kiritish uchun asl fayldan qayta generatsiya qilish kerak.
- JS kursi shriftlari Google Fonts'dan yuklanadi (internet bo'lmasa tizim shrifti ishlatiladi).
- Dockerfile/compose **sinab ko'rilmagan** (bu muhitda docker yo'q); backend uvicorn bilan SQLite'da, alembic migratsiyalari (0001–0005) SQLite va PostgreSQL 18 da oldinga/orqaga tekshirilgan.
- Refresh token `localStorage`da saqlanadi (oddiy, lekin XSS bo'lsa xavfli). Keyingi qadam — httpOnly cookie.
- Rate limiter bitta jarayon xotirasida ishlaydi (bir nechta server nusxasi bo'lsa Redis kerak).
- FastAPI darslaridagi simulyatorlar `public/legacy.js` (~1.5 MB) orqali ishlaydi, faqat simulyatorli dars ochilganda yuklanadi; vaqt o'tib React komponentlariga o'tkazish mumkin.
- Simulyatordagi xato xabarlari taxminiy (haqiqiy Python/FastAPI xabarlari bilan farq qilishi mumkin).
- Admin birinchi ishga tushishda `ADMIN_EMAIL`/`ADMIN_PASSWORD` dan yaratiladi.
