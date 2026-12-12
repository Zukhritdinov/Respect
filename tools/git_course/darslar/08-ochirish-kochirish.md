---
title: Fayllarni o'chirish va ko'chirish
module: Git asoslari
goal: Git kuzatayotgan faylni to'g'ri o'chirish (git rm), nomini o'zgartirish/ko'chirish (git mv) va indekslashni o'tkazib yuborishni bilish.
---
Loyihada fayllar nafaqat qo'shiladi — ba'zan ularni o'chirish yoki nomini o'zgartirish kerak bo'ladi. Git kuzatayotgan fayllar bilan buni to'g'ri qilishning o'z yo'li bor.

## Faylni o'chirish: git rm

Agar Git kuzatayotgan faylni butunlay o'chirmoqchi bo'lsangiz, **`git rm`** ishlatasiz:

```bash
git rm eski.txt
```

Bu buyruq ikki ishni birdan qiladi:

1. faylni papkadan **o'chiradi**;
2. bu o'chirishni **indeksga belgilaydi** (ya'ni keyingi commitga "fayl o'chirildi" deb yoziladi).

Keyin odatdagidek commit qilasiz:

```bash
git commit -m "eski.txt fayli o'chirildi"
```

::: info Shunchaki o'chirsangiz nima bo'ladi?
Agar faylni Git'siz, oddiygina (masalan, muharrirda yoki `rm` bilan) o'chirsangiz, Git buni "fayl o'zgardi (o'chirildi)" deb ko'radi, lekin hali indekslanmagan bo'ladi. Keyin uni `git add` yoki `git rm` bilan belgilab, commit qilishingiz kerak. `git rm` esa ikki qadamni birdan bajargani uchun qulayroq.
:::

## Faylni saqlab, faqat kuzatuvdan chiqarish

Ba'zan faylni **diskdan o'chirmasdan**, faqat Git kuzatuvidan chiqarmoqchi bo'lasiz. Masalan, adashib `git add` qilib yuborgan `.env` faylini kuzatuvdan olib tashlash kerak, lekin faylning o'zi papkada qolsin. Buning uchun `--cached` ishlatasiz:

```bash
git rm --cached .env
```

Endi `.env` fayli papkada qoladi, lekin Git uni kuzatmaydi. (Keyin uni `.gitignore` ga qo'shib qo'ygan ma'qul — 7-darsni eslang.)

## Faylni ko'chirish yoki nomini o'zgartirish: git mv

Faylning nomini o'zgartirish yoki uni boshqa joyga ko'chirish uchun **`git mv`** bor:

```bash
git mv eski-nom.txt yangi-nom.txt
```

Bu buyruq faylning nomini o'zgartiradi va bu o'zgarishni darhol indeksga belgilaydi. Keyin commit qilasiz:

```bash
git commit -m "fayl nomi yangi-nom.txt ga o'zgartirildi"
```

::: tip git mv — qulaylik uchun
Aslida Git fayl nomi o'zgarganini o'zi ham sezadi. `git mv eski yangi` — bu shunchaki uch qadamni (o'chirish, yangi nom bilan yaratish, ikkalasini `git add` qilish) bitta qisqa buyruqqa jamlangan qulay usul.
:::

## Indekslashni o'tkazib yuborish: commit -a

Har safar `git add` qilib, keyin `git commit` qilish ba'zan zerikarli. Agar fayl Git **allaqachon kuzatayotgan** bo'lsa (ya'ni ilgari commit qilingan), `git commit -a` bilan `git add` qadamini o'tkazib yuborishingiz mumkin:

```bash
git commit -a -m "Hamma kuzatilayotgan fayllardagi o'zgarish saqlandi"
```

`-a` — "hamma kuzatilayotgan fayllardagi o'zgarishni avtomatik indeksga qo'sh" degani.

::: warn -a yangi fayllarga ishlamaydi
`-a` faqat Git **allaqachon kuzatayotgan** fayllarga ishlaydi. Yangi (untracked) faylni u qo'shmaydi — uni baribir avval `git add` qilishingiz kerak. Shuning uchun `-a` qulay, lekin har doim `git status` bilan tekshirib turing.
:::

@test
? Git kuzatayotgan faylni o'chirib, bu o'chirishni commitga belgilash uchun qaysi buyruq?
+ `git rm fayl`
- `git delete fayl`
- `git add fayl`
- `git status fayl`
> `git rm` faylni papkadan o'chiradi va o'chirishni indeksga belgilaydi.

? `git rm` aniq nechta ishni bajaradi?
+ Ikkitani: faylni papkadan o'chiradi va o'chirishni indeksga belgilaydi
- Faqat faylni papkadan o'chiradi
- Faqat indeksga belgilaydi, fayl qoladi
- Hech narsa
> Shuning uchun `git rm` dan keyin to'g'ridan-to'g'ri commit qilish mumkin.

? Faylni diskda saqlab, faqat Git kuzatuvidan chiqarish uchun nima yozasiz?
+ `git rm --cached fayl`
- `git rm fayl`
- `git mv fayl`
- `git add fayl`
> `--cached` faylni diskda qoldiradi, faqat kuzatuvdan chiqaradi (masalan, adashib qo'shilgan `.env`).

? Faylning nomini o'zgartirish yoki uni ko'chirish uchun qaysi buyruq?
+ `git mv eski yangi`
- `git rename eski yangi`
- `git rm eski yangi`
- `git move eski yangi`
> `git mv` nomni o'zgartiradi va o'zgarishni indeksga belgilaydi.

? `git commit -a` nima qiladi?
+ Allaqachon kuzatilayotgan fayllardagi o'zgarishlarni avtomatik indekslab, commit qiladi
- Yangi fayllarni ham qo'shib commit qiladi
- Faylni o'chiradi
- Internetga yuboradi
> `-a` `git add` qadamini o'tkazib yuboradi, lekin faqat kuzatilayotgan fayllar uchun.

? `git commit -a` nega yangi (untracked) faylni qo'shmaydi?
+ Chunki `-a` faqat Git allaqachon kuzatayotgan fayllarга ishlaydi
- Chunki yangi fayllar zararli
- Chunki `-a` umuman ishlamaydi
- Chunki yangi fayllar avtomatik o'chiriladi
> Yangi faylni avval `git add` qilish kerak; `-a` uni ko'rmaydi.

? Adashib `git add .env` qilib yubordingiz. Faylni saqlab, kuzatuvdan chiqarishning to'g'ri yo'li qaysi?
+ `git rm --cached .env`, keyin uni `.gitignore` ga qo'shish
- `git rm .env` (faylni butunlay o'chirish)
- Hech narsa qilmaslik
- `git add .env` ni yana takrorlash
> `--cached` faylni diskda qoldiradi; `.gitignore` esa keyin uni qayta qo'shilishdan saqlaydi.
@end
