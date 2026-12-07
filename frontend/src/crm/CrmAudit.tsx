import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { ACTION_NAMES, ROLE_NAMES } from "./menu";

type E = { id: number; at: string; actor: string | null; action: string; entity: string; entity_id: string | null; target: string | null; data: Record<string, unknown> };

function details(e: E) {
  if (e.action === "roles.update") {
    const n = (x: unknown) => (x as string[]).map((r) => ROLE_NAMES[r] ?? r).join(", ");
    return <>{n(e.data.oldin)} → <b>{n(e.data.keyin)}</b></>;
  }
  if (e.action === "attendance.save") {
    const d = e.data as Record<string, number | string | null>;
    return <>{d.sana}: keldi {d.present}, kechikdi {d.late}, kelmadi {d.absent}, sababli {d.excused}{d.mavzu ? ` · ${d.mavzu}` : ""}</>;
  }
  if (e.action === "payment.create" || e.action === "payment.void") {
    const d = e.data as Record<string, string | number>;
    return <>{d.student}: {Number(d.amount).toLocaleString("ru-RU")} so'm{d.reason ? ` · sabab: ${d.reason}` : ""}</>;
  }
  if (e.action === "discount.update") return <>{String(e.data.student)}: {Number(e.data.oldin).toLocaleString("ru-RU")} → <b>{Number(e.data.keyin).toLocaleString("ru-RU")}</b> so'm</>;
  if (e.action === "lesson.cancel") return <>{String(e.data.sana)}: dars bo'lmadi</>;
  if (e.action === "enrollment.create" || e.action === "enrollment.leave") return <>{String(e.data.student)}</>;
  return Object.keys(e.data).length ? <code>{JSON.stringify(e.data)}</code> : null;
}

export default function CrmAudit() {
  const { data, isLoading } = useQuery({ queryKey: ["crm-audit"], queryFn: () => api<{ total: number; items: E[] }>("/crm/audit?limit=100") });
  return (
    <>
      <p className="crm-eyebrow">Boshqaruv</p>
      <h1>O'zgarishlar jurnali</h1>
      <p className="muted">Kim, qachon, nimani o'zgartirgani. Yozuvlar o'chirilmaydi.</p>
      {isLoading ? <p className="muted">Yuklanmoqda…</p> : data && data.items.length === 0 ? (
        <p className="muted">Hali hech narsa o'zgartirilmagan. Birinchi yozuv — kimgadir rol berganingizda paydo bo'ladi.</p>
      ) : (
        <div className="tablewrap">
          <table className="crm-table">
            <thead><tr><th>Vaqt</th><th>Kim</th><th>Amal</th><th>Kimga / nimaga</th><th>Tafsilot</th></tr></thead>
            <tbody>
              {data?.items.map((e) => (
                <tr key={e.id}>
                  <td className="nowrap">{new Date(e.at).toLocaleString("uz-UZ", { dateStyle: "short", timeStyle: "short" })}</td>
                  <td>{e.actor ?? "tizim"}</td>
                  <td>{ACTION_NAMES[e.action] ?? e.action}</td>
                  <td>{e.target ?? `${e.entity} #${e.entity_id}`}</td>
                  <td>{details(e)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {data && <p className="muted small">Jami: {data.total}</p>}
        </div>
      )}
    </>
  );
}
