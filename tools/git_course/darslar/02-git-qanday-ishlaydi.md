---
title: Git qanday ishlaydi: suratlar va uch holat
module: Boshlash
goal: Git fayllarni surat (snapshot) sifatida saqlashini, hamma narsa lokal ekanini va faylning uch holatini tushunish.
---
Git boshqa versiya nazorati tizimlaridan ichki ishlashi bilan jiddiy farq qiladi. Bu farqlarni tushunsangiz, keyingi hamma narsa oson bo'ladi. Shuning uchun bu darsni diqqat bilan o'qing — bu kursning eng muhim darslaridan biri.

## Farqlar emas, suratlar

Ko'pchilik versiya nazorati tizimlari ma'lumotni **o'zgarishlar (farqlar)** ro'yxati sifatida saqlaydi. Ya'ni ular "1-fayl 3-qatorida shu so'z o'zgardi, 2-fayl oxiriga shu qator qo'shildi" deb yozib boradi. Bunday yondashuvni **delta** (farq) asosida saqlash deyiladi.

Git boshqacha ishlaydi. Har safar o'zgarishni saqlaganingizda (buni **commit** deyiladi), Git o'sha paytdagi **barcha fayllaringizning holatini** bir butun **surat (snapshot)** qilib oladi. Go'yoki butun loyihangizni suratga olgandek.

::: info Agar fayl o'zgarmagan bo'lsa
Git har bir surat uchun hamma faylni qaytadan saqlab, joyni behuda sarflamaydi. Agar fayl o'zgarmagan bo'lsa, Git uni qaytadan saqlamaydi — shunchaki oldingi, bir xil faylga **ishora** (havola) qo'yadi. Shuning uchun suratlar usuli tez va tejamli.
:::

Bu "suratlar" g'oyasi Git'ni boshqa tizimlardan ajratib turadigan eng asosiy tushuncha. Git loyihangizni fayllarning o'zgarishlar oqimi sifatida emas, **vaqt bo'yicha olingan suratlar ketma-ketligi** sifatida ko'radi.

## Deyarli hamma amal lokal

Git'da deyarli har bir amal faqat sizning kompyuteringizdagi fayllar va ma'lumotlar bilan bajariladi — internet yoki boshqa server kerak emas. Loyiha tarixi butunlay kompyuteringizda bo'lgani uchun:

- amallar deyarli **bir zumda** bajariladi (tarmoqni kutish shart emas);
- **internetsiz** ham ishlayverasiz — masalan, samolyotda yoki internet yo'q joyda. Keyin internet paydo bo'lganda o'zgarishlaringizni serverga yuborasiz.

Boshqa ko'p tizimlarda tarixni ko'rish yoki ikki versiyani taqqoslash uchun serverga murojaat qilish kerak. Git'da bularning hammasi lokalda — shuning uchun juda tez.

## Git ma'lumotning yaxlitligini tekshiradi

Git'da saqlanadigan har bir narsa (fayl, surat va hokazo) maxsus **xesh** degan belgi (summa) bilan belgilanadi. Bu belgi faylning mazmunidan hisoblanadi va 40 ta belgidan iborat uzun qatorga o'xshaydi:

```text
24b9da6552252987aa493b52f8696cd6d3b00373
```

Agar faylning birorta belgisi ham o'zgarsa, bu xesh ham o'zgaradi. Shuning uchun Git'dan sizdan yashirincha birorta ma'lumotni buzib bo'lmaydi — Git buni darhol sezadi. Bu Git'ni juda ishonchli qiladi.

