---
title: Kurs yakuni, shpargalka va keyingi qadamlar
module: Yakun
goal: Butun kursni jamlash, eng kerakli buyruqlar shpargalkasini olish va keyin nima qilishni bilish.
---
Tabriklaymiz! Siz Git va GitHub kursini to'liq tugatdingiz. Noldan boshlаб — versiya nazorati nima ekanидан tortib, professional jamoа ish oqimигача — hammasини o'rgandingiz. Bu dars — butun safarни jamlab, oldinга yo'l ko'рsатиб beradi.

## Nimalarni o'rgandingiz

- **1-bob (Boshlash):** versiya nazorati nima, Git qanday ishlaydi (suratlar, uch holat), o'rnatish va sozlash.
- **2-bob (Git asoslari):** repo yaratish, `add`/`commit`, `.gitignore`, `diff`, `log`, `restore`, remote, teg.
- **3-bob (Vetvlar):** branch, `merge`, konfliktlar, boshqarish, masofaviy branch, rebase.
- **4-bob (GitHub):** repo ulash, README, Issues, Pull Request, fork, jamoa oqimi.
- **5-bob (Foydali vositalar):** stash, reset, cherry-pick, reflog.

Bu — bitta dasturchining kundalik ishini qamrab oladigan to'liq bilim. Endi siz haqiqiy loyihalarда Git'ни ishonch bilan ishlата olasiz.

## Eng kerakli buyruqlar shpargalkasi

| Buyruq | Nima qiladi |
|---|---|
| `git init` | Yangi repozitoriy ochadi |
| `git clone <url>` | Tayyor repozitoriyni yuklaydi |
| `git status` | Hozirgi holatni ko'rsatadi |
| `git add <fayl>` | O'zgarishni saqlashga belgilaydi |
| `git commit -m "izoh"` | O'zgarishni saqlaydi (surat) |
| `git log --oneline` | Tarixni ixcham ko'rsatadi |
| `git diff` | Aniq nima o'zgarganini ko'rsatadi |
| `git switch -c <branch>` | Yangi branch ochib, unga o'tadi |
| `git switch <branch>` | Branchga o'tadi |
| `git merge <branch>` | Branchni joriysiga qo'shadi |
| `git push` | O'zgarishni serverga yuboradi |
| `git pull` | Serverdan yangilikni oladi |
| `git stash` / `git stash pop` | Ishni vaqtincha yashiradi / qaytaradi |
| `git reset HEAD~1` | Oxirgi commitni ortga qaytaradi |
| `git reflog` | "Yo'qolgan" ishni topadi |

::: tip Shpargalkani saqlab qo'ying
Hammasini yodlashga urinmang — bu jadval boshda yetarli. Ishlay-ishlay, eng kerakliлари o'zi yodда qolади. Shubha bo'lsa — `git status` va `git <buyruq> -h` sizning doimiy do'stingiz (4-дарс).
:::

## Eng muhim odatlar

Bir necha oltin qoida, butun kursдан jamlangan:

1. **Tez-tez, kичкинаgina commit qiling** — toza izоh bilan.
2. **Har vazifа uchun alohida branch** (topic branch) — `main` doim toza bo'lsin.
3. **Ishni boshlaшdan oldin `git pull`** qiling.
4. **Muhim ishni GitHub'ga push qilиб turинг** — yo'qolмаslik uchun.
5. **Jamoада PR orqали ishlang** — har o'zgариш ko'рiб chiqilсин.
6. **Qo'rqмай tajriba qiling** — `reflog` sizni qutqaradi.

## Keyingi qadamlar

Git'ни haqiqatan o'zlaштириш uchun — **amaliyot**. Bilim faqat ishlатганда mustahkamlanadi:

- **o'z loyihангизни** GitHub'ga qo'ying (hatто kичик bo'lса ham);
- har kuni ishingizда Git'ни ishlating — `add`, `commit`, `push`;
- branch va PR bilan ishlаб ko'ring (hatто yolg'iz bo'lsangiz ham);
- biror **ochiq loyihага** kичик hissa qo'шиб ko'ring (25-дарс, fork + PR);
- README yozиб, loyihангизни chiroyли ko'рсатинг.

