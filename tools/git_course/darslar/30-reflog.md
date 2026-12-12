---
title: Reflog — yo'qolgan ishni qaytarish
module: Foydali vositalar
goal: git reflog bilan "yo'qolgan" commitlarni topib qaytarishni va Git'da deyarli hech narsa yo'qolmasligini tushunish.
---
Bu dars sizга tinchlik beradi. Git bilan ishlaganда ba'zan "voy, commitni yo'qotдим!" degan vahima bo'ladi — masalan, `reset --hard` qilиб yubordingiz yoki branch adashиб o'chdi. Yaxши xabar: Git'да deyarли **hech narsa butunlай yo'qolмайди**, va buning kalitи — **`git reflog`**.

## Git deyarли hech narsani unutмайди

2-дарсни eslang: Git asosan ma'lumotни **qo'шади**, o'chирмайди. Siz `reset` qilган yoki "yo'qотган" commitlar aslида Git ichiда hali ham turади — faqat ularга ko'рsatkich (branch yoki HEAD) qolмагани uchun ko'рiнмайди. Ular bir muddat (odatda bir necha hafta) saqlanadi.

`git reflog` — aynan shu "ko'рiнмай qolган" tarixни ko'рсатадi.

## git reflog

`git reflog` HEAD'ning **harакат tarixини** ko'рсатadi — ya'ni siz qaysi commitlarга, qaчon o'tган bo'lsangiz, hammasини:

```bash
git reflog
```

Natija shunday ko'рiнади:

```text
a1b2c3d HEAD@{0}: reset: moving to HEAD~1
9f8e7d6 HEAD@{1}: commit: Muhim ish
1234abc HEAD@{2}: commit: Oldingi ish
```

Bu yerда `HEAD@{1}` — "bitta harакат oldinги holat". Ro'yxatда "yo'qotган" deб o'ylаган commitингизни (masalan, `9f8e7d6 Muhim ish`) ko'рasiz — demak u yo'qolмаган!

## Yo'qolган ishni qaytarish

Ro'yxatдан kerakli commit xeshини (yoki `HEAD@{N}` belgisини) topиб, unга qayтасiz. Masalan, `reset` qilишдан oldinги holатга qaytмоqchи bo'lsangiz:

```bash
git reset --hard 9f8e7d6
```

Yoki o'sha commitни yangi branchга saqlаб olasiz:

```bash
git branch qutqarilgan-ish 9f8e7d6
```

Tamоm — "yo'qolган" ishингиз qaytди!

::: info Qadam-baqadam qutqariш
1. Vahimага tushмang — ish ehtimol joyiда;
2. `git reflog` yozиng;
3. ro'yxatдан kerakli (yo'qolган deб o'ylаган) commitни toping;
4. uning xeshини oliб, `git reset --hard <xesh>` yoki `git branch <nom> <xesh>` qiling;
5. ishингиз qaytди.
:::

## Nega bu muhim

`reflog` borлигини bilиш sizга **erkinlик** beradi. Git'да tajriba qilишдан qo'rqмаslik kerak — `reset`, `rebase`, branch o'chириш kabи "xavfли" amallardан keyin ham, agar xato qilсангиз, `reflog` orqали deyarли doim ortга qayta olasiz.

::: tip Bu — xavfsizlik to'rи
`git reflog` — go'yoki sirk akrobatи ostидаги xavfsizlik to'рi. U borлигини bilган akrobат dadilроq ishlайди. Siz ham Git bilan dadил ishlang: xato qilса ham, reflog sizni qutqaradi. Faqat eslаб qoling — bu to'r **lokal** va **vaqtинча** (bir necha hafta). Butunlай ishonchли zaxира uchun esा ishни GitHub'ga push qilиб turинг.
:::

## Cheklov

`reflog` kuchли, lekin chегарasи bor:

- u faqat **sizning kompyuteringizда** ishlайди (lokal tarix) — boshqa kompyuterда yo'q;
- "yo'qolган" commitlar abadiy emas — Git ularни bir muddatдан keyin tozalайди;
- hech qachon commit qilинмаган (faqat papkада turган, `git add` ham qilинмаган) o'zгаришни `reflog` qaytармайди.

Shuning uchun eng ishonchли himoya baribir: **tez-tez commit qilиш** va **GitHub'ga push qilиб turиш**.

@test
? `git reflog` nima ko'рsatadi?
+ HEAD'ning harакat tarixини — siz qaysi commitlarга qachon o'tganingizni
- Faqat oxirги commitни
- Fayllar ro'yxatини
- Internet tezligини
> Reflog "ko'рiнмай qolган" harакат tarixини ham ko'рsatadi.

? Git'да `reset --hard` qilinган commit haqiqatan butunlай yo'qoladими?
+ Yo'q — u Git ichiда bir muddat saqlanadi, reflog orqali topiladi
- Ha, darhol butunlай o'chadi
- Faqat GitHub'да qoladi
- Hech qachon topiб bo'лмайди
> Git ma'lumotni asosan qo'шadi; "yo'qolган" commit odatda reflog'да turadi.

? `git reflog` da `HEAD@{1}` nimani bildiradi?
+ Bitta harакat oldinги holat
- Birinchi branch
- 1-raqamli fayl
- Keyingi commit
> `HEAD@{N}` — N ta harакat oldinги HEAD holati.

? Reflog'дан topilган "yo'qolган" commitга qaytish uchun nima qilinadi?
+ Xeshини oliб `git reset --hard <xesh>` yoki `git branch <nom> <xesh>`
- Loyihani qayta clone qilish
- Git'ни qayta o'rnatish
- Hech narsa qilиб bo'лмайди
> Xeshни topиб, unга reset qilasiz yoki yangi branchга saqlaysiz.

? `reflog` ning mavjudlиги sizга nima beradi?
+ Erkinlik — xato qilишдан qo'rqмай, dadil tajriba qilиш imkonini
- Internetни tezlaштiradi
- Kodни avtomatik yozadi
- Loyihani pullik qiladi
> Reflog — "xavfsizlik to'рi"; xato qilсангиз ham ortга qayta olasiz.

? `git reflog` ning cheklovи qaysi?
+ U lokal va vaqtinча (bir necha hafta); boshqa kompyuterда yo'q
- U hech qachon eskirmaydi
- U butun internetда ishlaydi
- U commitlarni abadiy saqlaydi
> Shuning uchun ishonchли himoya — push qilиб turиш.

? Eng ishonchли himoya (ishni yo'qotмаslik) nima?
+ Tez-tez commit qilиш va GitHub'ga push qilиб turиш
- Faqat reflog'ga ishonish
- Hech qachon reset qilмаслик
- Kompyuterни o'chирмaslik
> Reflog lokal va vaqtинча; push qilинган ish esा serverда xavfsiz turadi.
@end
