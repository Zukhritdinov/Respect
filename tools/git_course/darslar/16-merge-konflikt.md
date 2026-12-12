---
title: Merge konfliktlari
module: Vetvlar (branch)
goal: Merge konflikti nimaligini, Git uni qanday belgilashini va uni qo'lda hal qilishni bilish.
---
Odatda Git branchlarni o'zi muvaffaqiyatli birlashtiradi. Lekin ba'zan u o'zi hal qilolmaydigan holat chiqadi — bu **merge konflikti**. Boshida u qo'rqinchli ko'rinadi, lekin aslida oddiy. Bu darsда uni qanday hal qilishni o'rganamiz.

## Konflikt qachon chiqadi

Konflikt faqat bitta holatда chiqadi: **ikki branch faylning bir xil qatorini har xil o'zgartirgan** bo'lsa. 

Masalan, `main` da kimdir sarlavhani "Salom" deb o'zgartirdi, siz esa o'z branchingizда o'sha sarlavhani "Assalomu alaykum" deb o'zgartirdingiz. Merge paytida Git o'ylanib qoladi: "qaysi birini qoldiray? Men bilmayman — buni odam hal qilsin". Shu payt u sizdan yordam so'raydi.

::: info Konflikt — xato emas
Konflikt — bu Git buzilgani yoki siz xato qilganingiz emas. Bu shunchaki "ikki kishi bir joyni har xil o'zgartirdi, qaysi biri to'g'ri ekanini men bilolmayman" degani. Jamoada ishlaganda bu tabiiy hodisa. Qo'rqmang.
:::

## Git nima deydi

`git merge` paytida konflikt chiqsa, Git to'xtaydi va shunday deydi:

```text
CONFLICT (content): Merge conflict in fayl.txt
Automatic merge failed; fix conflicts and then commit the result.
```

