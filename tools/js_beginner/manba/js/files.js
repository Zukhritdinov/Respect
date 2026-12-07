/* Dars fayllari ro'yxati. Yangi fayl qo'shilsa, shu yerga yoziladi.
   document.write sahifa yuklanayotganda skriptlarni tartib bilan ulaydi
   (file:// orqali ochilganda ham ishlaydi). */
[
  'lessons-1.js', 'lessons-2.js', 'lessons-3.js', 'lessons-4.js', 'lessons-5.js',
  's-basis-1.js', 's-basis-2.js', 's-arrays-objects.js', 's-conditions.js', 's-loops.js', 's-multi-inbuilt.js', 's-functions-1.js', 's-functions-2.js', 's-enum-spread-destr.js', 's-time.js', 's-dom-1.js', 's-dom-2.js', 's-dom-3.js', 's-dom-4.js', 's-dom-5.js'
].forEach(function (f) {
  document.write('<script src="js/' + f + '"><\/script>');
});
