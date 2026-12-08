import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { som, uzMonth } from "./ui";

type Rep = {
  month: string;
  finance: { today: number; month: number; debt_total: number; debtors: number };
  revenue_by_month: { month: string; amount: number }[];
  attendance: { counts: Record<string, number>; total: number; percent: number | null };
  leads: { counts: Record<string, number>; total: number; conversion: number | null };
};

const ATT: [string, string][] = [["present", "keldi"], ["late", "kechikdi"], ["absent", "kelmadi"], ["excused", "sababli"]];
const LEAD: [string, string][] = [["new", "Yangi"], ["contacted", "Bog'lanildi"], ["student", "O'quvchi bo'ldi"], ["rejected", "Rad etildi"]];

export default function CrmReports() {
  const { data } = useQuery({ queryKey: ["crm-reports"], queryFn: () => api<Rep>("/crm/reports") });
  if (!data) return <p className="muted">Yuklanmoqda…</p>;
  const max = Math.max(1, ...data.revenue_by_month.map((r) => r.amount));

  return (
    <>
      <p className="crm-eyebrow">Boshqaruv</p>
      <h1>Hisobotlar <span className="muted">· {uzMonth(data.month)}</span></h1>

      <h2 className="sec">Tushum</h2>
      <dl className="crm-facts money">
        <div><dt>Bugungi tushum</dt><dd>{som(data.finance.today)}</dd></div>
        <div><dt>Shu oy tushumi</dt><dd>{som(data.finance.month)}</dd></div>
        <div><dt>Jami qarz ({data.finance.debtors} o'quvchi)</dt><dd className={data.finance.debt_total ? "err" : ""}>{som(data.finance.debt_total)}</dd></div>
      </dl>
      <p className="muted small">So'nggi 6 oy tushumi:</p>
      <div className="rep-bars">
        {data.revenue_by_month.map((r) => (
          <div key={r.month} className="rep-row">
            <span className="muted small rep-label">{uzMonth(r.month)}</span>
            <span className="rep-track"><i style={{ width: `${Math.round((100 * r.amount) / max)}%` }} /></span>
            <b className="small rep-val">{som(r.amount)}</b>
          </div>
        ))}
      </div>

      <h2 className="sec">Davomat <span className="muted">· shu oy</span></h2>
      {data.attendance.total === 0 ? <p className="muted">Shu oyda belgilangan dars yo'q.</p> : (
        <dl className="crm-facts">
          <div><dt>Umumiy davomat</dt><dd className="good">{data.attendance.percent}%</dd></div>
          {ATT.map(([k, label]) => <div key={k}><dt>{label}</dt><dd>{data.attendance.counts[k] ?? 0}</dd></div>)}
        </dl>
      )}

      <h2 className="sec">Arizalar konversiyasi</h2>
      {data.leads.total === 0 ? <p className="muted">Hali ariza yo'q.</p> : (
        <dl className="crm-facts">
          {LEAD.map(([k, label]) => <div key={k}><dt>{label}</dt><dd>{data.leads.counts[k] ?? 0}</dd></div>)}
          <div><dt>Konversiya</dt><dd className="good">{data.leads.conversion === null ? "—" : `${data.leads.conversion}%`}</dd></div>
        </dl>
      )}
      <p className="muted small">Konversiya = o'quvchi bo'lganlar ÷ bog'lanilgan arizalar (yangilardan tashqari).</p>

      <style>{`
        .rep-bars { margin: 8px 0 4px; }
        .rep-row { display: grid; grid-template-columns: 120px 1fr auto; gap: 10px; align-items: center; margin: 5px 0; }
        .rep-track { background: var(--bg-soft, #eef0f2); border-radius: 6px; height: 18px; overflow: hidden; }
        .rep-track > i { display: block; height: 100%; background: var(--green, #16a34a); border-radius: 6px; min-width: 2px; }
        .rep-val { white-space: nowrap; }
        @media (max-width: 520px) { .rep-row { grid-template-columns: 84px 1fr; } .rep-val { grid-column: 2; text-align: right; } }
      `}</style>
    </>
  );
}
