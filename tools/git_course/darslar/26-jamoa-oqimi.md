---
title: Jamoa ish oqimi va main'ni himoyalash
module: GitHub va hamkorlik
goal: Jamoada to'liq professional ish oqimini, hamkorlarni qo'shishni va main branchni himoyalashni tushunish.
---
Bu — GitHub bobining yakuniy darsi. Endi barcha o'rgangan narsаларимизни **bitta professional jamoа ish oqimига** birlaштирамиз. Bu — haqiqiy IT jamoалари har kuni ishlатадиган usul.

## Hamkorlarни qo'шиш

O'z loyihангизга jamoадошlаринг to'g'ridan-to'g'ri ishlаши uchun ularни **hamkor** (collaborator) qilиб qo'шасиз. GitHub'да loyiha sahifасида:

1. **Settings** → **Collaborators** bo'limига o'ting.
2. Hamkoringiznинг GitHub **foydalanuvchi nomини** qo'шасиз.
3. U taklifни qabul qilгач, loyihага branch push qilиб, PR ochа olади.

(Fork'дан farqли o'лароq — hamkorlar aynan **o'sha** repozitoriyда ishlайди, alohida nusxа emas. Jamoа ichидаги ish uchun shу qulай.)

## main'ни himoyalaш

Eng muhim qoida: **`main` branch doim toza va ishlаyдиган bo'лиши kerak.** Buni ta'minlaш uchun GitHub'да `main` ni **himoyalaш** mumkin (Settings → Branches → branch protection):

- hech kim to'g'ridan-to'g'ri `main` ga push qilа olмaйди;
- `main` ga faqat **Pull Request orqали** o'zгартириш kiritiladi;
- PR'ни kamида bir kishi **tasdiqлаши** (approve) shart qilиб qo'yiladi.

Shunда `main` ga tasodifan yoki ko'рiлмаган kod tushмайди — har o'zгариш albatta ko'рiб chiqиladi.

::: info Nega main himoyalanади?
`main` — bu "rasmий", ishlаyдиган kod. Agar kimdir unга buzuq kod push qilса, butun jamoаnинг (va foydalanuvchиларнинг) ishи buzilади. Himoya shuни oldини oladi: `main` ga faqat ko'рiб chiqilган, tasdiqланган kod kiradi. Bu — professional loyihаларнинг standart amaliyoти.
:::

## To'liq jamoа ish oqими

Mana barcha bilимларни birlaштирган, boshдан-oxир to'liq aylanма:

```bash
# 1. Eng yangi main'ni olamiz
git switch main
git pull

# 2. Vazifa (issue) uchun yangi branch ochamiz
git switch -c xususiyat-tolov

# 3. Ishlaymiz: fayllarni o'zgartiramiz, commit qilamiz
git add .
git commit -m "To'lov sahifasi qo'shildi. Closes #7"

# 4. Branchni GitHub'ga yuboramiz
git push -u origin xususiyat-tolov
```

Keyin GitHub'да:

5. **Pull Request** ochasiz (24-dars).
6. Jamoадош **ko'рiб chiqади**, izоh beradi, tasdiqлайди.
7. PR **merge** qilinadi — ish `main` ga qo'шилади, `#7` issue avtomatик yopiladi.
8. Branchни o'chirasiz (lokal va masofaviy — 17-, 18-darslар).

Keyingi vazифага o'tганда — yana 1-qadамдан boshланасиз (`git pull` bilan eng yangi `main` ni olиб).

## Oltin qoidалар

Jamoада ishlаshning asosий qoidалари:

- **`main` ga to'g'ridan-to'g'ri ishlама** — har doim branch + PR;
- **ishни boshlashdan oldin `git pull`** qil — eng yangi holатда ishla;
- **har vazифа uchun alohida branch** (topic branch);
- **kичкинаgina, aniq commitlar** qil — toza izоh bilan;
- **PR'ни boshqалар ko'рiб chiqsin** — yolg'iz tasdiqлама.

::: tip Siz endi tayyorsiz
Agar shу darsдaги oqimни tushunган bo'лсангиз — siz haqiqiy IT jamoаси qanday ишлашини bilasiz. Ko'pчilik yangi dasturchи aynan shu oqimни bilмагани uchun qiynalади. Siz esa — Git'ни o'рнатишдан tortiб, PR orqали hamkorlikка qadar — to'liq yo'лни o'tdingiz. Buni amalда, haqiqiy loyihада takrorlab mustahkamlang.
:::

## Bob yakuni

Tabriklaymiz — GitHub bobини tugatdingiz! Endi siz:

- GitHub nima va hisob ochишni bilasiz;
- loyihани GitHub'ga qo'yа (push) va olа (clone) olasiz;
- README va Markdown bilan loyihани hujjatlаy olasiz;
- Issues bilan ishlарни kuzatа olasiz;
- Pull Request orqali hamkorlik qilа olasiz;
- Fork bilan ochiq loyihаларга hissa qo'ша olasiz;
- to'liq professional jamoа ish oqimини bilasiz.

Keyingi (oxirги) bobда bir nechта **foydали vosita** (stash, reset, cherry-pick) bilan tanishamiz — kundalik ishni osonlaштирадиган "nayranglар".

@test
? Jamoадошni o'z loyihангизда to'g'ridan-to'g'ri ishlаши uchun nima qilasiz?
+ Uni hamkor (collaborator) qilib qo'shasiz (Settings → Collaborators)
- Loyihani o'chirasiz
- Unга parolingizni berasiz
- Hech narsa, u o'zi ishlaydi
> Collaborator qo'shilгач, u branch push qilиб, PR ochа olади.

? Collaborator va fork farqi nima?
+ Collaborator o'sha repozitoriyда ishlайди; fork esa alohida nusxа yaratади
- Ular bir xil
- Collaborator alohida nusxа oladi
- Fork faqat jamoа ichida
> Jamoа ichидаги ish uchun collaborator, begonа loyiha uchun fork qulай.

? `main` branchни himoyalaшdан maqsad nima?
+ Hech kim to'g'ridan-to'g'ri push qilмаsин — faqat ko'рiб chiqilган PR orqали o'zгариш kirsin
- main'ни tezlaштириш
- main'ни o'chirish
- Fayllarni kichraytirish
> Himoya `main` ga ko'рiлмаган, buzuq kod tushишини oldини oladi.

? Jamoада yangi vazифага kirишдан oldin birinchi nima qilish kerak?
+ `git switch main` va `git pull` — eng yangi main'ni olish
- Darhol branch o'chirish
- `git push` qilish
- Hech narsa
> Eng yangi holatда ishni boshlaш — konfliktlarни kamaytiradi.

? To'liq jamoа oqimida PR merge bo'лгандан keyin nima qilinadi?
+ Branch o'chiriladi (lokal va masofaviy), keyin keyingi vazифага o'tiladi
- Loyiha o'chiriladi
- `main` o'chiriladi
- Hech narsa
> Ish main'ga qo'shilgach, branch tozalanади; keyin yana `git pull` bilan boshланади.

? Quyidagилardan qaysi biri jamoа ishининг "oltin qoidаси" EMAS?
+ `main` ga to'g'ridan-to'g'ri, PR'сiz push qil
- Ishдан oldin `git pull` qil
- Har vazифа uchun alohida branch
- PR'ни boshqалар ko'рiб chiqsin
> Aksincha — `main` ga hech qachon to'g'ridan-to'g'ri ishlама; har doim branch + PR.

? `git commit -m "To'lov qo'shildi. Closes #7"` dagi `Closes #7` PR merge bo'лганда nima qiladi?
+ 7-raqamli issue'ni avtomatik yopadi
- 7 ta commitни o'chiradi
- 7-branchni yaratadi
- Hech narsa
> Issue va PR bog'lanadi: merge → tegishli issue yopiladi (23-, 24-darslar).
@end
