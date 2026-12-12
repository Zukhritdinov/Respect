---
title: Commit tarixini ko'rish: git log
module: Git asoslari
goal: Loyiha tarixini git log bilan ko'rish va uni qisqa, qulay ko'rinishlarda chiqarishni bilish.
---
Loyihada bir nechta commit qilganingizdan keyin, tabiiy savol tug'iladi: "ilgari nima qilgan edim?". Git butun tarixni saqlaydi va uni ko'rish uchun **`git log`** buyrug'i bor.

## git log — oddiy ko'rinish

```bash
git log
```

Bu buyruq commitlarni **eng yangisidan eng eskisiga** qarab ro'yxat qiladi. Har bir commit uchun ko'rsatadi:

- commitning **xeshi** (40 belgili uzun ID);
- **kim** qilgani (ism va email — 4-darsda sozlagan edik);
- **qachon** qilingani;
- commit **izohi**.

```text
commit 1a2b3c4d... (eng yangi)
Author: Abduvahob <abduvahob@example.com>
Date:   Mon Dec 12 10:00:00 2026

    Login formasiga parol tekshiruvi qo'shildi

commit 9f8e7d6c... (undan oldingi)
Author: Abduvahob <abduvahob@example.com>
Date:   Mon Dec 12 09:30:00 2026

    Birinchi fayl qo'shildi
```

::: info Uzun ro'yxatdan chiqish
`git log` ko'p commit bo'lsa, ularni sahifa-sahifa ko'rsatadi. Pastga tushish uchun strelka yoki `Space`, **chiqish uchun `q`** (quit) tugmasini bosing. Bu Git'da ko'p joyda shunday.
:::

## Qisqa ko'rinish: --oneline

To'liq `git log` ko'p joy egallaydi. Har commitni **bitta qatorga** sig'dirish uchun `--oneline` ishlatiladi:

```bash
git log --oneline
```

Natija ancha ixcham — har qatorda qisqa xesh va izoh:

```text
1a2b3c4 Login formasiga parol tekshiruvi qo'shildi
9f8e7d6 Birinchi fayl qo'shildi
```

Amalda tarixga tez nazar tashlash uchun eng ko'p shu ishlatiladi.

## Nechta commitni ko'rsatish: -N

Faqat oxirgi bir nechta commitni ko'rish uchun `-` dan keyin son yozasiz:

```bash
git log -3
```

Bu faqat oxirgi 3 ta commitni ko'rsatadi. `--oneline` bilan birga ham ishlatsa bo'ladi:

```bash
git log --oneline -5
```

## O'zgarishlar bilan birga: -p

Har bir commitда **aynan nima o'zgarganini** (diff) ham ko'rish uchun `-p` qo'shasiz:

```bash
git log -p
```

Bu har commit ostida o'sha commitдаги `+`/`-` o'zgarishlarni ham ko'rsatadi (9-darsdagi `git diff` kabi).

## Daraxt ko'rinishi: --graph

Keyinchalik branch (tarmoq) lar bilan ishlaganingizda, tarixni **daraxt** sifatida ko'rish qulay bo'ladi:

```bash
git log --oneline --graph
```

Hozircha bitta chiziqli tarixda bu oddiy ko'rinadi, lekin branchlar paydo bo'lganda (keyingi bobda) juda foydali bo'ladi.

::: tip Eng ko'p ishlatiladigani
Amalda eng ko'p yoziladigani — `git log --oneline`. Tez, ixcham va tarixning umumiy manzarasini bir ko'rishda beradi. Buni yodda tuting.
:::

@test
? Loyihaning commit tarixini qaysi buyruq ko'rsatadi?
+ `git log`
- `git status`
- `git diff`
- `git show history`
> `git log` commitlar ro'yxatini, eng yangisidan eskisiga qarab chiqaradi.

? `git log` har commit uchun nimani ko'rsatmaydi?
+ Faylning hozirgi to'liq mazmunini
- Commit xeshini (ID)
- Kim va qachon qilganini
- Commit izohini
> `git log` xesh, muallif, sana va izohni ko'rsatadi; faylning to'liq mazmunini emas.

? Har commitni bitta qisqa qatorda ko'rsatish uchun qaysi variant?
+ `git log --oneline`
- `git log --short`
- `git log --small`
- `git log -1line`
> `--oneline` har commitni qisqa xesh + izoh ko'rinishida bitta qatorga sig'diradi.

? Faqat oxirgi 3 ta commitni ko'rish uchun nima yozasiz?
+ `git log -3`
- `git log last 3`
- `git log --count 3`
- `git log 3commits`
> `-N` oxirgi N ta commitni chiqaradi; masalan `git log -3`.

? Har commitda aynan qaysi qatorlar o'zgarganini (diff) `git log` bilan ko'rish uchun qaysi variant?
+ `git log -p`
- `git log -d`
- `git log --diff-only`
- `git log -changes`
> `-p` har commit ostida o'zgarishlar farqini (+/−) ham ko'rsatadi.

? `git log` ko'p commit chiqarib, ekranni to'ldirib yubordi. Undan qanday chiqasiz?
+ `q` tugmasini bosib
- `Esc` ni ikki marta
- Kompyuterni o'chirib
- `exit` deb yozib
> Git'da bunday ro'yxatlardan chiqish uchun `q` (quit) bosiladi.

? Tarixni daraxt ko'rinishida (ayniqsa branchlar bilan foydali) ko'rish uchun qaysi variant?
+ `git log --graph`
- `git log --tree`
- `git log --branch`
- `git log --map`
> `--graph` tarixni daraxt chiziqlari bilan ko'rsatadi; branchlar bilan ayniqsa qulay.
@end
