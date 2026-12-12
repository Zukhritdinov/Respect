---
title: Branch (tarmoq) nima
module: Vetvlar (branch)
goal: Branch tushunchasini, nega kerakligini va HEAD nima ekanini tushunish.
---
Branchlar — Git'ning eng kuchli va eng yoqimli imkoniyati. Aynan shu narsa Git'ni boshqa tizimlardan ajratib turadi. Bu bobni tushunsangiz, Git bilan ishlashni "bilaman" deb ayta olasiz. Shuning uchun shoshilmay o'qing.

## Muammo: bir vaqtda ikki ish

Tasavvur qiling, loyihangiz ishlab turibdi. Siz yangi, katta imkoniyat qo'shmoqchisiz — bu bir necha kun vaqt oladi va yo'l-yo'lakay kod buziladi. Lekin shu orada xo'jayin "saytда shoshilinch xato bor, darhol tuzat" deydi.

Agar hammasi bitta "chiziq"да bo'lsa, yarim qilingan yangi imkoniyatingiz tayyor kodни buzib turgani uchun xatoni toza tuzatolmaysiz. Kerak bo'lgan narsa — **asl, ishlab turgan kodга tegmasdan**, chetда alohida ishlash imkoni.

Branch aynan shuni beradi.

## Branch nima

**Branch** (o'zbekcha "tarmoq" yoki "shox") — bu loyihangizning **alohida ish yo'nalishi**. U sizga asosiy koddan ajralib, o'z o'zgarishlaringizni mustaqil qilish imkonini beradi. Boshqa branchlarga umuman ta'sir qilmaysiz.

Buni daraxt shoxlariga o'xshatish mumkin: asosiy tana bitta (`main`), undan shoxlar (branchlar) chiqadi. Har shoxда alohida ishlaysiz, keyin tayyor bo'lsa, shoxни tanaga qaytarib **birlashtirasiz** (bu — *merge*, keyingi darslarда).

```text
          yangi-imkoniyat branchi
         /
main ---*----*----*
```

::: info main nima?
Har bir Git repozitoriyда kamida bitta branch bo'ladi. Odatda u `main` deb nomlanadi (eski loyihalarда `master` ham uchraydi). Bu — asosiy, "rasmiy" branch: unда doim ishlab turadigan, barqaror kod bo'lishi kerak.
:::

## Nega branch juda yengil va tez

Boshqa ko'p tizimlarда yangi branch yaratish — bu butun loyihani **nusxalash** demakdir (sekin, ko'p joy egallaydi). Git'да esa branch — shunchaki biror commitga **ishora qiluvchi kichik yorliq** (ko'rsatkich), xolos. 

Shuning uchun Git'да:

- branch yaratish — **bir zumda** bo'ladi (go'yoki shunchaki yangi yorliq yopishtirgandek);
- deyarli hech qanday qo'shimcha joy egallamaydi;
- shuning uchun branchlarни bemalol, tez-tez ishlatish mumkin — har kichik ish uchun ham.

Bu Git'ning asosiy ustunliklaridan biri: branchlar shunchalik arzon va tezki, dasturchilar ularни doim ishlatadi.

## HEAD — "siz hozir qayerdasiz"

Yana bir muhim tushuncha — **HEAD**. HEAD — bu "siz hozir **qaysi branchда** turibsiz" degan ko'rsatkich. 

- `main` branchда bo'lsangiz, HEAD `main` ni ko'rsatadi;
- boshqa branchga o'tsangiz, HEAD o'sha branchни ko'rsatadi.

Qaysi branchда ekaningizни bilish uchun `git status` yoki `git branch` yozing — Git sizga joriy branchни aytadi:

```bash
git status
```

```text
On branch main
```

"On branch main" — demak hozir `main` branchдasiz (HEAD `main` ni ko'rsatyapti).

::: tip Hozircha tushunchани eslang
Bu darsда amaliy buyruq kam — bu ataylab. Avval **g'oyани** tushunib oling: branch — alohida ish yo'nalishi, u yengil va tez, HEAD esa hozir qayerda ekaningizни ko'rsatadi. Keyingi darsда branch yaratib, u bilan amalда ishlashni boshlaymiz.
:::

@test
? Branch (tarmoq) nima?
+ Loyihaning alohida ish yo'nalishi — asosiy kodga tegmasdan mustaqil ishlash imkoni
- Loyihadagi eng katta fayl
- Commit izohi
- Masofaviy repozitoriy nomi
> Branch asosiy koddan ajralib, mustaqil o'zgarishlar qilish imkonini beradi.

? Branchlar nimaga kerak?
+ Bir vaqtda, bir-biriga xalaqit bermasdan turli ishlarni qilish uchun
- Fayllarni o'chirish uchun
- Internetni tezlashtirish uchun
- Parollarni saqlash uchun
> Masalan, yangi imkoniyatни alohida branchда qilib, asosiy kodни buzmaysiz.

? Odatda asosiy (barqaror kod turadigan) branch qanday nomlanadi?
+ `main` (eski loyihalarda `master`)
- `origin`
- `head`
- `root`
> `main` — asosiy, "rasmiy" branch; unda ishlab turadigan kod bo'lishi kerak.

? Nega Git'da branch yaratish juda tez va arzon?
+ Chunki branch — shunchaki biror commitga ishora qiluvchi kichik yorliq, butun nusxa emas
- Chunki Git branchlarni internetga yuboradi
- Chunki Git fayllarni o'chiradi
- Chunki branch aslида yaratilmaydi
> Branch — yengil ko'rsatkich; shuning uchun bir zumda yaratiladi va joy egallamaydi.

? HEAD nima?
+ Siz hozir qaysi branchda turganingizni ko'rsatadigan ko'rsatkich
- Faylning birinchi qatori
- Eng katta commit
- Masofaviy repozitoriy
> HEAD "siz hozir qayerdasiz" ni bildiradi; branch almashtirsangiz, u ham o'zgaradi.

? `git status` "On branch main" desa, bu nimani bildiradi?
+ Siz hozir `main` branchida turibsiz (HEAD main ni ko'rsatyapti)
- `main` fayli ochiq
- `main` degan commit bor
- Internetга ulangansiz
> "On branch main" joriy branch main ekanini bildiradi.
@end
