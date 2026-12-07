import { Link, NavLink, Outlet } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { DONE_PHASE, MENU } from "./menu";

export type CrmMe = { user: { id: number; username: string }; roles: string[]; role_names: Record<string, string>; permissions: string[] };

export function useCrmMe() {
  return useQuery({ queryKey: ["crm-me"], queryFn: () => api<CrmMe>("/crm/me"), staleTime: 60_000 });
}

// Yangi arizalar soni menyuda ko'rinadi (bildirishnoma faqat CRM panelida). Har daqiqada yangilanadi.
function NewLeads() {
  const { data } = useQuery({ queryKey: ["crm-leads-summary"], queryFn: () => api<Record<string, number>>("/crm/leads/summary"), refetchInterval: 60_000 });
  return data?.new ? <span className="badge-n" aria-label={`${data.new} ta yangi ariza`}>{data.new}</span> : null;
}

export default function CrmLayout() {
  const { data: me, isLoading, error } = useCrmMe();
  if (isLoading) return <p className="center muted">Yuklanmoqda…</p>;
  if (error || !me) return <div className="page narrow center"><h1>CRM ochilmadi</h1><p className="muted">Server bilan aloqa yo'q. Birozdan keyin qayta urinib ko'ring.</p></div>;
  if (!me.permissions.includes("crm.view"))
    return (
      <div className="page narrow center">
        <h1>Bu bo'lim xodimlar uchun</h1>
        <p className="muted">CRM paneliga direktor, menejer va o'qituvchilar kiradi. Sizga rol kerak bo'lsa, direktorga murojaat qiling.</p>
        <p><Link className="btn green" to="/kabinet">Kabinetga qaytish</Link></p>
      </div>
    );

  const items = MENU.filter((m) => me.permissions.includes(m.perm));
  const groups = [...new Set(items.map((m) => m.group))];
  return (
    <div className="crm">
      <aside className="crm-side" aria-label="CRM bo'limlari">
        <p className="crm-who"><b>{me.user.username}</b><span>{me.roles.map((r) => me.role_names[r]).join(", ")}</span></p>
        {groups.map((g) => (
          <nav key={g}>
            <p className="crm-group">{g}</p>
            {items.filter((m) => m.group === g).map((m) =>
              m.phase <= DONE_PHASE ? (
                <NavLink key={m.to} to={m.to} end={m.to === "/crm"}>{m.label}{m.to === "/crm/arizalar" && <NewLeads />}</NavLink>
              ) : (
                <span key={m.to} className="crm-soon" title={`${m.phase}-bosqichda qo'shiladi`}>{m.label}<small>{m.phase}-bosqich</small></span>
              ),
            )}
          </nav>
        ))}
      </aside>
      <section className="crm-main"><Outlet context={me} /></section>
    </div>
  );
}