::: tip Git asosan qo'shadi
Git'da qilgan ishlaringiz deyarli doim ma'lumotni **qo'shadi**, o'chirmaydi. Bir marta commit qilib saqlasangiz (ayniqsa serverga yuborgan bo'lsangiz), uni yo'qotish qiyin. Shuning uchun Git bilan ishlash xavfsiz — tajriba qilishdan qo'rqmang.
:::

## Faylning uch holati — eng muhim tushuncha

Git'da fayl **uch holatda** bo'lishi mumkin. Buni tushunish Git bilan ishlashning kalitidir.

| Holat | Inglizcha | Ma'nosi |
|---|---|---|
| O'zgartirilgan | **modified** | Faylni o'zgartirdingiz, lekin hali saqlashga belgilamadingiz |
| Indekslangan | **staged** | O'zgargan faylni keyingi suratga kirishi uchun **belgiladingiz** |
| Saqlangan | **committed** | O'zgarish Git bazasiga xavfsiz saqlandi |

Shu uch holatga mos ravishda loyihangizda **uch qism** bor:

1. **Ishchi papka** (*working directory*) — siz ko'rib, tahrirlaydigan oddiy fayllar. Hozir ustida ishlayotgan nusxangiz.
2. **Indeks** yoki **staging area** (sahna) — keyingi suratga aynan qaysi o'zgarishlar kirishini yig'ib turadigan oraliq joy.
3. **Git papkasi** (`.git`) — Git loyihangizning butun tarixini va ma'lumotlarini saqlaydigan maxfiy papka. Asl "baza" shu.

## Oddiy ish oqimi

Git bilan kundalik ishingiz odatda shunday ketadi:

1. Ishchi papkada fayllarni **o'zgartirasiz** (fayl `modified` holatiga o'tadi).
2. Saqlamoqchi bo'lgan o'zgarishlarni indeksga **qo'shasiz** / belgilaysiz (fayl `staged` holatiga o'tadi). Buni `git add` buyrug'i bilan qilasiz.
3. Indeksdagi narsalarni bitta surat qilib **saqlaysiz** (fayl `committed` holatiga o'tadi). Buni `git commit` buyrug'i bilan qilasiz.

```bash
# 1. faylni o'zgartirdingiz (matn muharririda)
# 2. saqlashga belgilaysiz:
git add fayl.txt
# 3. suratga olasiz (saqlaysiz):
git commit -m "fayl.txt ga izoh qo'shildi"
```

::: info Nega oraliq "indeks" bor?
Indeks (staging) sizga **nimani saqlashni tanlash** imkonini beradi. Masalan, uchta faylni o'zgartirgan bo'lsangiz, lekin faqat ikkitasini saqlamoqchi bo'lsangiz — faqat o'shalarni `git add` qilasiz. Shunda commit faqat siz tanlagan o'zgarishlardan iborat bo'ladi. Bu commitlarni toza va mantiqiy saqlashga yordam beradi.
:::

Bu uch holat va uch qismni hozir to'liq tushunmasangiz ham xavotir olmang — keyingi boblarda `git add` va `git commit` bilan amalda ishlaganingizda hammasi joyiga tushadi. Hozircha asosiy g'oyani eslab qoling: **o'zgartirdim → belgiladim → saqladim**.

@test
? Git ma'lumotni qanday saqlaydi?
+ Har commitda butun loyihaning suratini (snapshot) oladi
- Faqat fayllardagi farqlar (delta) ro'yxatini saqlaydi
- Faqat oxirgi faylni saqlaydi, eskisini o'chiradi
- Fayllarni umuman saqlamaydi, faqat nomlarini yozadi
> Git o'zgarishlarni farqlar emas, vaqt bo'yicha olingan suratlar ketma-ketligi sifatida ko'radi.

? Fayl o'zgarmagan bo'lsa, Git uni keyingi suratda nima qiladi?
+ Qaytadan saqlamaydi, oldingi bir xil faylga ishora qo'yadi
- Har safar to'liq nusxasini qaytadan saqlaydi
- Faylni o'chirib tashlaydi
- Faylni ikki marta saqlaydi
> Shuning uchun suratlar usuli joyni tejaydi va tez ishlaydi.

? Nega Git'da ko'p amallar juda tez va internetsiz bajariladi?
+ Chunki butun loyiha tarixi lokal — sizning kompyuteringizda turadi
- Chunki Git har doim internetga ulangan bo'ladi
- Chunki Git fayllarni o'chirib, kamaytiradi
- Chunki amallar aslida bajarilmaydi
> Hamma ma'lumot lokal bo'lgani uchun serverni kutish shart emas.

? Git'da har bir ma'lumotga beriladigan 40 belgili xesh nima uchun kerak?
+ Ma'lumot yaxlitligini tekshirish uchun: mazmun o'zgarsa, xesh ham o'zgaradi
- Faylni shifrlab, parol bilan yopish uchun
- Faylni kichraytirish uchun
- Fayl rangini belgilash uchun
> Xesh mazmundan hisoblanadi; sezdirmay o'zgartirishni Git darhol aniqlaydi.

? Faylning uch holati qaysi?
+ O'zgartirilgan (modified), indekslangan (staged), saqlangan (committed)
- Ochiq, yopiq, yashirin
- Yangi, eski, o'chirilgan
- Kichik, o'rta, katta
> Bu uch holat Git bilan ishlashning asosini tashkil qiladi.

? `git add` buyrug'i faylni qaysi holatga o'tkazadi?
+ Indekslangan (staged) — keyingi suratga kirishga belgilanadi
- Saqlangan (committed)
- O'chirilgan
- O'zgartirilgan (modified)
> `git add` o'zgarishni staging area'ga qo'yadi; keyin `git commit` uni saqlaydi.

? Loyihaning butun tarixi va Git ma'lumotlari qayerda saqlanadi?
+ `.git` degan maxsus papkada
- Ishchi papkadagi oddiy fayllarda
- Faqat GitHub serverida
- Matn muharririning sozlamalarida
> `.git` papkasi — Git loyihasining asl bazasi; uni o'chirsangiz, tarix yo'qoladi.

? Nega Git'da oraliq "indeks" (staging) bosqichi foydali?
+ Chunki saqlashga aynan qaysi o'zgarishlarni kiritishni tanlash imkonini beradi
- Chunki fayllarni avtomatik o'chiradi
- Chunki internetni tezlashtiradi
- Chunki Git'ni sekinlashtiradi
> Staging bilan commitlarni toza va mantiqiy — faqat kerakli o'zgarishlardan iborat qilasiz.
@end
