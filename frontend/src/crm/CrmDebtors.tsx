import { Link, useOutletContext } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import type { Pay } from "./finance";
import { som, uzDate } from "./ui";
import { HBars, StatCard, somShort } from "./charts";

type D = { total: number; items: { student: { id: number; full_name: string; phone: string | null; parent_phone: string | null; status: string }; debt: number; groups: string[]; last_payment: Pay | null }[] };

export default function CrmDebtors() {
  const me = useOutletContext<CrmMe>();
  const canPay = me.permissions.includes("payments.accept");
  const { data } = useQuery({ queryKey: ["crm-debtors"], queryFn: () => api<D>("/crm/debtors") });
  return (
    <>
      <p className="crm-eyebrow">Moliya</p>
      <h1>Qarzdorlar</h1>
      {data && (
        <>
          <div className="kpi-row">
            <StatCard tone="coral" label="Jami qarz" value={som(data.total)} hint={data.items.length ? "to'lanmagan" : undefined} />
            <StatCard tone="plain" label="Qarzdorlar soni" value={data.items.length} />
            <StatCard tone="yellow" label="O'rtacha qarz" value={data.items.length ? som(Math.round(data.total / data.items.length)) : som(0)} />
          </div>
          {data.items.length > 0 && (
            <div className="chart-card">
              <h3>Eng katta qarzdorlar</h3>
              <p className="cc-sub">Birinchi {Math.min(6, data.items.length)} o'quvchi</p>
              <HBars fmt={somShort} rows={[...data.items].sort((a, b) => b.debt - a.debt).slice(0, 6)
                .map((x) => ({ label: x.student.full_name, value: x.debt, color: "var(--coral)" }))} />
            </div>
          )}
        </>
      )}
      <div className="tablewrap">
        <table className="crm-table">
          <thead><tr><th>O'quvchi</th><th>Telefon</th><th>Ota-onasi</th><th>Guruh</th><th className="num">Qarz</th><th>Oxirgi to'lov</th>{canPay && <th></th>}</tr></thead>
          <tbody>
            {data?.items.map((x) => (
              <tr key={x.student.id}>
                <td><Link to={`/crm/oquvchilar/${x.student.id}`}><b>{x.student.full_name}</b></Link>{x.student.status === "archived" && <span className="muted small"> (arxiv)</span>}</td>
                <td className="nowrap">{x.student.phone ?? "—"}</td>
                <td className="nowrap">{x.student.parent_phone ?? "—"}</td>
                <td>{x.groups.join(", ")}</td>
                <td className="num err"><b>{som(x.debt)}</b></td>
                <td className="nowrap">{x.last_payment ? `${uzDate(x.last_payment.paid_at, false)} · ${som(x.last_payment.amount)}` : <span className="muted">to'lamagan</span>}</td>
                {canPay && <td><Link className="btn green small" to={`/crm/tolovlar?student=${x.student.id}`}>To'lov</Link></td>}
              </tr>
            ))}
          </tbody>
        </table>
        {data?.items.length === 0 && <p className="good">Qarzdor yo'q.</p>}
      </div>
    </>
  );
}
