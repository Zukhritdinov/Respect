---
title: Merge: branchlarni birlashtirish
module: Vetvlar (branch)
goal: Branchda qilingan ishni main'ga qo'shish (git merge), fast-forward va oddiy merge farqini tushunish.
---
Branchда yangi ishni tugatdingiz va u tayyor. Endi uni asosiy branchга (`main`) **qaytarib qo'shish** kerak. Bu amal — **merge** (birlashtirish). Branchlar hikoyasining asosiy qismi shu.

## Merge qanday ishlaydi

Merge — bu bir branchдaги o'zgarishlarни boshqa branchга **olib kelish**. Odatda tartib shunday:

1. avval o'zgarishlarни **qabul qiladigan** branchga o'tasiz (odatda `main`);
2. keyin kerakli branchни unga **merge** qilasiz.

Ya'ni: "men hozir shu branchдaman, falon branchни shunga qo'shaman".

```bash
git switch main                   # qabul qiladigan branchga o'tamiz
git merge yangi-imkoniyat         # yangi-imkoniyatni main'ga qo'shamiz
```

Shu ikki buyruqдан keyin `yangi-imkoniyat` branchidagi hamma commitlar `main` ga qo'shiladi. Endi `main` da ham o'sha ish bor.

## Fast-forward: eng oddiy holat

Agar siz branch ajratganingizdan keyin `main` da **hech qanday yangi commit bo'lmagan** bo'lsa, merge juda oddiy bo'ladi. Git shunchaki `main` ko'rsatkichини oldinga, branch turgan joyga **suradi**. Buni **fast-forward** (oldinga surish) deyiladi.

```text
Avval:
main
  |
  *----*          (yangi-imkoniyat shu yergacha ishladi)
       |
   yangi-imkoniyat

Merge'dan keyin (fast-forward):
            main
             |
  *----*----*
             |
        yangi-imkoniyat
```

Git buni "Fast-forward" deb aytadi. Hech qanday yangi commit yaratilmaydi — faqat `main` yorlig'i oldinga suriladi.

## Oddiy (3 tomonlama) merge

Endi boshqa holat: siz branchда ishlab turganingizда, kimdir (yoki o'zingiz) `main` ga ham yangi commit qo'shgan bo'lsa. Ya'ni ikkala branch ham oldinga ketgan. Bunda Git ikkala tomonning o'zgarishini **qo'shib**, yangi, maxsus **merge commit** yaratadi.

```text
  *----*----A        (main'da yangi ish: A)
   \
    *----B           (yangi-imkoniyat'da ish: B)

Merge'dan keyin:
  *----*----A----M   (M — merge commit, A va B ni birlashtiradi)
   \        /
    *----B
```

Bu holatда Git A va B ni avtomatik birlashtiradi va `M` degan yangi merge commit yaratadi. Ko'p hollarда buni o'zi muvaffaqiyatli qiladi — sizdan faqat merge commit izohини tasdiqlashни so'rashi mumkin.

::: info Ikki holat, bitta buyruq
Sizning ishingiz ikkala holatда ham bir xil: `git merge <branch>`. Fast-forward bo'ladimi yoki merge commit bo'ladimi — buni Git o'zi hal qiladi. Siz faqat natijani ko'rasiz.
:::

## Merge tugagach: branchни tozalash

Branchдaги ish `main` ga qo'shilgach, o'sha branch endi kerak emas. Uni o'chirib, loyihani toza saqlaysiz:

```bash
git branch -d yangi-imkoniyat
```

`-d` (delete) merge qilingan branchни xavfsiz o'chiradi. (Ish allaqachon `main` да bo'lgani uchun hech narsa yo'qolmaydi.)

::: tip To'liq oqim
Branch bilan ishning to'liq aylanmasi shunday:

```bash
git switch -c xususiyat      # 1. branch yaratib, o'tamiz
# ... ishlaymiz, commit qilamiz ...
git switch main              # 2. main'ga qaytamiz
git merge xususiyat          # 3. ishni main'ga qo'shamiz
git branch -d xususiyat      # 4. keraksiz branchni o'chiramiz
```

Bu — Git bilan professional ishlashning asosiy naqshi. Yodда tuting.
:::

Lekin ba'zan merge paytida muammo chiqadi: ikki branch **bir xil joyни** har xil o'zgartirgan bo'lsa. Buni **konflikt** deyiladi — keyingi darsда aynan shuni ko'ramiz.

@test
? Merge (birlashtirish) nima qiladi?
+ Bir branchdagi o'zgarishlarni boshqa branchga olib keladi (qo'shadi)
- Branchni o'chiradi
- Yangi branch yaratadi
- Faylni o'chiradi
> Merge branchдaги ishni boshqa branchга (odatda main'ga) qo'shadi.

? `yangi-imkoniyat` ni `main` ga qo'shish uchun to'g'ri tartib qaysi?
+ Avval `git switch main`, keyin `git merge yangi-imkoniyat`
- Avval `git switch yangi-imkoniyat`, keyin `git merge main`
- Faqat `git merge` (branchsiz)
- `git branch main yangi-imkoniyat`
> Avval qabul qiladigan branchga o'tasiz, keyin kerakliни unga merge qilasiz.

? Fast-forward merge qachon bo'ladi?
+ Branch ajratilgandan keyin `main` da yangi commit bo'lmaganda
- Har doim
- Konflikt bo'lganда
- Branch o'chirilganда
> Bunda Git shunchaki `main` yorlig'ini oldinga suradi, yangi commit yaratmaydi.

? Ikkala branch ham oldinga ketgan bo'lsa (ikkisida ham yangi commit), merge nima yaratadi?
+ Yangi merge commit (ikki tomonni birlashtiradigan)
- Hech narsa
- Fast-forward
- Yangi branch
> Bu "3 tomonlama" merge; Git ikki o'zgarishni qo'shib merge commit yaratadi.

? Fast-forward va merge commit holatlarida sizning buyrug'ingiz qanday farq qiladi?
+ Farq qilmaydi — ikkalasida ham `git merge <branch>`; qaysi birini Git o'zi hal qiladi
- Fast-forward uchun `git merge`, boshqasi uchun `git commit`
- Har biri uchun boshqa buyruq
- Merge commit uchun buyruq yo'q
> Siz doim `git merge` yozasiz; natija turini Git o'zi aniqlaydi.

? Ishi `main` ga qo'shilgan branchni xavfsiz o'chirish uchun qaysi buyruq?
+ `git branch -d branch-nomi`
- `git delete branch-nomi`
- `git merge -d branch-nomi`
- `git switch -d branch-nomi`
> `-d` merge qilingan branchni xavfsiz o'chiradi (ish allaqachon main'da).

? Merge paytida ikki branch bir xil joyni har xil o'zgartirgan bo'lsa, nima yuzaga keladi?
+ Konflikt (conflict)
- Fast-forward
- Yangi branch
- Hech narsa, Git o'zi hal qiladi
> Bir xil joyning qarama-qarshi o'zgarishini Git o'zi hal qilolmaydi — bu konflikt.
@end
