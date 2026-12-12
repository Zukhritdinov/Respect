---
title: Fork — boshqa loyihaga hissa qo'shish
module: GitHub va hamkorlik
goal: Fork nima ekanini, fork orqali ish oqimini va ochiq loyihalarga hissa qo'shishni tushunish.
---
Shu paytga qadar o'zimizning (yoki jamoамизнинг) loyihаси bilan ishladik. Lekin ba'zan **boshqа birovнинг** loyihаси — masalan, mashhur ochiq (open-source) dastur — ustида ishlaмоqchi bo'lasiz. Sizда unга to'g'ridan-to'g'ri push qilиш huquqи yo'q. Shu yerда **fork** yordamга keladi.

## Fork nima

**Fork** (ayrиб olиш) — bu boshqа birovнинг GitHub repozitoriyсини **o'zингизнинг GitHub hisobингизга to'liq nusxa qilиб olиш**. Natijaда sizда o'sha loyihаnинг **shaxsiy nusxаси** bo'ladi, unда istаgaнingizca ishlай olasiz.

Fark: `clone` — loyihани **kompyuteringizга** oladi; `fork` — loyihани **GitHub'даги o'z hisobингизга** nusxa qiladi.

::: info Clone va fork — adashtirmang
- **Clone** (`git clone`) — repozitoriyни o'z **kompyuteringizга** yuklайди.
- **Fork** — repozitoriyни GitHub'да **o'z hisobингизга** ko'chiради (tugма bosib, GitHub saytида).

Odatda ikkаласи birga ishlатilади: avval boshqа loyihани **fork** qilasiz (o'z hisobингизга nusxa), keyin o'sha fork'ни **clone** qilasiz (kompyuterга). Shunда o'zгартирish erkinлигингиз bo'ladi.
:::

## Nega fork kerak

Mashhur ochiq loyihага (masalan, GitHub'даги katta kutubxonага) siz begonа odam sifатида to'g'ridan-to'g'ri o'zгартirish kiritа olмaйсиз — bu xavfсиз emas. Lekin:

- loyihани **fork** qilib, o'z nusxаngizда bemalol o'zгартирасиз;
- tuzатган/yaxshilаgaн narsаngizни **Pull Request** orqали asl loyiha egасига **taklif qilasiz**;
- egасi yoqтирса — sizning hissангизни o'z loyihаси ga qo'шади.

Mana shу — butun dunyо dasturchилари ochiq loyihаларга birgаliкда hissa qo'шиш usuli.

## Fork orqали ish oqими

To'liq jarayon (bilгaнларимизни birlaшtiraмiz):

1. GitHub'да asl loyiha sahifасида **Fork** tugмасini bosasiz → loyiha o'z hisobингизга nusxalanади.
2. O'z fork'ингизни kompyuterга olasiz:

```bash
git clone https://github.com/sizning-nomingiz/loyiha.git
```

3. Yangi branch ochиб, o'zгартиришni qilasiz (17-, 14-darslар):

```bash
git switch -c mening-tuzatishim
# ... ishlaймиз, commit qilaмиз ...
git push -u origin mening-tuzatishim
```

4. GitHub'да **asl loyihага** qarаб **Pull Request** ochasiz (24-dars) — "mening fork'imдaги shu o'zгартиришни sizning loyihангизга qo'шинг".
5. Asl loyiha egаси ko'рiб chiqади, muhokama qiladi va yoqтirса — merge qiladi.

## Fork'ни yangilab turish

Asl loyiha vaqt o'tиши bilan o'zгаради (boshqалар hissa qo'шади). Sizning fork'ингиз esa o'sha payтдаги nusxа bo'либ qoladi. Uni yangilab turиш uchun asl loyihаni "upstream" (yuqoridаги manба) sifатида ulaб, undan o'zгаришларни olasiz. Bu biroz murakkаброq mavzу — hozирчa fork'ning asosiy g'oyаsини tushunсангиз yetarли.

::: tip Portfolio uchun ajoyib
Ochiq loyihаларга fork + Pull Request orqали hissa qo'шиш — dasturchи sifатида o'сishning eng yaxши yo'лларidan biri. Sizning qo'шган hissангиз GitHub profilингизда ko'рiнади va ish beruvchилар buні juda qadrlайди. Kичкинагinа tuzатиш (hatто README'даги xato) ham hissa hisoblanади — qo'rqмай boshланг.
:::

@test
? Fork nima?
+ Boshqa birovning repozitoriysini o'z GitHub hisobingizga to'liq nusxa qilib olish
- Repozitoriyni kompyuterga yuklash
- Branchni o'chirish
- Commit turi
> Fork — loyihaning o'z hisobingizdagi shaxsiy nusxasини yaratadi.

? Clone va fork farqi nima?
+ Clone loyihani kompyuterga oladi; fork GitHub'da o'z hisobingizga nusxa qiladi
- Ular bir xil
- Fork kompyuterga, clone GitHub'ga
- Fork faqat o'z loyihang uchun
> Odatda avval fork (hisobga nusxa), keyin clone (kompyuterga).

? Begona mashhur loyihага nega to'g'ridan-to'g'ri o'zгартириш kiritа olмaйсиз?
+ Chunki push huquqingiz yo'q; shuning uchun fork qilib, PR orqali taklif qilasiz
- Chunki internet sekin
- Chunki loyiha pullik
- Chunki Git buni taqiqlaydi
> Fork + PR — begona loyihaga xavfsiz hissa qo'shish usuli.

? Fork orqali ish oqimida clone'дан keyin nima qilasiz?
+ Yangi branch ochib, o'zgartirishni qilasiz va push qilasiz
- Darhol asl loyihага push qilasiz
- Loyihани o'chirasiz
- Hech narsa
> Topic branch'да ishlab, o'z fork'ингизга push qilasiz, keyin PR ochasiz.

? Fork'даги o'zгартиришни asl loyihага qo'шиш uchun nima qilasiz?
+ Asl loyihага qarab Pull Request ochasiz
- Asl loyihani o'chirasiz
- Faqat email yozasiz
- Hech narsa, o'zi qo'shiladi
> PR orqali asl loyiha egасига o'zgarishингизни taklif qilasiz.

? Siz PR ochdингиз. Keyin nima bo'ladi?
+ Asl loyiha egаси ko'рiб chiqади va yoqтирса merge qiladi
- O'zgarishингиз darhol qo'шилади
- Loyiha fork qilinadi
- Hech narsa
> Egаси ko'рiб chiqib, muhokama qilib, tasdiqlаса qo'шади.

? Ochiq loyihага hissa qo'шиш haqида qaysi gap to'g'ri?
+ Kichik tuzatish (hatто README xatosi) ham hissa hisoblanadi va profilingizda ko'rinadi
- Faqat katta o'zgarishlar hissa bo'ladi
- Hissa qo'shish pullik
- Faqat loyiha egаси hissa qo'sha oladi
> Kichik hissalar ham qadrlanadi; dasturchи sifатида o'сishning yaxshи yo'li.
@end
