import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { som, uzMonth } from "./ui";
import { AreaChart, Donut, Gauge, HBars, StatCard, somShort } from "./charts";

type Rep = {
  month: string;
  finance: { today: number; month: number; debt_total: number; debtors: number };
  revenue_by_month: { month: string; amount: number }[];
  attendance: { counts: Record<string, number>; total: number; percent: number | null };
  leads: { counts: Record<string, number>; total: number; conversion: number | null };
};

const ATT: { k: string; label: string; color: string }[] = [
  { k: "present", label: "Keldi", color: "var(--green)" },
  { k: "late", label: "Kechikdi", color: "var(--yellow)" },
  { k: "absent", label: "Kelmadi", color: "var(--bad)" },
  { k: "excused", label: "Sababli", color: "var(--muted)" },
];
const LEAD: { k: string; label: string; color: string }[] = [
  { k: "new", label: "Yangi", color: "var(--yellow)" },
  { k: "contacted", label: "Bog'lanildi", color: "var(--coral)" },
  { k: "student", label: "O'quvchi bo'ldi", color: "var(--green)" },
  { k: "rejected", label: "Rad etildi", color: "var(--line-strong)" },
];

export default function CrmReports() {
  const { data } = useQuery({ queryKey: ["crm-reports"], queryFn: () => api<Rep>("/crm/reports") });
  if (!data) return <p className="muted">Yuklanmoqda…</p>;

  const rev = data.revenue_by_month;
  const cur = rev[rev.length - 1]?.amount ?? 0;
  const prev = rev[rev.length - 2]?.amount ?? 0;
  const delta = prev > 0 ? Math.round(((cur - prev) / prev) * 100) : null;
  const revPoints = rev.map((r) => ({ label: uzMonth(r.month).slice(0, 3), value: r.amount }));
  const att = data.attendance;

  return (
    <>
      <p className="crm-eyebrow">Boshqaruv</p>
      <h1>Hisobotlar <span className="muted">· {uzMonth(data.month)}</span></h1>

      <div className="kpi-row">
        <StatCard tone="green" label="Shu oy tushumi" value={som(data.finance.month)}
          delta={delta !== null ? { pct: delta } : null} spark={rev.map((r) => r.amount)} />
        <StatCard tone="plain" label="Bugungi tushum" value={som(data.finance.today)} />
        <StatCard tone="coral" label={`Jami qarz · ${data.finance.debtors} o'quvchi`} value={som(data.finance.debt_total)}
          hint={data.finance.debt_total ? "to'lanmagan" : "qarzdor yo'q"} />
        <StatCard tone="yellow" label="Shu oy davomati" value={att.percent === null ? "—" : `${att.percent}%`}
          hint={att.total ? `${att.total} belgi` : "dars yo'q"} />
      </div>

      <div className="chart-grid">
        <div className="chart-card">
          <h3>Tushum dinamikasi</h3>
          <p className="cc-sub">So'nggi {rev.length} oy · so'm</p>
          <AreaChart points={revPoints} fmt={somShort} />
        </div>
        <div className="chart-card">
          <h3>Davomat taqsimoti</h3>
          <p className="cc-sub">Shu oy · {att.total} ta belgi</p>
          {att.total === 0 ? <p className="muted">Shu oyda belgilangan dars yo'q.</p> : (
            <Donut center={att.percent === null ? "—" : `${att.percent}%`} sub="keldi"
              slices={ATT.map((a) => ({ label: a.label, value: att.counts[a.k] ?? 0, color: a.color }))} />
          )}
        </div>
      </div>

      <div className="chart-grid">
        <div className="chart-card">
          <h3>Arizalar konversiyasi</h3>
          <p className="cc-sub">Qaysi bosqichda nechta ariza</p>
          {data.leads.total === 0 ? <p className="muted">Hali ariza yo'q.</p> : (
            <HBars rows={LEAD.map((l) => ({ label: l.label, value: data.leads.counts[l.k] ?? 0, color: l.color }))} />
          )}
        </div>
        <div className="chart-card" style={{ display: "flex", gap: "18px", alignItems: "center", flexWrap: "wrap" }}>
          <Gauge pct={data.leads.conversion ?? 0} label="Konversiya" />
          <p className="muted small" style={{ flex: "1 1 160px", margin: 0 }}>
            Konversiya = o'quvchi bo'lganlar ÷ bog'lanilgan arizalar (yangilardan tashqari).
            {data.leads.conversion === null && " Hozircha hisoblab bo'lmaydi."}
          </p>
        </div>
      </div>
    </>
  );
}
