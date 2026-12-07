import { Link, useOutletContext } from "react-router-dom";
import type { CrmMe } from "./CrmLayout";
import { DONE_PHASE, MENU } from "./menu";
import { TodayLessons } from "./TodayLessons";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { som } from "./ui";

function MoneySummary() {
  const { data } = useQuery({ queryKey: ["crm-fin-summary"], queryFn: () => api<{ today: number; month: number; debt_total: number; debtors: number }>("/crm/finance/summary") });
  if (!data) return null;
  return (
    <dl className="crm-facts money">
      <div><dt>Bugungi tushum</dt><dd>{som(data.today)}</dd></div>
      <div><dt>Shu oy tushumi</dt><dd>{som(data.month)}</dd></div>
      <div><dt>Jami qarz ({data.debtors} o'quvchi)</dt><dd className={data.debt_total ? "err" : ""}>{som(data.debt_total)}</dd></div>
    </dl>
  );
}

const ABOUT: Record<string, string> = {
  "/crm/arizalar": "Saytdan va qo'ng'iroqdan tushgan arizalar",
  "/crm/rollar": "Xodimlarga rol berish: menejer, o'qituvchi…",
  "/crm/jurnal": "Kim, qachon, nimani o'zgartirgani",
  "/crm/oquvchilar": "Profil ochish, sayt akkauntini bog'lash",
  "/crm/guruhlar": "Jadval, o'qituvchi, xona, a'zolar",
  "/crm/kurslar": "Kurslar narxi va xonalar",
  "/crm/davomat": "Davomat, baholar va oylik jurnal",
  "/crm/tolovlar": "To'lov qabul qilish va kassa",
  "/crm/qarzdorlar": "Kim qancha qarz",
};

export default function CrmHome() {
  const me = useOutletContext<CrmMe>();
  const mine = MENU.filter((m) => me.permissions.includes(m.perm) && m.to !== "/crm");
  const ready = mine.filter((m) => m.phase <= DONE_PHASE);
  const later = mine.filter((m) => m.phase > DONE_PHASE).sort((a, b) => a.phase - b.phase);
  return (
    <>
      <p className="crm-eyebrow">CRM · bosh panel</p>
      <h1>Xush kelibsiz, {me.user.username}</h1>
      <p className="muted">Rollaringiz: {me.roles.map((r) => <span key={r} className="pill">{me.role_names[r]}</span>)}</p>

      {me.permissions.includes("debts.view") && <MoneySummary />}
      <TodayLessons />

      <h2 className="sec">Bo'limlar</h2>
      <div className="crm-cards">
        {ready.map((m) => (
          <Link key={m.to} to={m.to} className="crm-card">
            <b>{m.label}</b>
            <span className="muted">{ABOUT[m.to]}</span>
          </Link>
        ))}
      </div>

      {later.length > 0 && (
        <>
          <h2 className="sec">Tez orada</h2>
          <ul className="crm-later">
            {later.map((m) => <li key={m.to}><span>{m.label}</span><span className="pill soon">{m.phase}-bosqich</span></li>)}
          </ul>
        </>
      )}
    </>
  );
}
