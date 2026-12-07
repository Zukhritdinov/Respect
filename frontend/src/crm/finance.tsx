// To'lovlar bo'limi uchun umumiy turlar va balans kartasi.
import { Link } from "react-router-dom";
import { som, uzDate, uzMonth } from "./ui";

export type Pay = { id: number; student_id: number; amount: number; method: string; method_name: string; paid_at: string; note: string | null;
  received_by: string | null; voided: boolean; void_reason: string | null; student?: { id: number; full_name: string } };
export type Line = { month: string; group: { id: number; name: string }; enrollment_id: number; price: number; discount: number; base: number;
  planned: number; attended: number; amount: number; current: boolean };
export type Balance = { lines: Line[]; charged: number; paid: number; balance: number; payments: Pay[] };
export const METHODS: [string, string][] = [["cash", "Naqd"], ["card", "Karta"], ["click", "Click"], ["payme", "Payme"]];

export function BalanceBadge({ v }: { v: number }) {
  return <span className={"bal " + (v < 0 ? "neg" : v > 0 ? "pos" : "")}>{v < 0 ? `Qarz: ${som(-v)}` : v > 0 ? `Oldindan: ${som(v)}` : "Qarz yo'q"}</span>;
}

/** Oyma-oy hisob: guruh, darslar (qatnashgan / oyning darslari), summa. */
export function BillingTable({ b, showGroupLink = true }: { b: Balance; showGroupLink?: boolean }) {
  if (b.lines.length === 0) return <p className="muted">Hali hisob yo'q: guruhga yozilmagan yoki darslar boshlanmagan.</p>;
  return (
    <div className="tablewrap">
      <table className="crm-table">
        <thead><tr><th>Oy</th><th>Guruh</th><th className="num">Darslar</th><th className="num">Narx</th><th className="num">Hisoblandi</th></tr></thead>
        <tbody>
          {[...b.lines].reverse().map((l) => (
            <tr key={`${l.enrollment_id}-${l.month}`}>
              <td className="nowrap">{uzMonth(l.month)}{l.current && <span className="muted small"> (davom etmoqda)</span>}</td>
              <td>{showGroupLink ? <Link to={`/crm/guruhlar/${l.group.id}`}>{l.group.name}</Link> : l.group.name}</td>
              <td className="num">{l.attended} / {l.planned}</td>
              <td className="num">{som(l.base)}{l.discount > 0 && <div className="muted small">chegirma −{som(l.discount)}</div>}</td>
              <td className="num"><b>{som(l.amount)}</b></td>
            </tr>
          ))}
        </tbody>
        <tfoot>
          <tr><td colSpan={4}>Jami hisoblangan</td><td className="num"><b>{som(b.charged)}</b></td></tr>
          <tr><td colSpan={4}>Jami to'langan</td><td className="num"><b>{som(b.paid)}</b></td></tr>
        </tfoot>
      </table>
      <p className="muted small">Oylik summa = (narx − chegirma) × qatnashgan darslar ÷ oyning darslari. «Kelmadi» va «sababli» darslar uchun to'lanmaydi; bekor qilingan darslar hisobga kirmaydi.</p>
    </div>
  );
}

export function PaymentsList({ items, onVoid }: { items: Pay[]; onVoid?: (p: Pay) => void }) {
  if (items.length === 0) return <p className="muted">To'lov yo'q.</p>;
  return (
    <div className="tablewrap">
      <table className="crm-table">
        <thead><tr><th>Sana</th>{items[0].student && <th>O'quvchi</th>}<th className="num">Summa</th><th>Usul</th><th>Qabul qildi</th><th>Izoh</th>{onVoid && <th></th>}</tr></thead>
        <tbody>
          {items.map((p) => (
            <tr key={p.id} className={p.voided ? "off" : ""}>
              <td className="nowrap">{uzDate(p.paid_at, false)}</td>
              {p.student && <td><Link to={`/crm/oquvchilar/${p.student.id}`}>{p.student.full_name}</Link></td>}
              <td className="num"><b>{som(p.amount)}</b></td>
              <td>{p.method_name}</td>
              <td>{p.received_by}</td>
              <td className="small">{p.voided ? <span className="err">Bekor qilingan: {p.void_reason}</span> : p.note}</td>
              {onVoid && <td>{!p.voided && <button className="btn ghost small" onClick={() => onVoid(p)}>Bekor qilish</button>}</td>}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
