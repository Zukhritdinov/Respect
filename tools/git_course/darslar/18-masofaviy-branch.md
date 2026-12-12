---
title: Masofaviy branchlar
module: Vetvlar (branch)
goal: Branchni serverga yuborish, kuzatuv (tracking) branchlari va masofaviy branchni o'chirishni bilish.
---
11-darsда masofaviy repozitoriy (server) bilan ishlashni ko'rgandik. Endi uni branchlar bilan bog'laymiz: lokal branchни serverga qanday yuborish va boshqalarning branchlari bilan qanday ishlash.

## Branchni serverga yuborish

Lokalда yaratilgan branch avval faqat sizning kompyuteringizда bo'ladi. Uni serverga (masalan, GitHub'ga) yuborish uchun `git push` ishlatasiz — branch nomini aytib:

```bash
git push -u origin xususiyat-login
```

Bu yerда:

- `origin` — masofaviy repozitoriy nomi (11-darsni eslang);
- `xususiyat-login` — yubormoqchi bo'lgan branch;
- `-u` — bu branchни serverdagisi bilan **bog'laydi** (keyin qulaylik uchun).

Endi branchingiz serverда ham bor — boshqalar uni ko'ra oladi va ustида ishlay oladi.

## Kuzatuv (tracking) branchlari

`-u` nima qildi? U lokal branchingizни serverdagi mos branch bilan **bog'ladi**. Bunday bog'langan branchни **kuzatuv branchi** (tracking branch) deyiladi.

Bog'langandan keyin ishingiz osonlashadi — branch nomини har safar yozmasangiz ham bo'ladi:

```bash
git push        # -u dan keyin: shunchaki push yetarli
git pull        # serverdagi yangi o'zgarishlarни oladi
```

Git o'zi "bu branch `origin/xususiyat-login` bilan bog'langan" deb biladi va qayerга yuborish/olishни o'zi tushunadi.

::: info origin/branch nima?
Git'да `origin/xususiyat-login` kabi nomlarни ko'rasiz. Bu — serverdagi branchning sizdagi **nusxasi** (so'nggi bilganingiz). Ya'ni "men oxirgi marta serverга qaraганимда, u branch shu holatda edi". `git fetch` yoki `git pull` bu nusxani yangilaydi.
:::

## Boshqaning branchiда ishlash

Kimdir serverга yangi branch yuborgan va siz ustида ishlamoqchisiz? Avval serverdan yangi ma'lumotни olasiz, keyin o'sha branchga o'tasiz:

```bash
git fetch origin                 # serverdagi yangiliklarni olamiz
git switch xususiyat-boshqa      # o'sha branchga o'tamiz
```

Git o'zi serverdagi branchni topib, unга asoslangan lokal branch yaratadi va bog'laydi. Endi odatdagidek ishlab, `git push` bilan yuborasiz.

## Masofaviy branchni o'chirish

Branchдaги ish tugab, u serverда ham kerak bo'lmay qolsa, uni serverdan o'chirishingiz mumkin:

```bash
git push origin --delete xususiyat-login
```

Diqqat: bu **serverdagi** branchни o'chiradi. Lokal branchни alohida o'chirasiz (17-darsни eslang):

```bash
git branch -d xususiyat-login    # lokal branchni o'chirish
```

::: tip Lokal va masofaviy — alohida
Eslab qoling: lokal branch va serverdagi branch — ikki alohida narsa. Lokalда `git branch -d` bilan o'chirish serverдан o'chirmaydi, va aksincha. To'liq tozalash uchun ikkalasини ham o'chirasiz.
:::

## To'liq jamoa oqimi

Branch va server bilan jamoада ishning to'liq aylanmasi:

```bash
git switch -c xususiyat-login        # 1. yangi branch
# ... ishlaymiz, commit qilamiz ...
git push -u origin xususiyat-login   # 2. branchni serverga yuboramiz
# ... (boshqalar ko'rib chiqadi, tasdiqlaydi) ...
git switch main                      # 3. main'ga o'tamiz
git pull                             # 4. serverdagi eng yangi main'ni olamiz
git merge xususiyat-login            # 5. ishni main'ga qo'shamiz
git push                             # 6. yangilangan main'ni yuboramiz
git branch -d xususiyat-login        # 7. lokal branchni tozalaymiz
```

(Keyingi bobда GitHub'да bu oqimни yanada qulayroq — "Pull Request" orqali — qilishni ko'ramiz.)

@test
? Lokalda yaratilgan branchni birinchi marta serverga yuborish uchun qaysi buyruq?
+ `git push -u origin branch-nomi`
- `git branch origin branch-nomi`
- `git pull origin branch-nomi`
- `git remote branch-nomi`
> `git push -u origin <branch>` branchни serverga yuboradi va bog'laydi.

? `git push` dagi `-u` nima qiladi?
+ Lokal branchni serverdagi mos branch bilan bog'laydi (kuzatuv branchi)
- Branchni o'chiradi
- Yangi commit yaratadi
- Faylni yuklaydi
> Bog'langandan keyin shunchaki `git push`/`git pull` yetarli bo'ladi.

? `-u` bilan bog'langandan keyin branchni yangilash uchun nima yozsangiz yetarli?
+ `git push` (branch nomini yozmasdan)
- Har safar `git push -u origin branch-nomi`
- `git remote push`
- `git branch push`
> Bog'langan (tracking) branch uchun Git qayerga yuborishни o'zi biladi.

? `origin/xususiyat-login` nomi nimani bildiradi?
+ Serverdagi branchning sizdagi nusxasi (oxirgi bilganingiz holati)
- Lokal branchingizni
- Yangi commitни
- O'chirilgan branchни
> U `git fetch`/`git pull` bilan yangilanadigan, serverning sizdagi aksi.

? Serverdagi (masofaviy) branchni o'chirish uchun qaysi buyruq?
+ `git push origin --delete branch-nomi`
- `git branch -d branch-nomi`
- `git remote delete branch-nomi`
- `git delete origin branch-nomi`
> `git push origin --delete` serverdagi branchni o'chiradi; `git branch -d` esa lokalni.

? Lokal branch va serverdagi branch haqida qaysi gap to'g'ri?
+ Ular alohida: lokalni o'chirish serverdan o'chirmaydi, va aksincha
- Ular doim bir xil, biri o'chsa ikkinchisi ham o'chadi
- Faqat serverda branch bo'ladi
- Faqat lokalda branch bo'ladi
> To'liq tozalash uchun lokal va masofaviy branchni alohida o'chirasiz.

? Kimdir serverga yuborgan branchda ishlash uchun avval nima qilasiz?
+ `git fetch` bilan yangiliklarni olib, keyin `git switch <branch>` qilasiz
- Darhol `git push` qilasiz
- Loyihani o'chirib qayta clone qilasiz
- Hech narsa, server branchida to'g'ridan ishlab bo'lmaydi
> `git fetch` serverdagini oladi; `git switch` sizга bog'langan lokal branch yaratadi.
@end
