---
title: Git'ni o'rnatish
module: Boshlash
goal: Git'ni Windows, Mac va Linux'da o'rnatishni va o'rnatilganini tekshirishni bilish.
---
Git'dan foydalanish uchun avval uni kompyuteringizga o'rnatishingiz kerak. O'rnatish usuli operatsion tizimga qarab farq qiladi. Quyida uch tizim uchun ham ko'rsatamiz — o'zingiznikini tanlang.

Git buyruqlarini **terminal** (buyruqlar oynasi) da yozasiz. Windows'da buning uchun qulay dastur — **Git Bash** (u Git bilan birga o'rnatiladi).

## Windows

Windows'da eng oson yo'l — rasmiy saytdan o'rnatuvchini yuklab olish:

1. [git-scm.com](https://git-scm.com) saytiga kiring.
2. **Download for Windows** tugmasini bosing — o'rnatuvchi fayl yuklanadi.
3. Faylni ishga tushiring va "Next, Next…" bilan o'rnating. Boshlang'ich uchun hamma standart (default) sozlamalarni o'zgartirmasangiz ham bo'ladi.
4. O'rnatilgach, **Git Bash** degan dastur paydo bo'ladi — Git buyruqlarini shu yerda yozasiz.

::: tip Git Bash nima?
Git Bash — Windows uchun maxsus terminal. Unda Git buyruqlari va Linux'dagi kabi oddiy buyruqlar (`ls`, `cd`, `pwd`) ishlaydi. Bu kursdagi barcha buyruqlarni shu oynada yozib mashq qilishingiz mumkin.
:::

## Mac

Mac'da bir necha yo'l bor. Eng oddiylari:

- Terminalni ochib, shunchaki `git --version` deb yozing. Agar Git o'rnatilmagan bo'lsa, Mac uni o'rnatishni taklif qiladi.
- Yoki **Homebrew** (Mac uchun paketlar menejeri) orqali:

```bash
brew install git
```

## Linux

Linux'da Git'ni tizimning paketlar menejeri orqali o'rnatasiz. Distributivingizga qarab buyruq farq qiladi.

Debian / Ubuntu uchun:

```bash
sudo apt install git
```

Fedora uchun:

```bash
sudo dnf install git
```

## O'rnatilganini tekshirish

Qaysi tizimda bo'lsangiz ham, o'rnatishdan keyin terminal (Windows'da Git Bash) ni oching va quyidagini yozing:

```bash
git --version
```

Agar hammasi to'g'ri bo'lsa, Git o'z versiyasini chiqaradi, masalan:

```text
git version 2.43.0
```

Aniq raqam muhim emas — asosiysi shunday qator chiqsa, Git o'rnatilgan va ishlashga tayyor degani.

::: info Buyruq topilmadi degan xato chiqsa
Agar `command not found` yoki shunga o'xshash xato chiqsa, Git o'rnatilmagan yoki terminal uni topa olmayapti. Windows'da bu holatda **Git Bash** oynasini ishlatganingizga ishonch hosil qiling (oddiy `cmd` emas). Kerak bo'lsa, kompyuterni qayta ishga tushirib ko'ring.
:::

## Buyruqlar qanday ko'rinadi

Bu kursda buyruqlar shunday ko'rinishda beriladi:

```bash
git --version
```

`git` so'zi bilan boshlangan qatorni terminalga **o'zingiz yozib**, Enter bosasiz. `#` belgisi bilan boshlangan qatorlar — bu **izoh**, ularni yozish shart emas, ular shunchaki tushuntirish uchun:

```bash
# bu izoh — yozmaysiz
git --version   # bu buyruq — yozasiz
```

::: tip O'zingiz yozib ko'ring
Git'ni o'zingiz ham, odam sifatida, haqiqiy terminalda yozib mashq qilganingizda yaxshiroq o'rganasiz. Brauzerda Git ishlamaydi, shuning uchun bu kursdagi buyruqlarni Git Bash (yoki terminal) da sinab ko'ring.
:::

@test
? Git buyruqlari odatda qayerda yoziladi?
+ Terminalda (Windows'da Git Bash degan oynada)
- Matn muharririning ichida
- Brauzerning manzil satrida
- Excel jadvalida
> Git — buyruq qatori dasturi; buyruqlar terminalda yoziladi.

? Windows'da Git'ni o'rnatishning eng oddiy yo'li qaysi?
+ git-scm.com saytidan o'rnatuvchini yuklab, o'rnatish
- Git faylini qo'lda yozish
- Windows'ni qayta o'rnatish
- Brauzerga kengaytma qo'shish
> Rasmiy sayt (git-scm.com) o'rnatuvchisi Windows uchun eng qulay usul.

? Git o'rnatilganini qaysi buyruq bilan tekshirasiz?
+ `git --version`
- `git check`
- `git test`
- `install git`
> `git --version` o'rnatilgan Git versiyasini chiqaradi.

? `git --version` ishga tushganda nima chiqsa, Git to'g'ri o'rnatilgan deymiz?
+ `git version 2.43.0` kabi versiya raqami chiqsa
- Bo'sh qator chiqsa
- `command not found` chiqsa
- Kompyuter o'chib qolsa
> Versiya raqamining chiqishi Git ishlashga tayyorligini bildiradi.

? Git Bash nima?
+ Windows uchun maxsus terminal, unda Git va Linux kabi buyruqlar ishlaydi
- Git'ning veb-sayti
- Git'ning parol tizimi
- Fayllarni siqadigan dastur
> Git Bash Windows'da Git bilan birga o'rnatiladi va buyruqlar yozish uchun qulay.

? Buyruq bloklarida `#` belgisi bilan boshlangan qator nimani bildiradi?
+ Izoh — u yozilmaydi, faqat tushuntirish uchun
- Majburiy buyruq
- Xato belgisi
- Parol
> `#` dan keyingisi izoh; faqat `git ...` qatorlarini o'zingiz yozasiz.

? Mac'da Homebrew orqali Git'ni qaysi buyruq o'rnatadi?
+ `brew install git`
- `apt install git`
- `git install brew`
- `mac install git`
> Mac'dagi Homebrew paketlar menejeri `brew install git` bilan Git'ni o'rnatadi (Linux'da esa `apt`/`dnf`).
@end
