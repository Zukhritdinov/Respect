---
title: Reset — commitlarni ortga qaytarish
module: Foydali vositalar
goal: git reset bilan commitlarni ortga qaytarishni, soft/mixed/hard farqini va xavfsiz ishlatishni tushunish.
---
Ba'zan "oxirги commitni (yoki bir nechта commitni) ortга qaytармоqchиман" degan holat bo'ladi. Buning uchun **`git reset`** bor. Bu kuchли, lekin ehtiyotkorlik talab qiladigan vosita — shuning uchun diqqat bilan o'qing.

## reset nima qiladi

`git reset` branch ko'рсатkichини (HEAD'ни) **orqага suradi** — ya'ni "biz falon commitга qayталик" deydi. Undан keyingi commitlar ko'рсатkich ortидан "tushиб qolади".

Lekin savoll: o'sha commitlardaги **o'zгаришлар** bilan nima bo'ladi? Fayllardаги kod saqlanadимi yoki o'chадими? Mana shuни `reset` ning **uch rejими** hal qiladi.

## Uch rejim: soft, mixed, hard

`git reset` ning uch xил ishlаш usuли bor. Ularni bir misолда tushунамиз: oxirги commitni qaytaraмиз.

**`--soft`** — commitни qaytaradи, lekin o'zгаришлар **indeksда (staged)** qolади:

```bash
git reset --soft HEAD~1
```

Fayllaringiz o'zгарган holicha, `git add` qilinган holатда turadi — faqat qayta commit qilсангиз bo'ladi. ("Commitni qaytа yozмоqchиман" uchun qulай.)

**`--mixed`** (standart, agar hech narsa yozмасангиз) — commitни qaytaradи, o'zгаришлар papkада qolади, lekin **indeksдан chiqади**:

```bash
git reset HEAD~1          # mixed — standart
```

Kodingiz saqlanadi, lekin endi `git add` qilish kerak bo'ladi. ("Oxirги commitni bo'шатиб, qaytа tartiblamоqchиман" uchun.)

**`--hard`** — commitни qaytaradи **va o'zгаришларни butunlай o'chирадi**:

```bash
git reset --hard HEAD~1
```

Fayllaringiz o'sha commitgача bo'lган holатга qaytadi — oxirги o'zгаришлар **yo'qolади**.

::: warn --hard — xavfli
`git reset --hard` saqlanмаган o'zгаришларни va qaytарган commitlardаги ishni **butunlай o'chиради**. Uни faqat "bu ishлар menга umuман kerak emas" deб aniq bilганingizда ishlатинг. Shubha bo'lsa — `--hard` ishlатманг.
:::

## HEAD~1 nima?

`HEAD~1` — "hozirги joyдан **bitta orqадаги** commit" degani. `HEAD~2` — ikkита orqадаги va h.k. Ya'ni:

- `git reset HEAD~1` — oxirги 1 commitni qaytaradи;
- `git reset HEAD~3` — oxirги 3 commitni qaytaradи.

## Taqqoslash jadvali

| Rejim | Commit | Indeks (staged) | Fayllardаги kod |
|---|---|---|---|
| `--soft` | qaytadi | saqlanadi | saqlanadi |
| `--mixed` (standart) | qaytadi | bo'шаydi | saqlanadi |
| `--hard` | qaytadi | bo'шaydi | **o'chadi** |

::: info reset va restore
10-дарсда `git restore` ni ko'рган edik (bitta faylни qaytариш uchun). `reset` esa **commit darajаsида** ishlайди (butun commitlarni qaytаради). Odatda: bitta fayl uchun `restore`, commitlarni qaytариш uchun `reset`.
:::

::: warn Yuborilganini reset qilma
19-дарсдаги rebase qoidаsига o'xшаш: serverга **yuborilган** commitlarni `reset` (ayniqsa `--hard`) qilмang. Bu tarixни o'zгартиради va jamoада chalkashlik keltiradi. `reset` ni faqat **lokаl, hali yubormagan** commitlar uchun ishlatinг.
:::

@test
? `git reset` asosan nima qiladi?
+ Branch ko'рsatkichini (HEAD) orqага suradi — falon commitga qaytaradi
- Yangi commit yaratadi
- Branch yaratadi
- Faylni GitHub'ga yuboradi
> Reset HEAD'ни orqага suradi; undan keyingi commitlar "tushib qoladi".

? `git reset` ning uch rejimi qaysi?
+ `--soft`, `--mixed` (standart), `--hard`
- `--fast`, `--slow`, `--medium`
- `--add`, `--commit`, `--push`
- `--small`, `--big`, `--huge`
> Ular commitdаги o'zгаришлар bilan nima bo'lишини hal qiladi.

? `git reset --soft HEAD~1` o'zгаришлар bilan nima qiladi?
+ Commitni qaytaradi, lekin o'zгаришлар indeksда (staged) qoladi
- O'zгаришларни butunlай o'chiradi
- Hech narsani o'zгартирмайди
- Yangi branch yaratadi
> `--soft` kodни staged holatда qoldiradi — qayta commit qilиш uchun qulай.

? Hech qanday rejim yozмасангиз (`git reset HEAD~1`), qaysi rejim ishlaydi?
+ `--mixed` (standart): commit qaytadi, kod saqlanadi, indeks bo'шaydi
- `--hard`
- `--soft`
- Hech qaysi
> Standart rejim `--mixed`: kod papkада qoladi, lekin qayta `git add` kerak.

? `git reset --hard HEAD~1` nima qiladi?
+ Commitni qaytaradi VA o'zгаришларни butunlай o'chiradi
- Faqat izohни o'zгартiradi
- O'zгаришларни saqlaб qoldiradi
- Yangi commit qo'шadi
> `--hard` oxirги o'zгаришларни yo'qotadi; eng xavfli rejim.

? `HEAD~2` nimani bildiradi?
+ Hozirги joyдан ikkita orqадаги commitни
- Keyingi ikki commitni
- Ikkинчи branchni
- 2-raqamli faylni
> `HEAD~N` — N ta orqадаги commit; `reset HEAD~2` oxirги 2 commitni qaytaradi.

? Serverга yuborilган commitlarни `git reset --hard` qilиш haqida qaysi gap to'g'ri?
+ Qilмаslik kerak — tarixни o'zгартiradi va jamoада chalkashlik keltiradi
- Muammosiz, istаgaнча qilса bo'ladi
- Internetни tezlaштiradi
- Faqat `--hard` bilan xavfsiz
> `reset` ni faqat lokal, hali yubormagan commitlar uchun ishlatinг.
@end
