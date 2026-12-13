---
title: Botni serverga joylash (deploy)
module: Yakun
goal: Bot nima uchun serverga joylanishini tushunish va VPS'ga deploy qilishning asosiy qadamlarini bilish.
---
Botingiz kompyuterда ishlаyapti. Lekin kompyuterни o'chirsangiz — bot ham **o'chади**. Haqiqий bot **24/7** (kecha-kunduz) ishlаши kerak. Buning uchun uni **serverга** joylаymiz. Bu darsда **deploy** (joylaш) asosларини ko'ramiz.

## Nega server kerak

Hozир bot sizнинг kompyuteringizда `python bot.py` bilan ishlaydi. Muammо:

- kompyuterni **o'chirsangiz** — bot o'chади;
- internetingiz **uzilса** — bot javob berмайди;
- kompyuterни doim yoqиб qo'yиш — noqulай va qimmат.

**Server** (VPS) — internetда doim yonиб turадиган masofавий kompyuter. Botni unга joylasangiz — u **24/7** ishlaydi, sizнing kompyuteringizга bog'liq emas.

::: info VPS nima?
**VPS** (Virtual Private Server) — ijarага olinadigan masofавий kompyuter. Oyiga bir necha dollarдан boshlanади (DigitalOcean, Hetzner, Aeza va h.k.). Unга internet orqali ulanasiz (SSH) va xuddi o'з kompyuteringizдек ishlатasiz — Linux tizими bilan. Kичik bot uchun eng arzon tarif ham yetarли.
:::

## Deploy'ning asosiy qadamlari

Serverга bot joylaшning umumий yo'li (Linux VPS):

**1. Serverга ulanish** (SSH orqali):
```
ssh root@server_ip
```

**2. Python va kerakли narsаlarни o'rnatish:**
```
apt update && apt install python3 python3-pip python3-venv git -y
```

