---
title: Teglar va taxalluslar
module: Git asoslari
goal: Muhim commitlarni teg (tag) bilan belgilashni va uzun buyruqlarга qisqa taxallus (alias) berishni bilish.
---
Bu bob oxirida yana ikkita foydali vositani ko'ramiz: **teglar** (muhim nuqtalarni belgilash) va **taxalluslar** (buyruqlarни qisqartirish). Ularsiz ham ishlayverasiz, lekin ular ishni ancha qulaylashtiradi.

## Teglar (tag) — muhim nuqtalarni belgilash

**Teg** — bu biror muhim commitga qo'yiladigan **nom belgisi**. Ko'pincha u dasturning **versiyasi** (relizi) ni belgilash uchun ishlatiladi: `v1.0`, `v2.3` va hokazo. Shunda keyinchalik "dasturning 1.0 versiyasi qaysi commit edi?" degan savolga oson javob topasiz.

**Teglar ro'yxatini ko'rish:**

```bash
git tag
```

**Yangi teg yaratish.** Odatda izohli (annotated) teg ishlatiladi — u kim, qachon va nega teg qo'yganini ham saqlaydi:

```bash
git tag -a v1.0 -m "Birinchi barqaror versiya"
```

Bu yerda:

- `-a` — izohli (annotated) teg;
- `v1.0` — teg nomi;
- `-m` — teg izohi.

::: info Ikki xil teg
Ikki turdagi teg bor: **izohli** (`-a`, kim/qachon/nega ma'lumotini saqlaydi — relizlar uchun shu tavsiya etiladi) va **yengil** (shunchaki nom, qo'shimcha ma'lumotsiz). Amalda deyarli doim izohli teg (`-a`) ishlatiladi.
:::

**Teglar odatda avtomatik yuborilmaydi.** `git push` teglarни o'zi bilan olib ketmaydi — ularни alohida yuborish kerak:

```bash
git push origin v1.0        # bitta tegni yuborish
git push origin --tags      # hamma teglarni yuborish
```

## Taxalluslar (alias) — buyruqlarni qisqartirish

Ba'zi buyruqlarни tez-tez yozasiz va ular uzun bo'lishi mumkin. **Taxallus** (alias) — bu uzun buyruqqa beradigan qisqa nom. Masalan, `git status` o'rniga `git st` yozishni xohlasangiz:

```bash
git config --global alias.st status
```

Endi `git st` — aynan `git status` bilan bir xil ishlaydi. Yana bir nechta mashhur taxalluslar:

```bash
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.last "log -1"
```

Endi `git co`, `git br`, `git ci`, `git last` ishlaydi. (`checkout` va `branch` ni keyingi bobda o'rganamiz.)

::: tip Taxalluslar — shaxsiy qulaylik
Taxalluslar `--global` sozlama bo'lgani uchun butun kompyuteringizда ishlaydi. Ular faqat sizning qulayligingiz uchun — jamoadagi boshqalar sizning taxalluslaringizни ko'rmaydi. O'zingizga qulay qisqartmalarни o'ylab toping.
:::

## Bob yakuni

Tabriklaymiz — Git asoslarini o'rgandingiz! Endi siz:

- repozitoriy ocha olasiz (`init`, `clone`);
- o'zgarishlarni saqlay olasiz (`status`, `add`, `commit`);
- keraksiz fayllarни e'tiborsiz qoldira olasiz (`.gitignore`) va farqlarни ko'ra olasiz (`diff`);
- fayllarni o'chira/ko'chira olasiz (`rm`, `mv`);
- tarixни ko'ra olasiz (`log`);
- xatolarni ortga qaytara olasiz (`restore`, `--amend`);
- server bilan ishlay olasiz (`remote`, `push`, `pull`);
- muhim nuqtalarни belgilay olasiz (`tag`) va buyruqlarни qisqartira olasiz (`alias`).

Keyingi bobda Git'ning eng kuchli imkoniyati — **branchlar (tarmoqlar)** bilan tanishamiz: parallel ishlash va o'zgarishlarni birlashtirish.

@test
? Teg (tag) nima uchun ishlatiladi?
+ Muhim commitni (masalan, dastur versiyasini) nom bilan belgilash uchun
- Faylni o'chirish uchun
- Commit izohini yozish uchun
- Branch yaratish uchun
> Teg ko'pincha reliz versiyasini (`v1.0` kabi) belgilaydi.

? Teglar ro'yxatini ko'rish uchun qaysi buyruq?
+ `git tag`
- `git tags --list`
- `git log --tags`
- `git show tag`
> `git tag` (argumentsiz) mavjud teglar ro'yxatini chiqaradi.

? Izohli (annotated) teg yaratish uchun qaysi buyruq?
+ `git tag -a v1.0 -m "Izoh"`
- `git tag v1.0`
- `git commit -t v1.0`
- `git push v1.0`
> `-a` izohli teg yaratadi (kim/qachon/nega saqlanadi); `-m` izoh matni.

? `git push` teglar bilan nima qiladi?
+ Teglarni avtomatik yubormaydi — ularni alohida yuborish kerak (`--tags` yoki teg nomi bilan)
- Hamma teglarni avtomatik yuboradi
- Teglarni o'chiradi
- Teglarni yaratadi
> Teglar odatda `git push origin --tags` yoki `git push origin <teg>` bilan alohida yuboriladi.

? Taxallus (alias) nima?
+ Uzun buyruqqa beriladigan qisqa nom
- Yangi branch
- Masofaviy repozitoriy
- Commit turi
> Masalan, `git st` ni `git status` ga taxallus qilish mumkin.

? `git status` ni `git st` qilib qisqartirish uchun qaysi buyruq?
+ `git config --global alias.st status`
- `git alias st status`
- `git st = status`
- `git shortcut st status`
> Taxalluslar `git config --global alias.<nom> <buyruq>` bilan yaratiladi.

? Taxalluslar haqida qaysi gap to'g'ri?
+ Ular `--global` sozlama — faqat sizning kompyuteringizda ishlaydi, jamoa ko'rmaydi
- Ular hamma jamoaга avtomatik tarqaladi
- Ular commit bilan yuboriladi
- Ular loyihani sekinlashtiradi
> Taxalluslar shaxsiy qulaylik uchun; boshqalar ularni ko'rmaydi.
@end
