---
title: Telegram botlar va aiogram nima
module: Kirish va tayyorgarlik
goal: Telegram bot nima ekanini, u qanday ishlashini va nega aiogram tanlashini tushunish.
---
Bu kursда siz **Telegram bot** yozishni noldan o'rganasiz — oddiy "salom" degan botdan to to'liq onlayn do'kon botigacha. Boshlashdan oldin, bot nima ekani va u qanday ishlashini tushunib olaylik.

## Telegram bot nima

**Telegram bot** — bu Telegram ichidа ishlaydigan **dastur**. U odam kabi Telegram akkaunti bilan ko'rinadi, lekin javoblarни odam emas, siz yozgan **kod** beradi. Bot foydalanuvchi yuborган xabarlarга javob qaytaradi, tugmalar ko'rsatadi, rasm yuboradi, ma'lumotni saqlaydi va hokazo.

Botlar juda ko'p narsага ishlatiladi:

- onlayn do'kon (mahsulot ko'rsatish, buyurtma qabul qilish);
- xizmat ko'rsatish (navbat, ro'yxatga olish);
- o'yin va test;
- xabar yuborish (yangiliklar, eslatmalar);
- guruhlarни boshqarish (admin botlar).

## Bot qanday ishlaydi

Bot bilan Telegram serveri o'rtasidagi aloqa oddiy:

1. Foydalanuvchi botга xabar yozadi (masalan, `/start`);
2. Telegram serveri bu xabarни **sizning dasturingizga** uzatadi;
3. Sizning dasturingiz (kod) xabarни ko'rib, javob tayyorlaydi;
4. Javob Telegram serveriga, undan foydalanuvchiga yetib boradi.

::: info Bot — odam emas, dastur
Botning "aqli" — bu siz yozган kod. Bot o'zidan o'zi hech narsa qilmaydi: siz unга "agar foydalanuvchi `/start` yozsa, shunday javob ber" deб o'rgatasiz. Shuning uchun bot yozish — bu aslida odatiy dasturlash: shartlar, funksiyalar, ma'lumotlar bilan ishlash.
:::

## Bot bilan gaplashishning ikki usuli

Telegram botга ulanishning ikki yo'li bor — ularни hozircha faqat nomini bilиб qo'ying:

- **Polling** (so'rab turish) — sizning dasturingiz Telegram serveridan "menga yangi xabar bormi?" deб doim so'rab turadi. Oddiy va boshlash uchun qulay. **Biz shuni ishlatamiz.**
- **Webhook** — aksincha, Telegram yangi xabar kelganда sizning serveringizga o'zи xabar beradi. Bu kattaroq, doim ishlab turadigan loyihalar uchun. Keyinroq (deploy bobida) eslaб o'tamiz.

## Aiogram nima va nega u

Bot yozish uchun Telegram API bilan to'g'ridan-to'g'ri ishlash murakkab. Shuning uchun **kutubxona** (tayyor vosita) ishlatamiz. Python'da eng mashhur va zamonaviy kutubxona — **aiogram**.

**aiogram** — Python'да Telegram bot yozish uchun mo'ljallangan kutubxona. U:

- **async** (asinxron) ishlaydi — ya'ni ko'p foydalanuvchiга bir vaqtда tez javob bera oladi;
- zamonaviy va kuchli — filtrlar, klaviaturalar, holatlar (FSM), middleware kabi hamma narsага ega;
- yaxshi hujjatlangan va katta hamjamiyatга ega.

Biz kursда aiogram'ning **3-versiyasini** (aiogram 3.x) ishlatamiz — bu eng yangi va hozirда standart hisoblanadi.

::: warn aiogram 2 va 3 farq qiladi
Internetда aiogram'ning eski (2.x) versiyasiga oid ko'p misollar bor. Ular 3.x da ishlamaydi — sintaksis o'zгарган. Shuning uchun misol qidirganда "aiogram 3" ekaniga e'tibor bering. Bu kurs butunlай 3.x ga asoslangan.
:::

## Nima kerak bo'ladi

Kursni o'tish uchun sizga kerak:

- **kompyuter** (Windows, Mac yoki Linux);
- **Python** (keyingi darsда o'rnatamiz);
- **Telegram akkaunt** (bot yaratish uchun);
- oddiy **Python bilimи** — o'zgaruvchilar, funksiyalar, shartlar, `async`/`await` haqida tushuncha. (Agar `async` hali notanish bo'lsa, xavotir olmang — yo'l-yo'lakay tushuntiramiz.)

Keyingi darsда ishchi muhitни tayyorlaymiz — Python, virtual muhit va loyiha papkasi.

@test
? Telegram bot nima?
+ Telegram ichida ishlaydigan, javoblarni siz yozgan kod beradigan dastur
- Telegramning yangi versiyasi
- Faqat admin ishlatadigan tugma
- Odam boshqaradigan akkaunt
> Botning "aqli" — kod; u o'zidan o'zi emas, siz o'rgatganingizcha javob beradi.

? Botning "aqli" (qanday javob berishi) nima bilan belgilanadi?
+ Siz yozgan kod bilan
- Telegram serveri bilan
- Foydalanuvchi bilan
- Internet tezligi bilan
> Siz botga "agar shunday xabar kelsa, shunday javob ber" deb kod yozasiz.

? Foydalanuvchi botga xabar yozganda nima bo'ladi?
+ Telegram serveri xabarni sizning dasturingizga uzatadi, dastur javob tayyorlaydi
- Bot o'zi o'ylab javob topadi
- Hech narsa, bot faqat ko'radi
- Xabar o'chib ketadi
> Server xabarni kodingizga uzatadi; kod javobni serverga, u foydalanuvchiga qaytaradi.

? Bu kursda botga ulanishning qaysi usulini ishlatamiz?
+ Polling — dastur serverdan "yangi xabar bormi?" deb so'rab turadi
- Webhook
- Email
- SMS
> Polling oddiy va boshlash uchun qulay; webhook'ni keyinroq eslatamiz.

? Aiogram nima?
+ Python'da Telegram bot yozish uchun zamonaviy kutubxona
- Dasturlash tili
- Telegramning admin paneli
- Ma'lumotlar bazasi
> aiogram Telegram API bilan ishlashni osonlashtiradigan Python kutubxonasi.

? Aiogram nega async (asinxron) ishlashi muhim?
+ Ko'p foydalanuvchiga bir vaqtda tez javob bera olishi uchun
- Internetni o'chirishi uchun
- Kodni qisqartirishi uchun
- Rasm chizishi uchun
> Async bot ko'p so'rovni bir vaqtda samarali qayta ishlaydi.

? Bu kurs aiogram'ning qaysi versiyasiga asoslangan?
+ 3.x (eng yangi, standart)
- 1.x
- 2.x
- Versiya ahamiyatsiz
> aiogram 2.x sintaksisi 3.x da ishlamaydi; misol qidirganda "aiogram 3" ekaniga e'tibor bering.
@end
