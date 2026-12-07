import { useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import { ROLE_NAMES } from "./menu";

type U = { id: number; username: string; email: string; is_active: boolean; roles: string[] };
const ROLES = ["admin", "manager", "teacher", "parent", "student"];

function Row({ u, onSaved }: { u: U; onSaved: () => void }) {
  const [sel, setSel] = useState<string[]>(u.roles);
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  const changed = [...sel].sort().join() !== [...u.roles].sort().join();
  const toggle = (r: string) => setSel((s) => (s.includes(r) ? s.filter((x) => x !== r) : [...s, r]));
  async function save() {
    setMsg(null);
    try {
      await api(`/crm/users/${u.id}/roles`, { method: "PUT", body: JSON.stringify({ roles: sel }) });
      setMsg({ ok: true, t: "Saqlandi" });
      onSaved();
    } catch (e) {
      setMsg({ ok: false, t: (e as Error).message });
    }
  }
  return (
    <tr className={u.is_active ? "" : "off"}>
      <td><b>{u.username}</b><div className="muted small">{u.email}</div></td>
      <td>
        <div className="role-boxes">
          {ROLES.map((r) => (
            <label key={r} className={sel.includes(r) ? "on" : ""}>
              <input type="checkbox" checked={sel.includes(r)} onChange={() => toggle(r)} /> {ROLE_NAMES[r]}
            </label>
          ))}
        </div>
      </td>
      <td className="acts">
        <button className="btn green small" disabled={!changed} onClick={save}>Saqlash</button>
        {msg && <div className={msg.ok ? "good small" : "err small"}>{msg.t}</div>}
      </td>
    </tr>
  );
}

export default function CrmRoles() {
  const qc = useQueryClient();
  const [q, setQ] = useState("");
  const [role, setRole] = useState("");
  const { data, isLoading } = useQuery({
    queryKey: ["crm-users", q, role],
    queryFn: () => api<{ total: number; items: U[] }>(`/crm/users?q=${encodeURIComponent(q)}&role=${role}`),
  });
  return (
    <>
      <p className="crm-eyebrow">Boshqaruv</p>
      <h1>Foydalanuvchilar va rollar</h1>
      <p className="muted">Bir odamga bir nechta rol berish mumkin. Har o'zgarish jurnalga yoziladi.</p>
      <div className="crm-filters">
        <input className="search" id="crm-q" placeholder="Ism yoki email bo'yicha qidirish" value={q} onChange={(e) => setQ(e.target.value)} />
        <select id="crm-role" value={role} onChange={(e) => setRole(e.target.value)} aria-label="Rol bo'yicha saralash">
          <option value="">Barcha rollar</option>
          {ROLES.filter((r) => r !== "student").map((r) => <option key={r} value={r}>{ROLE_NAMES[r]}</option>)}
        </select>
      </div>
      {isLoading ? <p className="muted">Yuklanmoqda…</p> : (
        <div className="tablewrap">
          <table className="crm-table">
            <thead><tr><th>Foydalanuvchi</th><th>Rollar</th><th></th></tr></thead>
            <tbody>
              {data?.items.map((u) => <Row key={`${u.id}:${u.roles.join()}`} u={u} onSaved={() => { qc.invalidateQueries({ queryKey: ["crm-users"] }); qc.invalidateQueries({ queryKey: ["crm-me"] }); }} />)}
            </tbody>
          </table>
          {data && data.items.length === 0 && <p className="muted">Hech kim topilmadi.</p>}
          {data && <p className="muted small">Jami: {data.total}</p>}
        </div>
      )}
    </>
  );
}
