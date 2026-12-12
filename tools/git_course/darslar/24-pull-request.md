---
title: Pull Request — hamkorlikning yuragi
module: GitHub va hamkorlik
goal: Pull Request nima ekanini, uni qanday ochishni va kod ko'rigi (review) jarayonini tushunish.
---
Bu — GitHub'ning eng muhim darsi. **Pull Request** (qisqacha **PR**) — jamoада professional ishlaшning asosiy usuli. 3-bobда branchlarни o'rgangandik; Pull Request esa ularни GitHub'да hamkorlikка bog'laydi.

## Muammo: to'g'ridan-to'g'ri main'ga yuborish yomon

Tasavvur qiling, jamoада har kim o'z ishини to'g'ridan-to'g'ri `main` ga push qiladi. Nима bo'ladi?

- hech kim o'zgarishни **ko'rib chiqмайди** — xato kod darhol `main` ga tushadi;
- ikki kishi bir vaqtда push qilса, chalkashlik;
- "buні kim, nega o'zgartirди?" degan savolга javob yo'q.

Yechим: har kim o'z ishини **alohida branchда** qiladi (17-dars, topic branch), keyin uni **Pull Request** orqали `main` ga qo'shишні **so'raйди**. Boshqalar ko'рiб chiqиб, tasdiqlаса — keyin qo'shiladi.

## Pull Request nima

**Pull Request** — bu "men o'z branchimдaги o'zgarishlarни `main` ga qo'shишні **taklif qilaman**, iltimos ko'рiб chiqinг" degan **so'rov**. 

U shunchaki kodни qo'shиб qo'ymайди — avval:

- o'zgarishlar **ko'рсатilади** (nima o'zgardi — diff);
- jamoадошlаринг uni **o'qийди, muhokama qiladi**, izоh qoldiradi;
- hammasи joyiда bo'lса, kimdir uni **tasdiqlаб**, `main` ga qo'shади (merge).

Ya'ni PR — o'zgarишні `main` ga **qo'шишдан oldinги "ko'рik va muhokama" bosqichи**.

::: info Nega PR shunchalik muhim?
PR professional jamoаларнинг yuragidir. U:
- kodни **sifatли** saqlайди (har o'zgариш ko'риладi);
- **muhokama** joyiні beradi ("bu yerні boshqача qilсак-чи?");
- **tarix** qoldiradi (nima, nega, kim tasdiqlаgани yoziб qolади);
- yangi a'zоларга **o'рганиш** imkonини beradi.

Deyarли barcha jiddiy loyihалар PR orqали ishlaйди.
:::

## Pull Request qanday ochiladi

To'liq jarayon (3-bobдaги branch bilimiмизни ishlатиб):

```bash
git switch -c xususiyat-login        # 1. ish uchun yangi branch
# ... ishlaймиз, commit qilaмиз ...
git push -u origin xususiyat-login   # 2. branchni GitHub'ga yuboramiz
```

Keyin GitHub'да:

3. GitHub sahifасига kirsangiz, u odatda "**Compare & pull request**" tugмасини ko'рсатади — bosasiz.
4. PR'ga **sarlavha** va **tavsif** yozasiz (nима qilдingiz, nega). Markdown ishlaйди.
5. **Create pull request** tugмасini bosasiz.

Tamоm — PR ochilди. Endi u jamoага ko'рiнади.

## Kod ko'рiги (review)

PR ochilгач, jamoадошlаринг uni ko'рiб chiqади:

- **izоh** qoldirади — hatто aniq kod qatoriga ("bu yerда xato bor");
- **o'zgartiriш so'раши** mumkin ("buні tузат, keyin tasdiqлайman");
- yoki **tasdiqлайди** (approve).

Siz ularning izоhларига javoben branchингизда yana commit qilиб, push qilсangiz — PR **avtomatик yangilаnади** (yangi PR ochиш shart emas). Shunday qilиб, muhokama va tузатиш davom etади, toki hamма rozi bo'лгунча.

## Merge — yakun

Hamма rozi bo'лгач, PR **merge** qilиnади (odatda GitHub sahifасидаги yashил **Merge pull request** tugмаси bilan). Shunда branchдaги ish `main` ga qo'шилади. Keyin branchни o'chiриб tozалайсиз.

::: tip Issue bilan bog'lаш
24-дарс va 23-дарсни birlaштиринг: PR tavsифида `Closes #3` yozsangiz (23-дарс), PR merge bo'лганда tegishlи issue ham avtomatик yopiladi. Ya'ni: issue ochilди → branchда ishlanди → PR orqали ko'рiб chiqilди → merge → issue yopilди. Mana shу — to'liq professional aylanма.
:::

@test
? Pull Request (PR) nima?
+ O'z branchdagi o'zgarishlarni main'ga qo'shishni taklif qiluvchi so'rov (ko'rib chiqish uchun)
- Kodni avtomatik o'chiruvchi buyruq
- Yangi repozitoriy
- Commit turi
> PR — o'zgarishni main'ga qo'shishdan oldingi ko'rik va muhokama so'rovi.

? To'g'ridan-to'g'ri `main` ga push qilish jamoада nega yomon?
+ Hech kim o'zgarishni ko'rib chiqmaydi — xato kod darhol main'ga tushadi
- Push juda sekin bo'ladi
- GitHub buni taqiqlaydi
- Internet o'chadi
> PR har o'zgarishning ko'rib chiqilishini ta'minlaydi; to'g'ridan push buni yo'qotadi.

? PR ochishдан oldin branch bilan nima qilinadi?
+ Branch GitHub'ga push qilinadi (`git push -u origin branch`)
- Branch o'chiriladi
- Branch main'ga aylantiriladi
- Hech narsa
> Avval branch serverga yuboriladi, keyin undan PR ochiladi.

? Kod ko'рiги (review) davomida jamoадош nima qila oladi?
+ Izoh qoldirish, o'zgartirish so'rash yoki tasdiqlash (approve)
- Faqat kodни o'chirish
- Faqat branchни yaratish
- Hech narsa
> Review — PR'ni o'qib, muhokama qilib, tasdiqlash jarayoni.

? PR ochilgandan keyin review izohlarига javoban branchингизда yana commit qilib push qilsangiz?
+ PR avtomatik yangilanadi (yangi PR ochish shart emas)
- Yangi PR ochish kerak
- PR o'chiriladi
- Hech narsa o'zgarmaydi
> Branchga qo'shilgan har yangi commit mavjud PR'ни yangilaydi.

? PR qachon `main` ga qo'shiladi (merge bo'ladi)?
+ Hamма rozi bo'lgach (odatda "Merge pull request" tugmasi bilan)
- Darhol, ochilган zahoti
- Hech qachon
- Faqat bir hafta o'tgach
> Review tugab, tasdiqlangandan keyin PR merge qilinadi.

? PR tavsифида `Closes #3` yozsangiz, PR merge bo'лганда nima bo'ladi?
+ 3-raqamli issue ham avtomatik yopiladi
- 3 ta branch o'chiriladi
- PR o'chiriladi
- Hech narsa
> Issue va PR bog'lanadi: merge → tegishli issue avtomatik yopiladi.
@end
