---
title: Issues — vazifa va muammolarni kuzatish
module: GitHub va hamkorlik
goal: GitHub Issues nima uchun kerakligini, issue ochish va uni commit bilan bog'lashni bilish.
---
Loyiha ustида ishlaganда doim savollar chiqadi: "bu xatoни kim tuzatadi?", "falon imkoniyat qachon qo'shiladi?", "bu vazifани kim oldi?". GitHub bularni kuzatish uchun **Issues** degan vositани beradi.

## Issue nima

**Issue** (muammo/vazifa) — bu loyihада qilinishi kerak bo'lган biror ish yoki hal qilinishi kerak bo'lган muammo haqидаги **yozuv**. U quyidagilar uchun ishlatiladi:

- **xato (bug)** haqида xabar berish: "login tugmasი ishlamayapti";
- yangi **imkoniyat** taklif qilish: "qorong'u rejim qo'shaylik";
- **vazifа** qo'yish: "README'ни yangilash kerak";
- **savol** berish yoki muhokama qilish.

Oddiy qilib aytganда, Issue — loyihаning "qiladigan ishlar ro'yxati" va "muammolar daftari" birgalikда.

::: info Nega bu foydali?
Issue'siz jamoада ishlar chat yoki og'izда kelishiladi — va tez unutiladi. Issue esa har bir ish/muammoни **yozib, kuzatиб** boradi: kim mas'ul, qaysи holatда (ochiq/yopiq), qanday muhokama bo'lган. Hech narsa yo'qolmaydi. Yolg'iz ishlаganда ham Issue o'z ishingizни rejalashtirishга yordam beradi.
:::

## Issue ochish

GitHub'да loyiha sahifасида:

1. Yuqoridaги **Issues** bo'limига o'ting.
2. **New issue** (yangi issue) tugмасини bosing.
3. **Sarlavha** (title) yozing — qisqa va aniq: "Login tugmasი bosilганда xato chiqadi".
4. **Tavsif** (description) yozing — batafsil: muammo qanday takrorlanadi, nima kutilgan edi. (Bu yerда Markdown ishlaydi — 22-darsни eslang.)
5. **Submit new issue** bilan yuboring.

Har bir issue'га avtomatik **raqam** beriladi (`#1`, `#2`, ...). Shu raqam orqali keyin unга murojaat qilasiz.

## Issue'ni berkitish (yopish)

Ish bajarilgach yoki muammo hal bo'lgач, issue'ни **yopasiz** (close). Yopilган issue tarixда qoladi, lekin "qilinadiganlar" ro'yxатидан chiqadi. Uни qo'lда yopish mumkin (sahifада **Close** tugмаси), yoki — eng qulayi — **commit orqали avtomatik**.

## Commit bilan bog'lash

Issue'ни commit izоhида **maxsus so'z** bilan eslatsangiz, GitHub ularни bog'laydi. Agar `Closes #3` (yoki `Fixes #3`) deб yozsangiz, o'sha commit `main` ga yetiб borганда GitHub **3-raqamli issue'ни avtomatik yopadi**:

```bash
git commit -m "Login tugmasi tuzatildi. Closes #3"
```

Bu juda qulay — ishни qilиб, commit yozиб, push qilasiz, va tegishlи issue o'zи yopiladi.

::: tip Issue raqamини eslatish
Agar faqat issue'ни **eslatмоqchи** bo'lsangiz (yopmасдан), shunchaki raqамини yozing: "Bu #3 bilan bog'liq". GitHub uни avtomatik havolага aylantiradi. `Closes`/`Fixes` esa aynan **yopадi**. Farqni eslаб qoling: oddiy `#3` — eslatma, `Closes #3` — yopish.
:::

## Qo'shimcha: label va mas'ul

Issue'larга **yorliq** (label) qo'yиб, turlaрга ajratasiz: `bug` (xato), `enhancement` (yangilik), `question` (savol) va h.k. Shuningdek, har issue'га **mas'ul** (assignee) tayinlаш mumkin — "buни kim qiladi". Jamoада bu ishни taqsimlashни osonlaштиradi.

@test
? GitHub Issue nima?
+ Loyihada qilinishi kerak bo'lgan ish yoki hal qilinishi kerak bo'lgan muammo haqidagi yozuv
- Kod fayli
- Commit turi
- Branch nomi
> Issue — loyihaning "qiladigan ishlar" va "muammolar" daftari.

? Issue qaysi maqsadда ishlatilmaydi?
+ Kodni avtomatik yozish uchun
- Xato (bug) haqida xabar berish
- Yangi imkoniyat taklif qilish
- Vazifa qo'yish yoki savol berish
> Issue ish/muammolarни kuzatадi; kodни o'zи yozmaydi.

? Issue'siz jamoада ishlар qanday kuzatiladi, va bu nima bilan xavfli?
+ Og'izда/chatда kelishiladi va tez unutiladi; Issue esa yozиб, kuzатиб boradi
- Issue'siz ham hammasи avtomatik saqlanadi
- Issue faqat bezак uchun
- Issue ishни sekinlaштиradi
> Issue har ish/muammoни yozиб qo'yади — hech narsa yo'qolmaydi.

? Har bir issue'га GitHub nima beradi?
+ Avtomatik raqam (`#1`, `#2`, ...)
- Parol
- Alohida branch
- Yangi repozitoriy
> Shu raqам orqали keyin issue'га murojaat qilinadi.

? Commit izоhида `Closes #3` yozsangiz nima bo'ladi?
+ O'sha commit main'ga yetganда 3-raqamli issue avtomatik yopiladi
- 3 ta fayl o'chiriladi
- 3-commit o'chiriladi
- Hech narsa
> `Closes #3` (yoki `Fixes #3`) tegishlи issue'ни avtomatик yopادi.

? Issue'ни faqat eslатмоqchi bo'lsangiz (yopmасдан), izohда nima yozasiz?
+ Shunchaki raqамини: "#3 bilan bog'liq"
- `Closes #3`
- `Delete #3`
- `Fixes #3`
> Oddiy `#3` — eslatма (havola); `Closes`/`Fixes` esa yopадi.

? Issue'larни turlarга ajratish uchun nimadan foydalaniladi?
+ Yorliq (label) — masalan `bug`, `enhancement`, `question`
- Parol
- Branch
- Commit xeshi
> Label'lар issue turini ko'rsатади; assignee esa mas'ulни belgilaydi.
@end
