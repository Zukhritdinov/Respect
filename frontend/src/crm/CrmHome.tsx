import { Link, useOutletContext } from "react-router-dom";
import type { CrmMe } from "./CrmLayout";
import { DONE_PHASE, MENU } from "./menu";
import { TodayLessons } from "./TodayLessons";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { som, uzMonth } from "./ui";
import { AreaChart, Gauge, StatCard, somShort } from "./charts";

function MoneySummary() {
  const { data } = useQuery({ queryKey: ["crm-fin-summary"], queryFn: () => api<{ today: number; month: number; debt_total: number; debtors: number }>("/crm/finance/summary") });
  if (!data) return null;
  return (
    <div className="kpi-row">
      <StatCard tone="green" label="Shu oy tushumi" value={som(data.month)} />
      <StatCard tone="plain" label="Bugungi tushum" value={som(data.today)} />
      <StatCard tone="coral" label={`Jami qarz · ${data.debtors} o'quvchi`} value={som(data.debt_total)}
        hint={data.debt_total ? "to'lanmagan" : "qarzdor yo'q"} />
    </div>
  );
}

// Direktor uchun bosh paneldagi qisqa grafiklar (reports.view)
function Overview() {
  type Rep = { revenue_by_month: { month: string; amount: number }[]; attendance: { total: number; percent: number | null } };
  const { data } = useQuery({ queryKey: ["crm-reports"], queryFn: () => api<Rep>("/crm/reports") });
  if (!data) return null;
  const rev = data.revenue_by_month;
  const points = rev.map((r) => ({ label: uzMonth(r.month).slice(0, 3), value: r.amount }));
  return (
    <div className="chart-grid">
      <div className="chart-card">
        <h3>Tushum dinamikasi</h3>
        <p className="cc-sub">So'nggi {rev.length} oy · so'm</p>
        <AreaChart points={points} fmt={somShort} />
      </div>
      <div className="chart-card" style={{ display: "flex", alignItems: "center", gap: "18px", flexWrap: "wrap" }}>
        <Gauge pct={data.attendance.percent ?? 0} label="Shu oy davomati" />
        <p className="muted small" style={{ flex: "1 1 150px", margin: 0 }}>
          {data.attendance.total ? `Shu oyda ${data.attendance.total} ta davomat belgisi.` : "Shu oyda hali dars belgilanmagan."}
          {" "}To'liq tahlil — <Link to="/crm/hisobotlar">Hisobotlar</Link> bo'limida.
        </p>
      </div>
    </div>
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
      {me.permissions.includes("reports.view") && <Overview />}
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
