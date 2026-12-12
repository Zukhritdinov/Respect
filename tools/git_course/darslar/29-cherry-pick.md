---
title: Cherry-pick — bitta commitni ko'chirish
module: Foydali vositalar
goal: git cherry-pick bilan bitta aniq commitni boshqa branchga ko'chirishni va qachon kerakligini tushunish.
---
Ba'zan butun branchни emas, undan **faqat bitta commitni** boshqa branchga olib o'tmoqchи bo'lasiz. Buning uchun **`git cherry-pick`** bor. Nomи ham shuni aytadi: "gilos terish" — ya'ni kerakli bitta donани tanlab olish.

## Muammo: faqat bitta commit kerak

Tasavvur qiling, `rivojlantirish` degan branchда uch commit qildingiz. Shu payt bitta commit — masalan, muhim xato tuzatishi — **darhol `main` ga ham kerak** bo'lиб qoldi. Lekin qolган ikki commit hali tayyor emas, ularni `main` ga qo'шиб bo'лмайди.

Butun branchni merge qilsangiz — tayyor bo'lмаган ikki commit ham tushadi. Kerak emas. Sizга **aynan o'sha bitta commit** kerak. Mana shu yerда cherry-pick yordam beradi.

## git cherry-pick

Cherry-pick bitta commitни **nusxalaб**, joriy branchning oxirига **qo'шади**. Avval kerakli commitning **xeshини** bilиб olasiz (9-дарс, `git log --oneline`):

```bash
git log --oneline
```

```text
a1b2c3d Muhim xato tuzatildi      <- shu kerak
9f8e7d6 Yarim ish 2
1234abc Yarim ish 1
```

Keyin `main` ga o'tиб, o'sha commitни cherry-pick qilasiz:

```bash
git switch main
git cherry-pick a1b2c3d
```

Tamоm — `a1b2c3d` commitidaги o'zгариш endi `main` да ham bor. Qolган ikki commit esa `rivojlantirish` branchдa qolди, tegmадик.

::: info Merge'dan farqi
- **merge** (15-дарс) — branchning **hamма** commitlarini birlaштiradi;
- **cherry-pick** — branchдан **faqat siz tanlagan bitta** (yoki bir nechта) commitни oladi.

Ya'ni cherry-pick — "tanlab olish" vositаси.
:::

## Bir nechта commitni ko'chirish

Bir nechта commitни birdan cherry-pick qilиш ham mumkin — xeshларни ketма-ket yozib:

```bash
git cherry-pick a1b2c3d 7e8f9a0
```

Bu ikki commitni ham joriy branchга ko'chиради.

## Qachon ishlatiladi?

Cherry-pick quyidаги holatларда foydali:

- **shoshilinch tuzatish** (hotfix): bitta xato tuzatishини boshqa branchга darhol ko'chириш kerak bo'лganда;
- adashиб **noto'g'ri branchда** commit qilган bo'lsangiz — uni to'g'ri branchга ko'chириш uchun;
- boshqa branchдаги **bitta foydali o'zгариш**ни olмоqchи bo'lsangiz, qolганини emas.

::: tip Ehtiyot bo'ling — nusxa yaratadi
Cherry-pick commitning **nusxаsини** yaratadi (yangi xesh bilan). Ya'ni asl commit o'z branchида qoladi, `main` да esa uning nusxаsи paydo bo'ladi. Bir xil o'zгариш ikki joyда bo'либ qolмаслиги uchun, keyinchalik o'sha branchni merge qilсангиз, ehtiyot bo'ling (ba'zан bu takror yoki kичик konflikt keltиради). Shuning uchun cherry-pick'ни kerak bo'лганда, o'ylаб ishlatinг — har kuni ishlатиладиган vosita emas.
:::

@test
? `git cherry-pick` nima qiladi?
+ Bitta aniq commitni boshqa branchning oxiriga nusxalab qo'shadi
- Butun branchni birlashtiradi
- Branchni o'chiradi
- Hamma commitlarni ko'chiradi
> Cherry-pick — "tanlab olish": faqat kerakli commitni oladi.

? Merge va cherry-pick farqi nima?
+ Merge branchning hamма commitlarини oladi; cherry-pick faqat tanlangan bittasini
- Ular bir xil
- Cherry-pick hammasini, merge bittasini
- Cherry-pick faqat main uchun
> Cherry-pick — bitta (yoki bir nechта) commitни tanlab ko'chириш vositаси.

? Cherry-pick qilишдan oldin nimani bilib olish kerak?
+ Kerakli commitning xeshini (`git log --oneline` orqали)
- Branch parolини
- Faylning hajmини
- Internet tezlигини
> Xeshни bilиб, keyin `git cherry-pick <xesh>` qilasiz.

? Qaysi holat cherry-pick uchun tipik misol?
+ Bitta shoshilinch xato tuzatishini boshqa branchга darhol ko'chириш
- Butun loyihani o'chириш
- Internetни tezlaштириш
- Yangi hisob ochиш
> Hotfix — bitta tuzatishни merge qilмасдан ko'chириш — asosий holat.

? Bir nechта commitni birdan cherry-pick qilиш uchun nima qilinadi?
+ Xeshларни ketма-ket yoziladi: `git cherry-pick xesh1 xesh2`
- Mumkin emas, faqat bitta
- `git merge` ishlatiladi
- Har birини alohida branchга qo'шiladi
> Bir nechта xeshni ketма-ket yoziб, hammasини ko'chирасiz.

? Cherry-pick commit bilan aslida nima qiladi?
+ Uning nusxаsини (yangi xesh bilan) yaratadi; asl commit o'z branchида qoladi
- Asl commitни o'chиради
- Commitни ikkala branchдан ham o'chиради
- Hech narsa yaratмайди
> Nusxа yaratilгани uchun keyinchalik merge'да ehtiyot bo'лиш kerak.

? Cherry-pick haqида qaysi maslahat to'g'ri?
+ Kerak bo'лганда, o'ylаб ishlatиш kerak — har kuni ishlатиладиган vosita emas
- Har bir commit uchun ishlатиш kerak
- Merge o'рнига doim ishlатиш kerak
- Hech qachon ishlатмаслик kerak
> Cherry-pick maxsus holatлар uchun; kundalik birlaштириш uchun merge ishlatiladi.
@end
