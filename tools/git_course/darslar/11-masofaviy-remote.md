---
title: Masofaviy repozitoriylar (remote)
module: Git asoslari
goal: Masofaviy repozitoriy nima ekanini, uni ulashni (remote add), o'zgarishlarni olish (fetch/pull) va yuborishni (push) bilish.
---
Hozirgacha hamma ishni o'z kompyuteringizda qildik. Lekin Git'ning asl kuchi — **boshqalar bilan ishlash** va kodni **bulutда (serverda) saqlash**. Buning uchun **masofaviy repozitoriy** (inglizcha *remote*) tushunchasi bor.

**Masofaviy repozitoriy** — bu loyihangizning boshqa joyda (odatda internetda, masalan GitHub'da) turgan nusxasi. Siz unga o'z o'zgarishlaringizni **yuborasiz** va undan boshqalarning o'zgarishlarini **olasiz**.

## Masofaviy repozitoriylarni ko'rish

Loyihangizga qanday masofaviy repozitoriylar ulanganini ko'rish:

```bash
git remote
```

Yoki manzillari bilan birga:

```bash
git remote -v
```

Agar loyihani `git clone` qilgan bo'lsangiz, Git avtomatik `origin` degan masofaviy repozitoriyni ulab qo'ygan bo'ladi:

```text
origin  https://github.com/foydalanuvchi/loyiha.git (fetch)
origin  https://github.com/foydalanuvchi/loyiha.git (push)
```

::: info origin nima?
`origin` — bu shunchaki **nom** (taxallus), masofaviy repozitoriyning uzun manzilini har safar yozmaslik uchun. Odatda asosiy masofaviy repozitoriyga `origin` deb nom beriladi — bu Git'ning odati. Siz boshqa nom ham berishingiz mumkin.
:::

## Masofaviy repozitoriy ulash: git remote add

Agar loyihani `git init` bilan o'zingiz ochgan bo'lsangiz, unда hali masofaviy repozitoriy yo'q. Uni ulash uchun `git remote add` ishlatasiz:

```bash
git remote add origin https://github.com/foydalanuvchi/loyiha.git
```

Bu yerda `origin` — beradigan nomingiz, keyingisi — masofaviy repozitoriy manzili. Endi loyihangiz o'sha serverga bog'landi.

## O'zgarishlarni yuborish: git push

O'z commitlaringizni masofaviy repozitoriyga **yuborish** — bu **push**:

```bash
git push origin main
```

Bu yerda:

- `origin` — qayerga yuborish (masofaviy repozitoriy nomi);
- `main` — qaysi branch (tarmoq) ni yuborish.

Birinchi marta yuborayotganda ba'zan `-u` qo'shiladi (keyin shu branch uchun `origin main` ni eslab qoladi):

```bash
git push -u origin main
```

Shundan keyin oddiygina `git push` yozsangiz ham yetarli bo'ladi.

## O'zgarishlarni olish: fetch va pull

Boshqalar masofaviy repozitoriyга yangi o'zgarishlar yuborgan bo'lishi mumkin. Ularni olishning ikki yo'li bor.

**`git fetch`** — yangi o'zgarishlarni serverdan **yuklab oladi**, lekin sizning fayllaringizga hali **tegmaydi**. Siz avval ko'rib chiqasiz:

```bash
git fetch origin
```

**`git pull`** — yangi o'zgarishlarni yuklab oladi **va** darhol sizning joriy branchingizga **qo'shib** qo'yadi. Ya'ni `pull` = `fetch` + qo'shib qo'yish:

```bash
git pull origin main
```

::: tip fetch yoki pull?
`git pull` tez va qulay — kundalik ishда ko'proq shu ishlatiladi. `git fetch` esa ehtiyotkorroq: avval nima kelganini ko'rib, keyin qo'shasiz. Boshlash uchun `git pull` ni eslab qolsangiz yetarli.
:::

## Odatiy jamoa ish oqimi

Jamoada ishlaganda odatiy aylanma shunday bo'ladi:

```bash
git pull origin main          # boshqalarning yangi ishini olamiz
# ... o'z ishimizni qilamiz ...
git add .
git commit -m "O'z o'zgarishim"
git push origin main          # o'z ishimizni yuboramiz
```

Ya'ni: **ishga o'tirganda `pull`, ishni tugatganda `push`**. Bu bilan hamma bir-biridan xabardor bo'lib, hech kimning ishi yo'qolmaydi.

@test
? Masofaviy repozitoriy (remote) nima?
+ Loyihangizning boshqa joyda (odatda internetda) turgan nusxasi
- Loyihangizdagi eng katta fayl
- Commit izohi
- O'chirilgan fayllar papkasi
> Remote — o'zgarishlarni yuboradigan va oladigan, boshqa joydagi nusxa.

? `git clone` qilganda Git avtomatik qanday nom bilan masofaviy repozitoriy ulaydi?
+ `origin`
- `main`
- `remote`
- `master`
> Odatda asosiy masofaviy repozitoriyga `origin` nomi beriladi.

? `origin` aslida nima?
+ Masofaviy repozitoriy manziliga berilgan qisqa nom (taxallus)
- Git'ning o'zi
- Branch nomi
- Commit turi
> `origin` — uzun manzilni har safar yozmaslik uchun nom.

? O'z commitlaringizni masofaviy repozitoriyga yuborish qaysi buyruq?
+ `git push`
- `git pull`
- `git fetch`
- `git commit`
> `git push` lokal commitlarni serverga yuboradi.

? `git fetch` va `git pull` farqi nima?
+ `fetch` faqat yuklab oladi (fayllarga tegmaydi); `pull` yuklab oladi va darhol qo'shib qo'yadi
- Ular bir xil
- `fetch` yuboradi, `pull` oladi
- `pull` faqat yuklab oladi, qo'shmaydi
> `pull` = `fetch` + joriy branchga qo'shib qo'yish.

? Yangi (git init bilan ochilgan) loyihaga masofaviy repozitoriy ulash uchun qaysi buyruq?
+ `git remote add origin <manzil>`
- `git clone <manzil>`
- `git push <manzil>`
- `git init <manzil>`
> `git remote add` masofaviy repozitoriyni nomi va manzili bilan ulaydi.

? Jamoada ishda odatiy tartib qanday?
+ Ishga o'tirganda `pull`, ishni tugatganda `push`
- Faqat `push`, hech qachon `pull`
- Faqat `commit`, server kerak emas
- Avval `push`, keyin `pull`
> Avval boshqalarning ishini olasiz (`pull`), keyin o'zingiznikini yuborasiz (`push`).
@end
