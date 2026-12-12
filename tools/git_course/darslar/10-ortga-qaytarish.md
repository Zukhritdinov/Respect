---
title: Amallarni ortga qaytarish
module: Git asoslari
goal: Oxirgi commitни tuzatish (--amend), indeksdan olib qo'yish (git restore --staged) va fayl o'zgarishini bekor qilishni bilish.
---
Ishlаш jarayonida xato qilish tabiiy: izohni noto'g'ri yozdingiz, keraksiz faylni `git add` qildingiz yoki faylni buzib, kechagi holatga qaytmoqchisiz. Git bularni to'g'rilashning qulay yo'llarini beradi. Bu darsda eng ko'p kerak bo'ladigan uchta holatni ko'ramiz.

## 1. Oxirgi commitни tuzatish: --amend

Commit qilib bo'lgach, "izohда xato bor edi" yoki "bitta faylni qo'shishni unutibman" deb sezsangiz — butun commitni qaytadan qilish shart emas. **`--amend`** oxirgi commitни **ustidan yangilaydi**:

```bash
# izohni to'g'rilash:
git commit --amend -m "To'g'ri izoh matni"
```

Agar unutgan faylni qo'shmoqchi bo'lsangiz — avval uni `git add` qiling, keyin amend qiling:

```bash
git add unutilgan.txt
git commit --amend -m "Izoh (endi fayl ham qo'shildi)"
```

`--amend` yangi commit yaratmaydi — oxirgisining **o'rnini egallaydi**.

::: warn Yuborilgan commitni amend qilmang
`--amend` oxirgi commitni o'zgartiradi — ya'ni uning xeshi yangisiga almashadi. Agar commitni allaqachon serverga (GitHub'ga) yuborgan bo'lsangiz va boshqalar uni olgan bo'lsa, amend qilish chalkashlik keltiradi. Qoida: **faqat hali hech kimga yubormagan** (lokal) oxirgi commitni amend qiling.
:::

## 2. Indeksdan olib qo'yish: git restore --staged

Adashib faylni `git add` qildingizmi? Uni commitdan oldin indeksdan (staging) olib qo'yish oson:

```bash
git restore --staged fayl.txt
```

Bu buyruq faylni **indeksdan chiqaradi**, lekin fayldagi o'zgarishlaringizga **tegmaydi** — ular saqlanib qoladi, shunchaki endi "staged" emas. (`git status` ham sizga aynan shu buyruqni eslatib turadi.)

## 3. Fayldagi o'zgarishni bekor qilish: git restore

Faylни buzib qo'ydingiz va **oxirgi commitdagi holatiga qaytarmoqchisiz** (ya'ni add qilinmagan o'zgarishlaringizdan voz kechmoqchisiz)? Buning uchun:

```bash
git restore fayl.txt
```

Bu faylni oxirgi saqlangan holatiga qaytaradi.

::: warn Bu o'zgarishni butunlay yo'qotadi
`git restore fayl.txt` fayldagi **saqlanmagan** o'zgarishlarni butunlay o'chiradi — ularni qaytarib bo'lmaydi. Shuning uchun uni faqat "bu o'zgarishlar menga umuman kerak emas" deб ishonch hosil qilganingizda ishlating.
:::

## Qisqa jadval

Uch holatni esda saqlash uchun:

| Muammo | Yechim |
|---|---|
| Oxirgi commit izohi/mazmuni xato | `git commit --amend` |
| Adashib `git add` qildim | `git restore --staged fayl` |
| Fayldagi (add qilinmagan) o'zgarishdan voz kechaman | `git restore fayl` |

::: info git status — sizning do'stingiz
Nima qilishni unutsangiz, `git status` yozing. U nafaqat holatni ko'rsatadi, balki "indeksdan olish uchun `git restore --staged ...`" kabi aniq maslahatlar ham beradi. Shuning uchun u eng ko'p ishlatiladigan buyruq.
:::

@test
? Oxirgi commit izohida xato bor. Uni qanday to'g'rilaysiz?
+ `git commit --amend -m "To'g'ri izoh"`
- `git commit -m "To'g'ri izoh"` (yangi commit)
- `git restore`
- `git log`
> `--amend` oxirgi commitни yangilaydi, yangi commit yaratmaydi.

? `git commit --amend` nima qiladi?
+ Oxirgi commitни yangilaydi (o'rnini egallaydi), yangi commit yaratmaydi
- Har doim yangi commit qo'shadi
- Hamma commitlarni o'chiradi
- Faylni o'chiradi
> `--amend` oxirgisining o'rnini bosadi; xeshi ham o'zgaradi.

? Adashib `git add` qilingan faylni commitdan oldin indeksdan olib qo'yish uchun qaysi buyruq?
+ `git restore --staged fayl`
- `git rm fayl`
- `git commit --amend`
- `git add --undo fayl`
> `git restore --staged` faylni indeksdan chiqaradi, o'zgarishlarga tegmaydi.

? `git restore --staged fayl.txt` fayldagi o'zgarishlaringizga nima qiladi?
+ Hech narsa — o'zgarishlar saqlanadi, fayl faqat indeksdan chiqadi
- O'zgarishlarni butunlay o'chiradi
- Faylni o'chiradi
- Faylni commit qiladi
> `--staged` faqat indeksdan oladi; fayl mazmuni o'zgarmaydi.

? Faylni oxirgi commitdagi holatiga qaytarib, add qilinmagan o'zgarishlardan voz kechish uchun qaysi buyruq?
+ `git restore fayl.txt`
- `git restore --staged fayl.txt`
- `git commit --amend`
- `git status`
> `git restore fayl` faylni oxirgi saqlangan holatiga qaytaradi.

? `git restore fayl.txt` ni ishlatishda nimaga ehtiyot bo'lish kerak?
+ U fayldagi saqlanmagan o'zgarishlarni butunlay o'chiradi (qaytarib bo'lmaydi)
- U faylni internetga yuboradi
- U butun loyihani o'chiradi
- U hech qanday ta'sir qilmaydi
> Saqlanmagan o'zgarishlar yo'qoladi, shuning uchun faqat ishonch hosil qilib ishlating.

? Serverga (GitHub'ga) allaqachon yuborilgan commitni `--amend` qilish nega tavsiya etilmaydi?
+ Chunki commit xeshi o'zgaradi va bu boshqalarda chalkashlik keltiradi
- Chunki `--amend` umuman ishlamaydi
- Chunki internet o'chadi
- Chunki fayllar o'chadi
> `--amend` faqat hali yuborilmagan (lokal) oxirgi commit uchun xavfsiz.
@end