::: info Siz endi "Git bilaman" deya olasiz
Ko'pchилик dasturchи Git'ни "qandaydir sirли narsa" deб o'ylайди va faqat ikki-uchта buyruqни yodlаб ishlайди. Siz esа Git qanday **ishlашини** tushunasiz — suratlardan branchgача, PR'дан reflog'гача. Bu sizни ko'pchиликдан ajratib turadi. Qolгани — amaliyot. Omad!
:::

Yana bir bor tabriklaymiz — kursни oxirигача yetkazganingiz o'zи katta yutuq. Endi bu bilimни amalда ishlатinг va dasturchи sifатида o'сinг.

@test
? Yangi, bo'sh papkada Git repozitoriy ochish uchun qaysi buyruq?
+ `git init`
- `git clone`
- `git start`
- `git new`
> `git init` papka ichida `.git` yaratib, repozitoriy ochadi (5-dars).

? O'zgarishni saqlash (surat) uchun tartib qaysi?
+ `git add` bilan belgilash, keyin `git commit` bilan saqlash
- Faqat `git commit`
- Faqat `git push`
- `git status` keyin `git log`
> O'zgartirdim → add bilan belgiladim → commit bilan saqladim (6-dars).

? Yangi branch ochib, darhol unга o'tish uchun qaysi buyruq?
+ `git switch -c <branch>`
- `git branch <branch>`
- `git merge <branch>`
- `git checkout <branch>` (faqat o'tish)
> `git switch -c` yaratadi va o'tadi (14-dars).

? Branchдаги ishни `main` ga qo'шиш uchun qaysi buyruq (main'да turib)?
+ `git merge <branch>`
- `git push <branch>`
- `git stash <branch>`
- `git reset <branch>`
> Avval main'ga o'tib, keyin `git merge <branch>` qilasiz (15-dars).

? Serverdan boshqalarning yangi ishini olish uchun qaysi buyruq?
+ `git pull`
- `git push`
- `git commit`
- `git init`
> `git pull` serverdagi yangilikni oladi; `git push` esa yuboradi (11-dars).

? Yarim ishni commit qilмасдan vaqtинча chetга olib qo'yish uchun?
+ `git stash`
- `git reset --hard`
- `git commit`
- `git branch`
> `git stash` yarim ishni yashiradi; `git stash pop` qaytaradi (27-dars).

? Jamoада o'zgarishни `main` ga qo'шишning to'g'ri usuli qaysi?
+ Branchда ishlaб, Pull Request orqali taklif qilish (ko'рiб chiqish uchun)
- To'g'ridan-to'g'ri `main` ga push qilish
- Faqat email yuborish
- Hech kimга aytмасдан qo'шиб qo'yish
> PR har o'zgarishning ko'рiб chiqilishini ta'minlaydi (24-, 26-darslar).

? "Yo'qolган" deб o'ylаган commitни topish uchun qaysi buyruq?
+ `git reflog`
- `git log` (faqat joriy)
- `git status`
- `git clone`
> `git reflog` HEAD harакat tarixини ko'рsatiб, "yo'qolган" ishни topadi (30-dars).

? Ishни yo'qotмаslikning eng ishonchли yo'li nima?
+ Tez-tez commit qilиш va GitHub'ga push qilиб turиш
- Kompyuterни hech qachon o'chирмaslik
- Faqat bitta fayl bilan ishlаш
- Git'ни ishlатмaslik
> Push qilинган ish serverда xavfsiz; reflog esa faqat lokal va vaqtинча.

? Git'ни haqiqatan o'zlаштириshning kaliti nima?
+ Amaliyot — har kuni haqiqiy loyihаларда ishlатиш
- Faqat barcha buyruqni yodlаш
- Faqat nazariyани o'qиш
- Hech narsa, o'zи keladi
> Bilim amalда mustahkamlanadi; o'z loyihангизда Git'ни ishlating.
@end
