// Vite `?raw` import: fayl mazmunini matn (string) sifatida import qilish uchun tip.
declare module "*?raw" {
  const content: string;
  export default content;
}
