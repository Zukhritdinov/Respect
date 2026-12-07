---
title: Forma tekshiruvi (validatsiya)
module: Formalar
goal: Brauzerning o'rnatilgan tekshiruvidan foydalanish: required, minlength/maxlength, min/max, pattern, type bo'yicha tekshiruv; :valid va :invalid holatlari; autocomplete.
mdn: Learn_web_development/Extensions/Forms/Form_validation, Web/HTML/Attributes/required, Web/HTML/Attributes/pattern, Web/HTML/Attributes/autocomplete
---
Foydalanuvchi xato qilishi tabiiy: emailni yarim yozadi, majburiy maydonni o'tkazib yuboradi. Brauzer formani yuborishdan **oldin** ko'p narsani o'zi tekshira oladi — JavaScript yozmasdan.

::: warn Server ham tekshirishi shart
Brauzerdagi tekshiruv — foydalanuvchiga qulaylik uchun. Uni chetlab o'tish oson, shuning uchun server ma'lumotni **har doim** qayta tekshiradi.
:::

## Tekshiruv atributlari

| Atribut | Qaysi maydonga | Ma'nosi |
|---|---|---|
| `required` | hammasi | to'ldirish majburiy |
| `minlength`, `maxlength` | matnli | belgilar soni chegarasi |
| `min`, `max` | number, range, date | qiymat chegarasi |
| `step` | number, range | qadam (masalan, `0.01`) |
| `pattern` | matnli | qiymat mos kelishi kerak bo'lgan andoza (regex) |
| `type="email"` / `url` | | format avtomatik tekshiriladi |

@demo 260
<form>
  <p><label>Ism (majburiy, 2+ harf): <input name="ism" required minlength="2"></label></p>
  <p><label>Yosh (7–99): <input type="number" name="yosh" min="7" max="99"></label></p>
  <p><label>Email: <input type="email" name="email" required></label></p>
  <p><label>Pasport (AA1234567): <input name="pasport" pattern="[A-Z]{2}[0-9]{7}" title="2 ta katta harf va 7 ta raqam"></label></p>
  <button>Yuborish</button>
</form>
@end

Maydonlarni bo'sh yoki xato to'ldirib "Yuborish" ni bosing — brauzer xato maydonni ko'rsatib, xabar chiqaradi.

## pattern

`pattern` — muntazam ifoda (regex). Butun qiymat andozaga to'liq mos kelishi kerak. Andoza tushunarsiz bo'lsa, `title` ga talabni oddiy so'z bilan yozing — brauzer uni xato xabariga qo'shadi.

| Andoza | Ma'nosi |
|---|---|
| `[0-9]{9}` | aynan 9 ta raqam |
| `[A-Za-z]+` | faqat lotin harflari |
| `\+998[0-9]{9}` | +998 va 9 ta raqam |

## :valid va :invalid

CSS da maydonning holatini ushlash mumkin: `input:invalid` — hozir xato, `input:valid` — to'g'ri. `:user-invalid` esa foydalanuvchi maydonga tegib, xato qoldirgandagina ishlaydi (sahifa ochilishi bilan qizarib turmaydi).