Demak `fayl.txt` da konflikt bor. `git status` yozsangiz, u konfliktli fayllarни "both modified" (ikkalasi ham o'zgartirgan) deb ko'rsatadi.

## Konflikt belgilari

Konfliktli faylni ochsangiz, Git o'sha joyga maxsus **belgilar** qo'yib qo'ygan bo'ladi:

```text
<<<<<<< HEAD
Salom
=======
Assalomu alaykum
>>>>>>> yangi-imkoniyat
```

Buni o'qish oson:

- `<<<<<<< HEAD` dan `=======` gacha — **sizning joriy branchingizdagi** (HEAD) variant (`Salom`);
- `=======` dan `>>>>>>> yangi-imkoniyat` gacha — **qo'shilayotgan branchdagi** variant (`Assalomu alaykum`);
- `=======` — ikki variantни ajratuvchi chiziq.

## Konfliktни hal qilish

Hal qilish — bu **faylni to'g'rilab, qaysi variant qolishini o'zingiz hal qilish**. Uch yo'l bor: birinchisini qoldirasiz, ikkinchisini qoldirasiz, yoki ikkisini birlashtirib yangi variant yozasiz. Qaysi biri bo'lsa ham — belgilarни (`<<<<<<<`, `=======`, `>>>>>>>`) **butunlay o'chirib tashlaysiz**.

Masalan, ikkinchi variantни tanladik. Faylни shunday qoldiramiz:

```text
Assalomu alaykum
```

Barcha konflikt belgilari o'chdi, faqat kerakli matn qoldi.

## Hal qilgandan keyin

Faylні to'g'rilab, belgilarني o'chirgandan keyin, Git'ga "men buni hal qildim" deb aytasiz — faylні `git add` qilasiz, keyin merge'ni commit bilan yakunlaysiz:

```bash
git add fayl.txt         # "konflikt hal qilindi" deb belgilaymiz
git commit               # merge'ni yakunlaymiz
```

(Bu commitда odatda Git tayyor izoh taklif qiladi — uni qoldirib, saqlasangiz bo'ladi.)

::: warn Belgilarni albatta o'chiring
Eng ko'p uchraydigan xato — konflikt belgilarini (`<<<<<<<`, `=======`, `>>>>>>>`) faylда qoldirib ketish. Ularni butunlay o'chirganingizga ishonch hosil qiling, aks holda ular kodingizда qolib, xatoга sabab bo'ladi. Faylні `git add` qilishдан oldin bir ko'zdan kechiring.
:::

## Qadam-baqadam xulosa

```bash
git merge yangi-imkoniyat    # 1. merge qilamiz — konflikt chiqdi
git status                   # 2. qaysi fayllar konfliktli ekanini ko'ramiz
# 3. har bir konfliktli faylni ochib, kerakli variantni qoldiramiz,
#    konflikt belgilarini o'chiramiz
git add fayl.txt             # 4. hal qilinganini belgilaymiz
git commit                   # 5. merge'ni yakunlaymiz
```

Mana shu — konfliktни hal qilish. Ko'rib turganingizdek, qiyin emas: Git qayerда muammo borligini aniq ko'rsatadi, siz esa qaysi variant to'g'ri ekanini aytasiz.

@test
? Merge konflikti qachon chiqadi?
+ Ikki branch faylning bir xil qatorini har xil o'zgartirganда
- Har safar merge qilganда
- Faqat yangi fayl qo'shilganда
- Internet yo'q bo'lganда
> Git bir joyning qarama-qarshi ikki o'zgarishidan qaysini qoldirishni o'zi hal qilolmaydi.

? Konflikt haqida qaysi gap to'g'ri?
+ Bu xato emas, balki "ikki o'zgarishdan qaysi biri to'g'ri" ni odam hal qilishi kerak degani
- Bu Git buzilganини bildiradi
- Bu loyiha yo'qolganини bildiradi
- Bu har doim sizning xatoyingiz
> Konflikt — jamoa ishiда tabiiy hodisa; uni odam hal qiladi.

? Konfliktli faylда `<<<<<<< HEAD` dan `=======` gacha bo'lgan qism nimani bildiradi?
+ Sizning joriy branchingizdagi (HEAD) variantni
- Qo'shilayotgan branchdagi variantni
- O'chirilgan matnni
- Xato xabarini
> `HEAD` tomoni — siz turgan branchdagi variant; `=======` dan keyingisi — qo'shilayotgani.

? Konfliktni hal qilish aslida nima demak?
+ Faylni to'g'rilab, qaysi variant qolishini hal qilish va konflikt belgilarini o'chirish
- Git'ni qayta o'rnatish
- Faylni o'chirish
- Kompyuterni qayta yoqish
> Siz kerakli variantni qoldirib, `<<<`, `===`, `>>>` belgilarini o'chirasiz.

? Konfliktli faylda `<<<<<<<`, `=======`, `>>>>>>>` belgilari bilan nima qilish kerak?
+ Butunlay o'chirib tashlash
- Faylda qoldirish
- Faqat birinchisini o'chirish
- Ularni commit izohiga ko'chirish
> Belgilarni qoldirib ketish keng tarqalgan xato; ularni to'liq o'chiring.

? Konfliktli faylni to'g'rilagandan keyin Git'ga uni hal qilganingizni qanday bildirasiz?
+ Faylni `git add` qilib, keyin `git commit` bilan merge'ni yakunlaysiz
- `git merge --cancel` bilan
- Hech narsa qilmaysiz
- Faylni o'chirib yuborasiz
> `git add` "hal qilindi" deб belgilaydi, `git commit` esa merge'ni tugatadi.

? Qaysi fayllar konfliktli ekanini qaysi buyruq ko'rsatadi?
+ `git status` (ularni "both modified" deб ko'rsatadi)
- `git merge --show`
- `git conflict`
- `git log`
> `git status` konfliktli fayllarni va keyingi qadamlar bo'yicha maslahatni ko'rsatadi.
@end
