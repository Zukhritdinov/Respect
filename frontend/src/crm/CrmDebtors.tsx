import { Link, useOutletContext } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import type { Pay } from "./finance";
import { som, uzDate } from "./ui";

type D = { total: number; items: { student: { id: number; full_name: string; phone: string | null; parent_phone: string | null; status: string }; debt: number; groups: string[]; last_payment: Pay | null }[] };

export default function CrmDebtors() {
  const me = useOutletContext<CrmMe>();
  const canPay = me.permissions.includes("payments.accept");
  const { data } = useQuery({ queryKey: ["crm-debtors"], queryFn: () => api<D>("/crm/debtors") });
  return (
    <>
      <p className="crm-eyebrow">Moliya</p>
      <h1>Qarzdorlar</h1>
      {data && <dl className="crm-facts"><div><dt>Jami qarz</dt><dd className="err">{som(data.total)}</dd></div><div><dt>Qarzdorlar soni</dt><dd>{data.items.length}</dd></div></dl>}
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
