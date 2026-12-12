---
title: GitHub nima va hisob ochish
module: GitHub va hamkorlik
goal: GitHub nima ekanini, Git'dan farqini tushunish va hisob ochish tartibini bilish.
---
Shu paytgacha Git bilan o'z kompyuterimizда ishladik. Endi Git'ni **butun dunyoга ulaymiz**: kodни bulutда saqlaymiz va boshqalar bilan birga ishlaymiz. Buning eng mashhur joyi — **GitHub**.

## GitHub nima

**GitHub** — bu Git repozitoriylarини internetда saqlaydigan va ular ustида hamkorlikда ishlash imkonини beradigan **vebsayt (xizmat)**. Oddiy qilib aytganda — Git loyihalari uchun "bulutli uy".

GitHub'да siz:

- kodingizни internetда xavfsiz saqlaysiz (kompyuteringiz buzilsa ham, kod yo'qolmaydi);
- boshqalar bilan bitta loyiha ustида birga ishlaysiz;
- o'z loyihalaringizни dunyoга ko'rsatasiz (portfolio);
- boshqalarning ochiq loyihalaridan foydalanasiz va ularга hissa qo'shasiz.

::: info Git ≠ GitHub (yana bir bor)
1-darsда aytgan edik, takrorlaymiz chunki muhim:
- **Git** — kompyuteringizда ishlaydigan **dastur** (versiya nazorati tizimi);
- **GitHub** — Git repozitoriylarини saqlaydigan **vebsayt**.

Git'siz GitHub'ning ma'nosi yo'q. Lekin Git'ни GitHub'siz ham ishlatish mumkin (faqat lokalда). GitHub — Git'ни boshqalar bilan ulashuvчи ko'prik. GitHub'ga o'xshash boshqa xizmatlar ham bor (GitLab, Bitbucket), lekin GitHub eng mashhuri.
:::

## Nega GitHub kerak

Tasavvur qiling, jamoада 3 dasturchi bitta loyiha ustида ishlayapti. Agar har kim faqat o'z kompyuteridagi Git bilan ishlasa, ular bir-birining ishini qanday ko'radi? Qanday birlashtiradi?

GitHub shu muammoni hal qiladi — u **umumiy markaz** bo'lib xizmat qiladi:

- har kim o'z ishini GitHub'ga **yuboradi** (`git push`);
- har kim boshqalarning ishini GitHub'dan **oladi** (`git pull`);
- hamma bir-birining o'zgarishini ko'radi, muhokama qiladi, tasdiqlaydi.

Ya'ni GitHub — jamoaning "uchrashuv joyi".

## Hisob ochish

GitHub'dan foydalanish uchun **hisob** (akkaunt) kerak. Oddiy foydalanish bepul.

1. [github.com](https://github.com) saytiga kiring.
2. **Sign up** (ro'yxatdan o'tish) tugmasini bosing.
3. **Email**, **parol** va **foydalanuvchi nomi** (username) kiriting.
4. Email'ingizга kelган kodni kiritib, hisobni tasdiqlang.

::: tip Foydalanuvchi nomини yaxshi tanlang
Foydalanuvchi nomingiz (username) — bu sizning GitHub'dagi "manzilingiz" (masalan, `github.com/sizning-nomingiz`). U professional ko'rinsin: ism-familiyangizga yaqin bo'lгани yaxshi (`abduvahob-dev` kabi), `xxx_king_2007` kabi emas. Chunki keyinchalik buni ish beruvchilar, hamkasblar ko'radi.
:::

::: info Email — Git sozlamasi bilan bir xil bo'lsin
4-darsда Git'ни `user.email` bilan sozlagan edik. GitHub hisobingizда ham **o'sha email'ни** ishlatsangiz yaxshi — shunда commitlaringiz GitHub'да sizning hisobingizга to'g'ri bog'lanadi va profilingizда ko'rinadi.
:::

## Keyingi qadam

Hisob ochgandan keyin, siz GitHub'да repozitoriy yaratishга va o'z lokal loyihangizни unга ulashга tayyorsiz. Aynan shuни keyingi darsда qilamiz.

@test
? GitHub nima?
+ Git repozitoriylarini internetda saqlaydigan va hamkorlikka imkon beradigan vebsayt
- Kompyuterga o'rnatiladigan versiya nazorati dasturi
- Dasturlash tili
- Matn muharriri
> GitHub — Git loyihalari uchun "bulutli uy" (vebsayt xizmati).

? Git va GitHub farqi nima?
+ Git — kompyuterdagi dastur; GitHub — Git repozitoriylarini saqlaydigan vebsayt
- Ular bir xil narsa
- Git — vebsayt, GitHub — dastur
- GitHub Git'ning eski nomi
> Git lokal dastur; GitHub uni boshqalar bilan ulashadigan onlayn xizmat.

? GitHub'siz Git ishlaydi mi?
+ Ha — Git'ni faqat lokal (kompyuterда) ham ishlatish mumkin
- Yo'q, Git GitHub'siz umuman ishlamaydi
- Faqat internet bo'lsa ishlaydi
- Faqat GitHub hisobi bilan ishlaydi
> Git mustaqil dastur; GitHub esa uni boshqalar bilan ulashuvchi qo'shimcha xizmat.

? Jamoa ishida GitHub qanday vazifani bajaradi?
+ Umumiy markaz — hamma ishini yuboradigan va boshqalarnikini oladigan "uchrashuv joyi"
- Kodни avtomatik yozadi
- Internetни tezlashtiradi
- Dasturchilarni ishga oladi
> GitHub orqali har kim ishini push qiladi va boshqalarnikini pull qiladi.

? GitHub hisobini ochish uchun nima qilinadi?
+ github.com saytida Sign up orqali email, parol va username bilan ro'yxatdan o'tish
- Git'ni qayta o'rnatish
- Faqat parol o'ylab topish
- Hech narsa — hisob o'zi yaratiladi
> Oddiy foydalanish bepul; github.com da Sign up qilasiz.

? GitHub hisobida qaysi email'ni ishlatgan ma'qul?
+ Git'da `user.email` bilan sozlangan email'ni (commitlar hisobga to'g'ri bog'lanishi uchun)
- Butunlay boshqa, hech qayerda ishlatilmagan email
- Email umuman kerak emas
- Faqat ish email'i majburiy
> Bir xil email bo'lsa, commitlaringiz GitHub profilingizda ko'rinadi.

? Foydalanuvchi nomi (username) qanday bo'lgani yaxshi?
+ Professional, ism-familiyaga yaqin (keyinchalik ish beruvchilar ko'radi)
- Iloji boricha g'alati va esda qolarli
- Raqamlardan iborat
- Ahamiyatsiz, istalgancha
> Username sizning GitHub manzilingiz; professional ko'rinishi muhim.
@end
