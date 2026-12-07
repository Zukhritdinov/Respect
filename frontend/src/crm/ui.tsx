// CRM sahifalari uchun umumiy yordamchilar va turlar.
import { api } from "../api";

export const DAYS = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"];
export const daysText = (d: number[]) => d.map((x) => DAYS[x - 1]).join(", ");
export const som = (n: number) => n.toLocaleString("ru-RU").replace(/,/g, " ") + " so'm";
export const send = <T,>(path: string, method: string, body: unknown) => api<T>(path, { method, body: JSON.stringify(body) });
export const today = () => new Date().toISOString().slice(0, 10);

// Brauzerlar "uz-UZ" sana formatini to'liq bilmaydi ("M11 28, Sat") — o'zimiz yozamiz
const OYLAR = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"];
const KUNLAR = ["dushanba", "seshanba", "chorshanba", "payshanba", "juma", "shanba", "yakshanba"];
/** "2026-11-28" → "28-noyabr, shanba" (weekday=false bo'lsa — "28-noyabr") */
export function uzDate(iso: string, weekday = true) {
  const d = new Date(iso.slice(0, 10) + "T00:00:00");
  const s = `${d.getDate()}-${OYLAR[d.getMonth()]}`;
  return weekday ? `${s}, ${KUNLAR[(d.getDay() + 6) % 7]}` : s;
}
/** "2026-11" → "Noyabr 2026" */
export function uzMonth(ym: string) {
  const [y, m] = ym.split("-").map(Number);
  const n = OYLAR[m - 1];
  return `${n[0].toUpperCase()}${n.slice(1)} ${y}`;
}

export const GROUP_STATUS: Record<string, string> = { planned: "Rejada", active: "Faol", finished: "Tugagan", cancelled: "Bekor qilingan" };

export type Course = { id: number; name: string; monthly_price: number; duration_months: number; description: string | null; online_slugs: string[]; is_active: boolean; groups: number };
export type Room = { id: number; name: string; capacity: number; is_active: boolean };
export type Teacher = { id: number; username: string };
export type Group = {
  id: number; name: string; course: { id: number; name: string; monthly_price: number }; teacher: Teacher; room: { id: number; name: string } | null;
  days: number[]; start_time: string; duration_min: number; start_date: string; end_date: string | null; capacity: number; members: number; status: string;
};
export type Student = {
  id: number; full_name: string; phone: string | null; birth_date: string | null; parent_name: string | null; parent_phone: string | null;
  note: string | null; status: string; account: { id: number; username: string } | null; active_groups?: number;
  enrollments?: { id: number; status: string; start_date: string; end_date: string | null; discount_percent: number; discount_amount?: number; group: { id: number; name: string; days: number[]; start_time: string } }[];
};

export function endTime(start: string, minutes: number) {
  const [h, m] = start.split(":").map(Number);
  const t = h * 60 + m + minutes;
  return `${String(Math.floor(t / 60) % 24).padStart(2, "0")}:${String(t % 60).padStart(2, "0")}`;
}

export function Msg({ m }: { m: { ok: boolean; t: string } | null }) {
  if (!m) return null;
  return <p className={m.ok ? "good small" : "err small"} role="status">{m.t}</p>;
}
