---
title: Keraksiz fayllar (.gitignore) va o'zgarishni ko'rish (git diff)
module: Git asoslari
goal: Keraksiz fayllarni .gitignore bilan e'tiborsiz qoldirishni va git diff bilan aniq nima o'zgarganini ko'rishni bilish.
---
Loyihada har bir fayl ham Git kuzatishiga arzimaydi. Ba'zi fayllar avtomatik hosil bo'ladi yoki maxfiy bo'ladi — ularni Git'ga qo'shish shart emas, hatto zararli. Bu darsda shunday fayllarni qanday **e'tiborsiz qoldirishni**, va o'zgarishlarni aniq **ko'rishni** o'rganamiz.

## .gitignore — keraksiz fayllarni e'tiborsiz qoldirish

Har safar `git status` yozganingizda, kuzatilmaydigan keraksiz fayllar ro'yxatni to'ldirib, chalkashtirsa — bu bezovta qiladi. Yechim: loyiha papkasida **`.gitignore`** degan maxsus fayl yaratasiz va unга e'tibor bermaslik kerak bo'lgan fayllar/papkalarni yozasiz. Git ularни umuman ko'rsatmaydi va kuzatmaydi.

`.gitignore` fayli ichida har qatorda bitta qoida bo'ladi:

```text
# izoh — # bilan boshlanadi
node_modules/        # butun papkani e'tiborsiz qoldirish (oxirida /)
*.log                # .log bilan tugaydigan hamma fayl
.env                 # maxfiy sozlamalar fayli
__pycache__/         # Python keshi
```

Bu yerda:

- `#` bilan boshlangan qator — izoh;
- `nom/` (oxirida slash) — butun papkani e'tiborsiz qoldiradi;
- `*.log` — `*` istalgan nomni bildiradi, ya'ni `.log` bilan tugaydigan hamma fayl;
- oddiy nom (`.env`) — aynan o'sha fayl.

::: warn Maxfiy fayllarni albatta e'tiborsiz qoldiring
Parollar, API kalitlari, maxfiy sozlamalar (`.env` kabi) HECH QACHON Git'ga tushmasligi kerak — ayniqsa GitHub'ga yuborsangiz, ular hammaga ochiq bo'lib qoladi. Bunday fayllarni loyihaning boshida darhol `.gitignore` ga yozib qo'ying.
:::

::: info .gitignore ning o'zi Git'ga qo'shiladi
`.gitignore` faylining o'zi esa, aksincha, Git'ga qo'shiladi (`git add .gitignore` va commit). Shunda jamoadagi hamma bir xil qoidalardan foydalanadi.
:::

## git diff — aniq nima o'zgardi

`git status` qaysi fayllar o'zgarganini aytadi, lekin **aniq nima** o'zgarganini — qaysi qator qo'shilgan, qaysisi o'chirilganini — ko'rsatmaydi. Buning uchun **`git diff`** bor.

**Indekslanmagan o'zgarishlar** (ya'ni o'zgartirdingiz, lekin hali `git add` qilmadingiz) ni ko'rish:

```bash
git diff
```

Natijada Git o'zgarishlarni qator-ba-qator ko'rsatadi:

- `+` bilan boshlangan qator — **qo'shilgan** qator;
- `-` bilan boshlangan qator — **o'chirilgan** qator.

```text
-Eski qator
+Yangi qator
```

**Indekslangan** (ya'ni `git add` qilib bo'lgan) o'zgarishlarni ko'rish uchun `--staged` qo'shasiz:

```bash
git diff --staged
```

::: tip Ikkisining farqini eslang
`git diff` — hali `git add` qilinmagan o'zgarishlarni ko'rsatadi.
`git diff --staged` — `git add` qilingan (commitga tayyor) o'zgarishlarni ko'rsatadi.
Commitdan oldin `git diff --staged` bilan "aynan nimani saqlayapman?" deb tekshirish — juda foydali odat.
:::

## Odatiy ish oqimi

`.gitignore` va `diff` bilan to'liqroq ish oqimi shunday ko'rinadi:

```bash
git status            # nima o'zgardi?
git diff              # aniq nima o'zgardi (hali add qilinmaganlar)?
git add fayl.txt      # kerakligini belgilaymiz
git diff --staged     # commitga aynan nima kirishini tekshiramiz
git commit -m "Izoh"  # saqlaymiz
```

@test
? `.gitignore` fayli nima uchun ishlatiladi?
+ Git e'tibor bermasligi (kuzatmasligi) kerak bo'lgan fayllarni ro'yxatlash uchun
- Fayllarni o'chirish uchun
- Commit izohlarini saqlash uchun
- Parollarni shifrlash uchun
> `.gitignore` dagi fayllarni Git ko'rsatmaydi va kuzatmaydi.

? `.gitignore` da `*.log` qatori nimani bildiradi?
+ `.log` bilan tugaydigan hamma faylni e'tiborsiz qoldirish
- Faqat `log` nomli bitta faylni
- Barcha fayllarni
- `log` papkasini yaratish
> `*` istalgan nomni bildiradi; `*.log` barcha `.log` fayllariga mos keladi.

? Parollar va maxfiy sozlamalar (`.env`) haqida to'g'ri gap qaysi?
+ Ular Git'ga tushmasligi uchun `.gitignore` ga yozilishi kerak
- Ular albatta commit qilinishi kerak
- Ular GitHub'da ochiq bo'lsa ham zarari yo'q
- Git ularni o'zi himoyalaydi
> Maxfiy fayllar Git'ga (ayniqsa GitHub'ga) tushsa, hammaga ochiq bo'lib qoladi.

? Fayl ichida aynan qaysi qatorlar o'zgarganini qaysi buyruq ko'rsatadi?
+ `git diff`
- `git status`
- `git log`
- `git add`
> `git status` qaysi fayl o'zgarganini, `git diff` esa aynan nima o'zgarganini ko'rsatadi.

? `git diff` natijasida `+` bilan boshlangan qator nimani bildiradi?
+ Qo'shilgan qatorni
- O'chirilgan qatorni
- O'zgarmagan qatorni
- Xato qatorni
> `+` — qo'shilgan, `-` — o'chirilgan qator.

? `git diff` va `git diff --staged` farqi nima?
+ `git diff` — hali add qilinmagan, `git diff --staged` — add qilingan o'zgarishlarni ko'rsatadi
- Ular bir xil
- `git diff` faqat yangi fayllarni ko'rsatadi
- `--staged` o'zgarishlarni o'chiradi
> `--staged` indeksdagi (commitga tayyor) o'zgarishlarni ko'rsatadi.

? `.gitignore` faylining o'zi bilan nima qilinadi?
+ U ham Git'ga qo'shiladi (commit qilinadi), toki jamoada bir xil qoidalar bo'lsin
- U hech qachon commit qilinmaydi
- U avtomatik o'chiriladi
- U faqat GitHub'da yaratiladi
> `.gitignore` ning o'zi commit qilinadi, shunda hamma bir xil qoidalardan foydalanadi.
@end
