---
title: select, textarea, datalist, fieldset
module: Formalar
goal: Ochiluvchi ro'yxat (select, option, optgroup), ko'p qatorli matn (textarea), takliflar ro'yxati (datalist) va maydonlarni guruhlash (fieldset, legend).
mdn: Web/HTML/Element/select, Web/HTML/Element/textarea, Web/HTML/Element/datalist, Web/HTML/Element/fieldset
---
## select — ochiluvchi ro'yxat

Ko'p variantdan birini tanlash uchun (shahar, kurs, til). Ichida `<option>` lar:

```html
<label for="shahar">Shahar</label>
<select id="shahar" name="shahar">
  <option value="">— tanlang —</option>
  <option value="toshkent">Toshkent</option>
  <option value="samarqand" selected>Samarqand</option>
</select>
```

- `value` — serverga boradigan qiymat (ko'rinadigan matndan farq qilishi mumkin);
- `selected` — oldindan tanlangan variant;
- `multiple` (select'da) — bir nechta tanlash (Ctrl bilan);
- `<optgroup label="...">` — variantlarni guruhlash.

@demo 200
<label>Kurs:
  <select name="kurs">
    <optgroup label="Frontend">
      <option value="html">HTML</option>
      <option value="css" selected>CSS</option>
    </optgroup>
    <optgroup label="Backend">
      <option value="python">Python</option>
      <option value="fastapi">FastAPI</option>
    </optgroup>
  </select>
</label>
@end

::: tip select yoki radio?
2–5 ta variant bo'lsa, radio qulayroq — hammasi birdaniga ko'rinadi. Variantlar ko'p bo'lsa (viloyatlar, davlatlar) — select.
:::

## textarea — ko'p qatorli matn

Izoh, xabar, tavsif uchun. `<input>` dan farqli, u **juft** teg; boshlang'ich matn teglar orasiga yoziladi (`value` atributi yo'q).

```html
<label for="xabar">Xabaringiz</label>
<textarea id="xabar" name="xabar" rows="4" cols="40" maxlength="500"></textarea>
```

`rows` — ko'rinadigan qatorlar soni, `cols` — en (belgilarda), `maxlength` — eng ko'p belgi.

## datalist — takliflar

Oddiy matn maydoniga takliflar ro'yxatini ulaydi: foydalanuvchi ro'yxatdan tanlashi **yoki** o'zi yozishi mumkin. Bog'lash: input'ning `list` atributi = datalist'ning `id` i.

@demo 160
<label>Dasturlash tili:
  <input list="tillar" name="til">
</label>
<datalist id="tillar">
  <option value="JavaScript">
  <option value="Python">
  <option value="Go">
  <option value="Rust">
</datalist>
<p>Maydonni bosing yoki "J" deb yozing.</p>
@end

## fieldset va legend — guruhlash

Bog'liq maydonlarni bitta ramkaga oladi; `<legend>` — guruh nomi. Ayniqsa radio/checkbox guruhlari uchun muhim: ekran o'quvchi har variantdan oldin guruh nomini aytadi.

@demo 200
<fieldset>
  <legend>To'lov usuli</legend>
  <label><input type="radio" name="tolov" value="naqd"> Naqd</label><br>
  <label><input type="radio" name="tolov" value="karta"> Karta</label><br>
  <label><input type="radio" name="tolov" value="click"> Click/Payme</label>
</fieldset>
@end

`<fieldset disabled>` ichidagi barcha maydonlarni birdaniga o'chiradi.

@task Viloyat tanlash
`<select name="viloyat">` yarating, ichida kamida 3 ta `<option>` bo'lsin; "Toshkent" (`value="toshkent"`) oldindan tanlangan bo'lsin.
--- html
<label>Viloyat</label>
--- yechim-html
<label>Viloyat
  <select name="viloyat">
    <option value="andijon">Andijon</option>
    <option value="toshkent" selected>Toshkent</option>
    <option value="xorazm">Xorazm</option>
  </select>
</label>
--- tekshir
select[name="viloyat"] option | @soni | >=3
option[value="toshkent"] | @attr:selected | !yo'q
@end

@task Izoh maydoni
`<textarea>` qo'shing: `name="izoh"`, `rows="5"`, eng ko'pi 300 belgi (`maxlength="300"`).
--- html
<label for="izoh">Izohingiz</label>
--- yechim-html
<label for="izoh">Izohingiz</label>
<textarea id="izoh" name="izoh" rows="5" maxlength="300"></textarea>
--- tekshir
textarea | @attr:name | =izoh
textarea | @attr:rows | =5
textarea | @attr:maxlength | =300
@end

@amaliyot Fikr-mulohaza formasi
Sayt uchun fikr-mulohaza formasini yig'amiz.
--- html
<form action="/fikr" method="post">
</form>
--- qadam
`<fieldset>` qo'shing, uning `<legend>` i: **Baholash**. Ichida bahoni tanlash uchun `<select name="baho">` (kamida 3 variant).
--- tekshir
fieldset legend | @matn | =Baholash
fieldset select[name="baho"] option | @soni | >=3
--- qadam
Fikr yozish uchun `<textarea name="fikr">`.
--- tekshir
textarea[name="fikr"] | @bor | ha
--- qadam
Qaysi kursni o'qiganini so'rovchi maydon: `<input list="kurslar" name="kurs">` va `<datalist id="kurslar">` (kamida 2 option).
--- tekshir
input[name="kurs"] | @attr:list | =kurslar
datalist#kurslar option | @soni | >=2
--- yechim-html
<form action="/fikr" method="post">
  <fieldset>
    <legend>Baholash</legend>
    <select name="baho">
      <option value="5">A'lo</option>
      <option value="4">Yaxshi</option>
      <option value="3">O'rtacha</option>
    </select>
  </fieldset>
  <p><label>Kurs <input list="kurslar" name="kurs"></label></p>
  <datalist id="kurslar">
    <option value="HTML">
    <option value="CSS">
  </datalist>
  <p><label>Fikringiz<br><textarea name="fikr" rows="4"></textarea></label></p>
  <button type="submit">Yuborish</button>
</form>
@end

@test
? Ochiluvchi ro'yxatning variantlari qaysi element?
+ `<option>`
- `<li>`
- `<item>`
- `<choice>`
> `<select>` ichida `<option>` lar.

? `<textarea>` ning boshlang'ich matni qayerga yoziladi?
+ Ochuvchi va yopuvchi teglar orasiga
- `value` atributiga
- `placeholder` ga majburan
- `<label>` ga
> textarea juft teg, `value` atributi yo'q.

? `<input list="x">` qaysi elementga bog'lanadi?
+ `id="x"` bo'lgan `<datalist>` ga
- `name="x"` bo'lgan `<select>` ga
- `<ol id="x">` ga
- `<option value="x">` ga
> list ↔ datalist id.

? Maydonlar guruhining nomi qaysi element?
+ `<legend>`
- `<caption>`
- `<label>`
- `<title>`
> `<fieldset>` ichida birinchi.

? Variantlarni guruhlarga ajratish uchun `<select>` ichida nima ishlatiladi?
+ `<optgroup label="...">`
- `<fieldset>`
- `<group>`
- `<hr>`
> Masalan, Frontend / Backend.
@end