@demo 170
<p><label>Telefon (9 raqam): <input name="tel" pattern="[0-9]{9}" required></label></p>
<p>Yozishni boshlang: chegara rangi o'zgaradi.</p>
--- css
input:invalid { border: 2px solid #dc2626; }
input:valid { border: 2px solid #16a34a; }
@end

## novalidate

`<form novalidate>` — brauzer tekshiruvini o'chiradi (masalan, tekshiruvni to'liq JavaScript qilsa).

## autocomplete

`autocomplete` brauzerga maydon nima ekanini aytadi, u avval saqlangan ma'lumotni taklif qiladi: `name`, `email`, `tel`, `street-address`, `new-password`, `current-password`, `one-time-code`. Shaxsiy bo'lmagan maydonlarda `autocomplete="off"`.

@task Majburiy maydonlar
Ikkala maydonni ham majburiy qiling (`required`), parol kamida 8 belgi bo'lsin (`minlength="8"`).
--- html
<form>
  <label>Login <input name="login"></label>
  <label>Parol <input type="password" name="parol"></label>
  <button>Kirish</button>
</form>
--- yechim-html
<form>
  <label>Login <input name="login" required></label>
  <label>Parol <input type="password" name="parol" required minlength="8"></label>
  <button>Kirish</button>
</form>
--- tekshir
input[name="login"] | @attr:required | !yo'q
input[name="parol"] | @attr:required | !yo'q
input[name="parol"] | @attr:minlength | =8
@end

@task Telefon andozasi
Telefon maydoniga andoza bering: `+998` va undan keyin 9 ta raqam — `pattern="\+998[0-9]{9}"`. `title` ga talabni yozing.
--- html
<label>Telefon <input type="tel" name="tel"></label>
--- yechim-html
<label>Telefon <input type="tel" name="tel" pattern="\+998[0-9]{9}" title="+998 va 9 ta raqam, masalan +998901234567"></label>
--- tekshir
input[name="tel"] | @attr:pattern | =\+998[0-9]{9}
input[name="tel"] | @attr:title | !yo'q
@end

@amaliyot Ro'yxatdan o'tish
To'liq tekshiruvli ro'yxatdan o'tish formasini yasaymiz.
--- html
<form>
  <p><label>Ism <input name="ism"></label></p>
  <p><label>Email <input name="email"></label></p>
  <p><label>Yosh <input name="yosh"></label></p>
  <button>Ro'yxatdan o'tish</button>
</form>
--- css
input:invalid { border-color: #dc2626; }
--- qadam
Ism majburiy va kamida 2 belgi bo'lsin.
--- tekshir
input[name="ism"] | @attr:required | !yo'q
input[name="ism"] | @attr:minlength | =2
--- qadam
Email maydoni `type="email"` va majburiy bo'lsin, `autocomplete="email"` qo'shing.
--- tekshir
input[name="email"] | @attr:type | =email
input[name="email"] | @attr:required | !yo'q
input[name="email"] | @attr:autocomplete | =email
--- qadam
Yosh maydoni son bo'lsin, 14 dan 100 gacha.
--- tekshir
input[name="yosh"] | @attr:type | =number
input[name="yosh"] | @attr:min | =14
input[name="yosh"] | @attr:max | =100
--- yechim-html
<form>
  <p><label>Ism <input name="ism" required minlength="2"></label></p>
  <p><label>Email <input type="email" name="email" required autocomplete="email"></label></p>
  <p><label>Yosh <input type="number" name="yosh" min="14" max="100"></label></p>
  <button>Ro'yxatdan o'tish</button>
</form>
@end

@test
? Maydonni majburiy qiladigan atribut?
+ `required`
- `needed`
- `must`
- `validate`
> Bo'sh bo'lsa, forma yuborilmaydi.

? Brauzerdagi tekshiruv bo'lsa, serverda tekshirish shartmi?
+ Ha, doim — brauzer tekshiruvini chetlab o'tish oson
- Yo'q, brauzer yetarli
- Faqat parol uchun
- Faqat get so'rovlarda
> Brauzerdagi tekshiruv — faqat qulaylik.

? `pattern` atributiga nima yoziladi?
+ Muntazam ifoda (regex) andozasi
- Xato xabari matni
- Maydon rangi
- Maksimal uzunlik
> Qiymat andozaga to'liq mos kelishi kerak.

? Son maydonida eng kichik qiymat qaysi atribut bilan?
+ `min`
- `minlength`
- `low`
- `start`
> minlength — belgilar soni uchun.

? Brauzer tekshiruvini butun formada o'chirish?
+ `<form novalidate>`
- `<form validate="off">`
- `<form required="false">`
- Iloji yo'q
> Masalan, tekshiruvni JavaScript qilganda.
@end