**3. Kodни serverга oliб kelish** (odatda Git orqали — 2-modulда ko'rган edik):
```
git clone https://github.com/sizning/shopbot.git
cd shopbot
```

**4. Virtual muhit va kutubxonalar** (2-modul):
```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**5. `.env` faylini yaratish** (token, admin id — 3-modul). `.env` ni **Git'ga qo'ymaganmiz** (maxfiy!), shuning uchun serverда qo'лда yaratamiz.

**6. Botni ishga tushirish:**
```
python bot.py
```

## requirements.txt — kutubxonalar ro'yxati

Serverда aynан o'sha kutubxonаlar kerak. Loyihangizdaги kutubxonаlarни faylга yozamiz:

```
pip freeze > requirements.txt
```

Bu `aiogram`, `sqlalchemy` va boshqа o'rnatilган kutubxonаlarни versiyаsи bilan `requirements.txt` ga yozади. Serverда `pip install -r requirements.txt` bilan hammасини bir buyruqда o'rnatasiz.

## Muammo: SSH yopilsa bot o'chadi

Agar oddий `python bot.py` qilсangiz, SSH oynасини yopганда bot **to'xтайди**. Bot **doim** ishlаши uchun uni **fonда** (background) ishlатiш kerak. Eng yaxshи usul — **systemd** xizmати.

## systemd — botni avtomatik boshqarish

**systemd** — Linux'ning xizmат boshqaruvчиsи. Botни unга "xizmат" sifatида ro'yxатдан o'тkazsangiz:

- bot **doim** ishlaydi (SSH yopilса ham);
- server **qayta yuklanса** — bot **avtomatik** qayta ishga tushади;
- bot **yiqilса** — systemd uни **qaйtа** ishga tushiradi.

Xizmат fayli (`/etc/systemd/system/shopbot.service`) taxminан:

```ini
[Unit]
Description=ShopBot
After=network.target

[Service]
WorkingDirectory=/root/shopbot
ExecStart=/root/shopbot/venv/bin/python bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Keyин:
```
systemctl enable shopbot     # avtomatik ishga tushsin
systemctl start shopbot      # hozir ishga tushir
systemctl status shopbot     # holatini ko'r
```

::: info Deploy — alohida katta mavzu
Serverга joylaш, Linux, SSH, systemd — bularнинг har biri alohida o'rganишга arzийди. Bu dars **umumий yo'l**ни ko'rсatди, har qadamни yodlаш shart emas. Keyинchалик aynан kerak bo'lганда, server provayderининг qo'llanmаsи va bu qadamlар bilan deploy qila olasiz. Muhimi — **bot serverда 24/7 ishlаши kerak** degan tushunchани bilиб qo'yиш.
:::

::: warn .env ni hech qachon Git'ga qo'ymang
`.env` da token va parollar bor. Uni GitHub'ga yuklasangiz, **hamма** ko'ради va botingizни o'g'irlаши mumkin! Loyihада `.gitignore` fayliga `.env` ni yozинг — u Git'ga tushмайди. Serverда `.env` ni qo'лда yaratasiz. Bu — xavfsizlikнинг asosий qoidаsи.
:::

## ✍️ Mashq

Loyihангиз kutubxonаlarини `requirements.txt` ga yozib, serverда o'rnatish buyruqlarини yozинг.

:::check Yechim
```bash
# Kompyuterда — ro'yxatni yaratish
pip freeze > requirements.txt

# Serverда — o'rnatish
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
`requirements.txt` barcha kutubxonани versiyaси bilan saqlайди — serverда bir buyruqда o'rnatilади.
:::

@test
? Nega bot serverga joylanadi?
+ 24/7 ishlashi uchun — kompyuter o'chsa ham to'xtamasin
- Tezroq bo'lishi uchun
- Bepul bo'lishi uchun
- Majburiy
> Server internetда doim yonib turadi; bot kompyuterга bog'liq bo'lmaydi.

? VPS nima?
+ Ijaraga olinadigan, doim ishlaydigan masofaviy kompyuter (server)
- Telegram xizmati
- Python kutubxonasi
- Baza
> Virtual Private Server — SSH orqali ulaniladigan Linux server.

? Kod serverга odatda qanday olib kelinadi?
+ Git orqали (`git clone`)
- Nusxa-joylashtirish bilan
- Email bilan
- Telegram orqали
> 2-modulда Git'ni ko'rganmiz; deploy'да ham ishlatiladi.

? `requirements.txt` nima uchun kerak?
+ Loyihaning kutubxonalarini ro'yxatga olib, serverда bir buyruqда o'rnatish uchun
- Token saqlash uchun
- Baza uchun
- Handler uchun
> `pip freeze > requirements.txt`, keyин `pip install -r requirements.txt`.

? Oddiy `python bot.py` da SSH oynasi yopilsa nima bo'ladi?
+ Bot to'xtaydi
- Bot ishlaydi
- Server o'chadi
- Hech narsa
> Shuning uchun bot fonда (systemd bilan) ishga tushiriladi.

? systemd nima qiladi?
+ Botni xizmat sifatida boshqaradi: doim ishlatadi, yiqilsa/qayta yuklansa avtomatik qayta ishga tushiradi
- Baza yaratadi
- Token beradi
- Kodni yozadi
> Linux xizmat boshqaruvchisi; bot 24/7 barqaror ishlaydi.

? `Restart=always` systemd xizmatida nima qiladi?
+ Bot yiqilsa avtomatik qayta ishga tushiradi
- Botni o'chiradi
- Faqat bir marta ishga tushiradi
- Tezlashtiradi
> Barqarorlik uchun — bot to'xtasa systemd uni ko'taradi.

? Nega `.env` hech qachon Git'ga qo'yilmaydi?
+ Ichida token va parollar bor — ochiq bo'lsa botни o'g'irlashadi
- Juda katta
- Kerak emas
- Git uni qo'llamaydi
> `.gitignore` ga `.env` yoziladi; serverда qo'lda yaratiladi.
@end
