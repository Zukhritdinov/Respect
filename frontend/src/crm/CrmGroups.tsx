import { useState } from "react";
import { Link, useOutletContext } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import { DAYS, GROUP_STATUS, Msg, daysText, endTime, send, today, type Course, type Group, type Room, type Teacher } from "./ui";
import { Donut, HBars, StatCard } from "./charts";

// Guruhlar ro'yxatidan boshqaruv ko'rsatkichlarini hisoblaydi (menejer/direktor uchun)
function overview(all: Group[]) {
  const active = all.filter((g) => g.status === "active");
  const students = all.reduce((s, g) => s + g.members, 0);
  const cap = active.reduce((s, g) => s + g.capacity, 0);
  const fill = cap ? Math.round((100 * active.reduce((s, g) => s + g.members, 0)) / cap) : 0;
  const byStatus: Record<string, number> = {};
  all.forEach((g) => { byStatus[g.status] = (byStatus[g.status] ?? 0) + 1; });
  const byCourse: Record<string, number> = {};
  active.forEach((g) => { byCourse[g.course.name] = (byCourse[g.course.name] ?? 0) + g.members; });
  const courses = Object.entries(byCourse).sort((a, b) => b[1] - a[1]).slice(0, 6);
  return { total: all.length, active: active.length, students, fill, byStatus, courses };
}

const empty = () => ({ course_id: 0, teacher_id: 0, room_id: 0, name: "", days: [1, 3, 5], start_time: "18:00", duration_min: 90, start_date: today(), capacity: 12, status: "planned" });

