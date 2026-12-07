// Darslik fayllarini (manba/js/*.js) o'qib, darslar ro'yxatini JSON qilib chiqaradi
// va har bir JavaScript bo'lagining sintaksisini tekshiradi (ishga tushirmasdan).
//   node tools/js_beginner/dump.cjs > dars.json
const fs = require("fs");
const vm = require("vm");
const path = require("path");

const dir = path.join(__dirname, "manba", "js");
const ctx = { LESSONS: [], window: {} };
ctx.window.LESSONS = ctx.LESSONS;
vm.createContext(ctx);
// fayllar tartibi darslikning o'z ro'yxatidan (files.js)
const order = [...fs.readFileSync(path.join(dir, "files.js"), "utf8").matchAll(/'([\w-]+\.js)'/g)].map((m) => m[1]);
for (const f of order) vm.runInContext(fs.readFileSync(path.join(dir, f), "utf8"), ctx, { filename: f });

const errors = [];
function check(where, code) {
  if (!code || !code.trim()) return;
  try {
    new vm.Script(code, { filename: where });
  } catch (e) {
    if (/\b(import|export)\b/.test(code)) return; // modul kodi — oddiy skript sifatida tekshirib bo'lmaydi
    errors.push(`${where}: ${e.message}`);
  }
}
function scripts(html) {
  return [...(html || "").matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi)].map((m) => m[1]);
}
const lessons = ctx.LESSONS.slice().sort((a, b) => a.n - b.n);
for (const l of lessons) {
  (l.examples || []).forEach((e, i) => {
    check(`${l.n}-dars ${i + 1}-misol`, e.js);
    scripts(e.html).forEach((s, j) => check(`${l.n}-dars ${i + 1}-misol html<script>${j + 1}`, s));
  });
  (l.tasks || []).forEach((t, i) => {
    check(`${l.n}-dars ${i + 1}-mashq yechimi`, t.js);
    scripts(t.html).forEach((s, j) => check(`${l.n}-dars ${i + 1}-mashq html<script>${j + 1}`, s));
    if (t.given) check(`${l.n}-dars ${i + 1}-mashq berilgan kod`, t.given.js);
  });
}
process.stdout.write(JSON.stringify({ lessons, errors }));
