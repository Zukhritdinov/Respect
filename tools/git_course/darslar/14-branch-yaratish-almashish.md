---
title: Branch yaratish va almashish
module: Vetvlar (branch)
goal: Yangi branch yaratish, branchlar orasida almashish va branchda commit qilishni amalda bilish.
---
13-darsda branch g'oyasini tushundik. Endi amalga o'tamiz: branch yaratamiz, unga o'tamiz va unda ishlaymiz.

## Branch yaratish: git branch

Yangi branch yaratish uchun:

```bash
git branch yangi-imkoniyat
```

Bu `yangi-imkoniyat` degan branch yaratadi. Lekin diqqat: bu sizni o'sha branchga **o'tkazmaydi** — siz hali eski branchда (masalan, `main`) turasiz. Yangi branch shunchaki yaratildi, xolos.

**Mavjud branchlar ro'yxatini ko'rish:**

```bash
git branch
```

Natijada branchlar ro'yxati chiqadi, joriy branch oldiда `*` belgisi bilan:

```text
* main
  yangi-imkoniyat
```

Bu yerda `*` `main` oldida turibdi — demak hozir `main` branchдasiz.

## Branchga o'tish: git switch

Yaratilgan branchga o'tish uchun **`git switch`** ishlatiladi:

```bash
git switch yangi-imkoniyat
```

Endi siz `yangi-imkoniyat` branchidasiz. `git branch` yozsangiz, `*` endi uning oldida turadi.

**Yaratish va o'tishni birga qilish.** Ko'pincha branch yaratib, darhol unga o'tmoqchi bo'lasiz. Buni bitta buyruq bilan qilish mumkin — `-c` (create) qo'shiladi:

```bash
git switch -c yangi-imkoniyat
```

Bu `yangi-imkoniyat` ni yaratadi **va** darhol unga o'tadi. Amalда eng ko'p shu ishlatiladi.

::: info checkout ni ham uchratasiz
Eski darsliklar va loyihalarда branchga o'tish uchun `git checkout yangi-imkoniyat` (yaratib o'tish uchun `git checkout -b`) ishlatilgan. U hali ham ishlaydi. Lekin `git switch` yangiroq va aniqroq (faqat branch almashtirish uchun), shuning uchun biz uni ishlatamiz. Ikkalasi ham to'g'ri.
:::

## Branchда ishlash

Branchга o'tganingizdan keyin, odatdagidek ishlaysiz: fayllarни o'zgartirasiz, `git add` va `git commit` qilasiz. Lekin endi bu commitlar **faqat shu branchда** bo'ladi — `main` ga umuman ta'sir qilmaydi.

```bash
git switch -c yangi-imkoniyat   # branch yaratib, unga o'tdik
# ... fayllarni o'zgartiramiz ...
git add .
git commit -m "Yangi imkoniyat qo'shildi"
```

Endi `yangi-imkoniyat` branchida bitta yangi commit bor, `main` da esa yo'q. Agar `git switch main` bilan `main` ga qaytsangiz, o'sha o'zgarishlaringizни ko'rmaysiz — ular `yangi-imkoniyat` branchida "kutib" turadi. Yana `git switch yangi-imkoniyat` qilsangiz, qaytib keladi.

::: tip O'zgarishlarni saqlab, keyin almashing
Branch almashtirishdan oldin joriy branchдagi o'zgarishlaringizni commit qilib qo'ygan ma'qul. Aks holda Git ba'zan almashishga yo'l qo'ymaydi (chunki saqlanmagan o'zgarishlaringiz yo'qolishi mumkin). Qoida: **almashishdan oldin commit qiling**.
:::

## Amaliy manzara

Branchlar nega qulay ekaniga qaytaylik (13-darsdagi misol):

```bash
# main'da tinch ishlab turibmiz
git switch -c yangi-imkoniyat    # yangi ish uchun branch
# ... ishlaymiz, commit qilamiz ...

# shu payt shoshilinch xato chiqdi!
git switch main                  # darhol main'ga qaytamiz (toza holat)
git switch -c xato-tuzatish      # xato uchun alohida branch
# ... xatoni tuzatamiz, commit qilamiz ...

git switch yangi-imkoniyat       # yana yangi ishimizga qaytamiz
# ... davom etamiz, hech narsa yo'qolmadi ...
```

Ko'ryapsizmi — har ish o'z branchida, bir-biriga xalaqit bermaydi. Keyingi darsda bu branchlarни qanday qilib birlashtirishni (`merge`) o'rganamiz.

@test
? Yangi branch yaratish uchun qaysi buyruq?
+ `git branch yangi-nom`
- `git switch yangi-nom`
- `git commit yangi-nom`
- `git new yangi-nom`
> `git branch <nom>` yangi branch yaratadi (lekin sizni unga o'tkazmaydi).

? `git branch yangi-nom` yozdingiz. Endi qaysi branchdasiz?
+ Hali eski branchda (masalan, main) — yaratish o'tkazmaydi
- Avtomatik yangi branchda
- Hech qaysi branchda
- Ikkala branchda birdan
> `git branch` faqat yaratadi; o'tish uchun alohida `git switch` kerak.

? Mavjud branchni yaratilgan branchga o'tish uchun qaysi buyruq?
+ `git switch yangi-nom`
- `git branch yangi-nom`
- `git move yangi-nom`
- `git go yangi-nom`
> `git switch <nom>` sizni o'sha branchga o'tkazadi.

? `git branch` (argumentsiz) natijasida joriy branch qanday ko'rsatiladi?
+ Oldida `*` belgisi bilan
- Qizil rangda
- Katta harflar bilan
- Oxirida `!` bilan
> `*` joriy (hozir turgan) branchni bildiradi.

? Branch yaratib, darhol unga o'tish uchun qaysi buyruq?
+ `git switch -c yangi-nom`
- `git switch yangi-nom`
- `git branch -c yangi-nom`
- `git commit -c yangi-nom`
> `git switch -c` (create) yaratadi va darhol o'tadi; amalda eng ko'p ishlatiladi.

? `yangi-imkoniyat` branchida commit qildingiz. `main` ga nima bo'ladi?
+ Hech narsa — commit faqat `yangi-imkoniyat` branchida qoladi
- `main` ham o'sha commitни oladi
- `main` o'chiriladi
- Ikkala branch birlashadi
> Branchdagi commitlar faqat o'sha branchда bo'ladi; `main` ga ta'sir qilmaydi.

? Eski `git checkout -b yangi-nom` buyrug'i nimaga teng?
+ `git switch -c yangi-nom` ga (branch yaratib, unga o'tish)
- `git branch yangi-nom` ga (faqat yaratish)
- `git commit` ga
- `git merge` ga
> `checkout -b` va `switch -c` bir xil ishni qiladi; `switch` yangiroq usul.

? Branch almashtirishdan oldin nima qilgan ma'qul?
+ Joriy branchdagi o'zgarishlarni commit qilib qo'yish
- Internetni o'chirish
- Hamma branchlarni o'chirish
- Kompyuterni qayta yoqish
> Saqlanmagan o'zgarishlar yo'qolmasligi uchun avval commit qiling.
@end
