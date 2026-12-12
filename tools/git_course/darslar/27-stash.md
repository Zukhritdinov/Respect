---
title: Stash — ishni vaqtincha yashirish
module: Foydali vositalar
goal: Tugatilmagan ishni vaqtincha chetga olib qo'yish (git stash) va keyin qaytarishni bilish.
---
Oxirgi bobga xush kelibsiz! Endi kundalik ishni osonlashtiradigan bir nechta foydali "nayrang" vositani ko'ramiz. Birinchisi — **stash** (zaxira).

## Muammo: ish yarim, lekin boshqa narsa kerak

Tasavvur qiling: bir branchда ishlayapsiz, kod yarim holatда (hali commit qilгудek emas). Shu payt tezda boshqa branchга o'тиб, boshqa narsа qilишингиз kerak bo'либ qoldi. 

14-дарсни eslang: branch almaшتиришдан oldin o'zгаришларни commit qilиб qo'ygan ma'qul edi. Lekin hozир yarim ishни commit qilгингиз kelмаяпти ("yarim ishни tarixга yozмайман"). Nima qilиш kerak?

Yechим: **stash** — yarim ishни vaqtинча **chetга olиб qo'yиш**.

## git stash — ishni yashirish

`git stash` joriy (commit qilинмаган) o'zгаришларингизни oladi va **zaxира**га yashirади. Ishchi papkангиз esа **toza** (oxirги commit holатига qайтган) bo'либ qoladi:

```bash
git stash
```

Shundан keyin bemalol branch almaштирасиз yoki boshqa ish qilasiz. O'zгаришларингиз yo'qolмади — ular zaxирада xavfsiz turibди.

## Yashiringan ishni qaytarish

Ishингизни qaytarиб olиш uchun:

```bash
git stash pop
```

`pop` eng oxirги yashiringan o'zгаришни qayтариб, ishchi papkангизга joylаштиради — va zaxирадан olиб tashlайди. Endi aynan qolган joyингиздан davom etasiz.

::: info stash qanday ishlaydi?
`git stash` o'zгаришларингизни maxsus "cho'нтаk"ga soladi:
- `git stash` — o'zгаришларни yashiradi, papkани tozalайди;
- `git stash pop` — oxirги yashiringanни qaytaradi va cho'нтаkдан oladi.

Go'yoki ishингизни bir chetга surиб qo'yиб, keyin yana olиб kelgandek.
:::

## Bir nechta stash va ro'yxat

Bir necha marta stash qilган bo'lsangiz, hammasини ro'yxat qilиб ko'риш:

```bash
git stash list
```

Natija shunday ko'рiнади:

```text
stash@{0}: WIP on main: ...
stash@{1}: WIP on login: ...
```

`stash@{0}` — eng oxirги. Qayтаришда `git stash pop` oxirgисини oladi.

::: tip Qachon stash ishlatiladi?
Stash juда qulай:
- shoshilinch boshqa ishга o'tиш kerak bo'либ, yarim ishни saqlama qolдirmоqchi bo'lsangiz;
- `git pull` qilмоqchисиз, lekin lokaл o'zгаришларингиз xalaqit berаyaпти;
- biror narsани tezда sinаb ko'рмоqchисиз, keyin asl holатга qayтмоqchисиз.

Qisqаси: "buni hozир saqlаmaйман, lekin yo'qотмоqchи ham emasman" deган har holатда.
:::

## git stash drop va clear

Yashiringan ishни qaytarмасдан o'chирмоqchи bo'lsangiz (kerak emas):

```bash
git stash drop        # oxirgi stash'ni o'chirish
git stash clear       # hamma stash'larni o'chirish
```

::: warn clear hammasini o'chiradi
`git stash clear` barcha yashiringan o'zгаришларни butunlай o'chиrади — ularни qaytарib bo'lмайди. Faqat "bularning hammasи menга kerak emas" deб aniq bilганингизда ishlатинг.
:::

@test
? `git stash` nima qiladi?
+ Commit qilinmagan o'zgarishlarni vaqtincha zaxiraga yashiradi, papkani tozalaydi
- O'zgarishlarni butunlay o'chiradi
- Yangi branch yaratadi
- Commit qiladi
> Stash yarim ishni chetga olib qo'yadi; papka oxirgi commit holatiga qaytadi.

? `git stash` dan keyin yarim ishingizга nima bo'ladi?
+ Zaxirada xavfsiz turadi — yo'qolmaydi
- Butunlay o'chadi
- Avtomatik commit bo'ladi
- GitHub'ga yuboriladi
> O'zgarishlar yashirin "cho'ntak"da saqlanadi; keyin qaytarib olasiz.

? Yashiringan ishni qaytarib olish uchun qaysi buyruq?
+ `git stash pop`
- `git stash save`
- `git stash list`
- `git commit`
> `git stash pop` oxirgi yashiringan o'zgarishni qaytaradi va zaxiradan oladi.

? Stash qaysi holatда eng foydali?
+ Yarim ishni saqlab, shoshilinch boshqa ishга o'tish kerak bo'lганда
- Loyihani o'chirishда
- Internetni tezlaштиришда
- Faqat yangi fayl qo'шишда
> "Hozir commit qilмайман, lekin yo'qотмайман ham" degan holatда stash ishlatiladi.

? Barcha yashiringan stash'larни ro'yxat qilib ko'rish uchun qaysi buyruq?
+ `git stash list`
- `git stash show all`
- `git stash pop`
- `git log --stash`
> `git stash list` zaxiradаги hamма stash'larни (`stash@{0}`, `{1}`...) ko'rsatadi.

? `git stash pop` ro'yxatдаги qaysi stash'ni qaytaradi?
+ Eng oxirgisini (`stash@{0}`)
- Eng birinchisini
- Barchasini birdan
- Hech qaysisini
> `pop` oxirgi yashiringanни oladi va zaxiradan olib tashlaydi.

? `git stash clear` nima qiladi?
+ Barcha yashiringan o'zgarishlarni butunlay o'chiradi (qaytarib bo'lmaydi)
- Bitta stash'ni qaytaradi
- Yangi stash yaratadi
- Papkani tozalaydi, stash'ni saqlaydi
> `clear` hammasини o'chiradi; faqat kerak emasligiga ishonганда ishlating.
@end