export default function CrmGroups() {
  const me = useOutletContext<CrmMe>();
  const canManage = me.permissions.includes("groups.manage");
  const qc = useQueryClient();
  const [status, setStatus] = useState("");
  const { data: groups } = useQuery({ queryKey: ["crm-groups", status], queryFn: () => api<Group[]>(`/crm/groups?status=${status}`) });
  const { data: allGroups } = useQuery({ queryKey: ["crm-groups", ""], queryFn: () => api<Group[]>("/crm/groups?status="), enabled: canManage });
  const { data: courses } = useQuery({ queryKey: ["crm-courses"], queryFn: () => api<Course[]>("/crm/courses"), enabled: canManage });
  const { data: rooms } = useQuery({ queryKey: ["crm-rooms"], queryFn: () => api<Room[]>("/crm/rooms"), enabled: canManage });
  const { data: teachers } = useQuery({ queryKey: ["crm-teachers"], queryFn: () => api<Teacher[]>("/crm/teachers"), enabled: canManage });
  const [f, setF] = useState(empty);
  const [open, setOpen] = useState(false);
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);

  async function create(e: React.FormEvent) {
    e.preventDefault();
    setMsg(null);
    try {
      const g = await send<Group>("/crm/groups", "POST", { ...f, room_id: f.room_id || null });
      setMsg({ ok: true, t: `«${g.name}» guruhi ochildi` });
      setF(empty()); setOpen(false);
      qc.invalidateQueries({ queryKey: ["crm-groups"] });
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }
  const toggleDay = (d: number) => setF({ ...f, days: f.days.includes(d) ? f.days.filter((x) => x !== d) : [...f.days, d].sort() });

  return (
    <>
      <p className="crm-eyebrow">O'quv jarayoni</p>
      <div className="crm-head">
        <h1>{canManage ? "Guruhlar" : "Mening guruhlarim"}</h1>
        {canManage && <button className="btn green" onClick={() => setOpen(!open)}>{open ? "Yopish" : "Yangi guruh"}</button>}
      </div>

      {open && (
        <form className="crm-form wide" onSubmit={create}>
          <div className="row3">
            <label htmlFor="g-name">Guruh nomi<input id="g-name" required minLength={2} value={f.name} onChange={(e) => setF({ ...f, name: e.target.value })} placeholder="PY-1 (kechki)" /></label>
            <label htmlFor="g-course">Kurs<select id="g-course" required value={f.course_id} onChange={(e) => setF({ ...f, course_id: Number(e.target.value) })}>
              <option value={0} disabled>Tanlang</option>{courses?.filter((c) => c.is_active).map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}</select></label>
            <label htmlFor="g-teacher">O'qituvchi<select id="g-teacher" required value={f.teacher_id} onChange={(e) => setF({ ...f, teacher_id: Number(e.target.value) })}>
              <option value={0} disabled>Tanlang</option>{teachers?.map((t) => <option key={t.id} value={t.id}>{t.username}</option>)}</select></label>
          </div>
          {teachers?.length === 0 && <p className="muted small">O'qituvchi yo'q: avval «Foydalanuvchilar va rollar» sahifasida kimgadir «O'qituvchi» rolini bering.</p>}
          <fieldset><legend>Hafta kunlari</legend>
            {DAYS.map((d, i) => <label key={d} className={"day" + (f.days.includes(i + 1) ? " on" : "")}><input type="checkbox" checked={f.days.includes(i + 1)} onChange={() => toggleDay(i + 1)} />{d}</label>)}
          </fieldset>
          <div className="row3">
            <label htmlFor="g-time">Boshlanish vaqti<input id="g-time" type="time" required value={f.start_time} onChange={(e) => setF({ ...f, start_time: e.target.value })} /></label>
            <label htmlFor="g-dur">Davomiyligi (daqiqa)<input id="g-dur" type="number" min={30} max={360} step={15} value={f.duration_min} onChange={(e) => setF({ ...f, duration_min: Number(e.target.value) })} /></label>
            <label htmlFor="g-room">Xona<select id="g-room" value={f.room_id} onChange={(e) => setF({ ...f, room_id: Number(e.target.value) })}>
              <option value={0}>Xonasiz (onlayn)</option>{rooms?.filter((r) => r.is_active).map((r) => <option key={r.id} value={r.id}>{r.name} · {r.capacity} o'rin</option>)}</select></label>
          </div>
          <div className="row3">
            <label htmlFor="g-start">Boshlanish sanasi<input id="g-start" type="date" required value={f.start_date} onChange={(e) => setF({ ...f, start_date: e.target.value })} /></label>
            <label htmlFor="g-cap">Sig'im<input id="g-cap" type="number" min={1} max={500} value={f.capacity} onChange={(e) => setF({ ...f, capacity: Number(e.target.value) })} /></label>
            <label htmlFor="g-status">Holati<select id="g-status" value={f.status} onChange={(e) => setF({ ...f, status: e.target.value })}>
              <option value="planned">Rejada (yig'ilmoqda)</option><option value="active">Faol</option></select></label>
          </div>
          <button className="btn green">Guruh ochish</button>
        </form>
      )}
      <Msg m={msg} />

      {canManage && allGroups && allGroups.length > 0 && (() => {
        const ov = overview(allGroups);
        const ST: [string, string, string][] = [
          ["active", "Faol", "var(--green)"], ["planned", "Rejada", "var(--yellow)"],
          ["finished", "Tugagan", "var(--line-strong)"], ["cancelled", "Bekor", "var(--muted)"],
        ];
        return (
          <>
            <div className="kpi-row">
              <StatCard tone="green" label="Faol guruhlar" value={ov.active} hint={`jami ${ov.total}`} />
              <StatCard tone="plain" label="O'quvchilar" value={ov.students} hint="barcha guruhlarda" />
              <StatCard tone="yellow" label="To'ldirilganlik" value={`${ov.fill}%`} hint="faol guruhlar sig'imi" />
            </div>
            <div className="chart-grid">
              <div className="chart-card">
                <h3>Guruhlar holati</h3>
                <p className="cc-sub">Jami {ov.total} guruh</p>
                <Donut center={String(ov.total)} sub="guruh"
                  slices={ST.map(([k, label, color]) => ({ label, value: ov.byStatus[k] ?? 0, color })).filter((s) => s.value > 0)} />
              </div>
              <div className="chart-card">
                <h3>Kurslar bo'yicha o'quvchilar</h3>
                <p className="cc-sub">Faol guruhlar</p>
                {ov.courses.length > 0
                  ? <HBars rows={ov.courses.map(([name, n]) => ({ label: name, value: n, color: "var(--green)" }))} />
                  : <p className="muted">Faol guruhda o'quvchi yo'q.</p>}
              </div>
            </div>
          </>
        );
      })()}

      <div className="crm-filters">
        {["", "planned", "active", "finished"].map((s) => (
          <button key={s} className={"chip-btn" + (status === s ? " on" : "")} onClick={() => setStatus(s)}>{s ? GROUP_STATUS[s] : "Hammasi"}</button>
        ))}
      </div>
      <div className="tablewrap">
        <table className="crm-table">
          <thead><tr><th>Guruh</th><th>Kurs</th><th>Jadval</th><th>O'qituvchi</th><th>Xona</th><th>O'quvchilar</th><th>Holati</th></tr></thead>
          <tbody>
            {groups?.map((g) => (
              <tr key={g.id}>
                <td><Link to={`/crm/guruhlar/${g.id}`}><b>{g.name}</b></Link></td>
                <td>{g.course.name}</td>
                <td className="nowrap">{daysText(g.days)} · {g.start_time}–{endTime(g.start_time, g.duration_min)}</td>
                <td>{g.teacher.username}</td>
                <td>{g.room?.name ?? <span className="muted">onlayn</span>}</td>
                <td className="num">{g.members} / {g.capacity}</td>
                <td><span className={"pill st-" + g.status}>{GROUP_STATUS[g.status]}</span></td>
              </tr>
            ))}
          </tbody>
        </table>
        {groups?.length === 0 && <p className="muted">{canManage ? "Guruh yo'q. «Yangi guruh» tugmasi bilan oching." : "Sizga hali guruh biriktirilmagan."}</p>}
      </div>
    </>
  );
}
