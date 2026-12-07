import { useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import { Msg, send, som, type Course, type Room } from "./ui";

const ONLINE = [["python", "Python"], ["javascript", "JavaScript"], ["fastapi", "FastAPI"], ["postgresql", "PostgreSQL"]];
const emptyCourse = { name: "", monthly_price: 500000, duration_months: 6, description: "", online_slugs: [] as string[], is_active: true };

export default function CrmCourses() {
  const qc = useQueryClient();
  const { data: courses } = useQuery({ queryKey: ["crm-courses"], queryFn: () => api<Course[]>("/crm/courses") });
  const { data: rooms } = useQuery({ queryKey: ["crm-rooms"], queryFn: () => api<Room[]>("/crm/rooms") });
  const [c, setC] = useState({ ...emptyCourse });
  const [editId, setEditId] = useState<number | null>(null);
  const [r, setR] = useState({ name: "", capacity: 12 });
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  const [rmsg, setRmsg] = useState<{ ok: boolean; t: string } | null>(null);

  async function saveCourse(e: React.FormEvent) {
    e.preventDefault();
    setMsg(null);
    try {
      const body = { ...c, description: c.description || null };
      await send(editId ? `/crm/courses/${editId}` : "/crm/courses", editId ? "PATCH" : "POST", body);
      setMsg({ ok: true, t: editId ? "Kurs yangilandi" : "Kurs qo'shildi" });
      setC({ ...emptyCourse }); setEditId(null);
      qc.invalidateQueries({ queryKey: ["crm-courses"] });
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }
  async function addRoom(e: React.FormEvent) {
    e.preventDefault();
    setRmsg(null);
    try {
      await send("/crm/rooms", "POST", { ...r, is_active: true });
      setRmsg({ ok: true, t: `«${r.name}» xonasi qo'shildi` });
      setR({ name: "", capacity: 12 });
      qc.invalidateQueries({ queryKey: ["crm-rooms"] });
    } catch (err) { setRmsg({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      <p className="crm-eyebrow">O'quv jarayoni</p>
      <h1>Kurslar va xonalar</h1>

      <div className="crm-two">
        <div>
          <h2 className="sec">Kurslar</h2>
          <div className="tablewrap">
            <table className="crm-table">
              <thead><tr><th>Kurs</th><th>Oylik narx</th><th>Davomiyligi</th><th>Guruhlar</th><th></th></tr></thead>
              <tbody>
                {courses?.map((x) => (
                  <tr key={x.id} className={x.is_active ? "" : "off"}>
                    <td><b>{x.name}</b>{x.online_slugs.length > 0 && <div className="muted small">Onlayn: {x.online_slugs.join(", ")}</div>}</td>
                    <td className="num">{som(x.monthly_price)}</td>
                    <td>{x.duration_months} oy</td>
                    <td className="num">{x.groups}</td>
                    <td><button className="btn ghost small" onClick={() => { setEditId(x.id); setC({ name: x.name, monthly_price: x.monthly_price, duration_months: x.duration_months, description: x.description ?? "", online_slugs: x.online_slugs, is_active: x.is_active }); }}>Tahrirlash</button></td>
                  </tr>
                ))}
              </tbody>
            </table>
            {courses?.length === 0 && <p className="muted">Hali kurs yo'q. O'ngdagi forma bilan birinchisini qo'shing.</p>}
          </div>
        </div>

        <form className="crm-form" onSubmit={saveCourse}>
          <h3>{editId ? "Kursni tahrirlash" : "Yangi kurs"}</h3>
          <label htmlFor="c-name">Nomi<input id="c-name" required minLength={2} value={c.name} onChange={(e) => setC({ ...c, name: e.target.value })} placeholder="Python dasturlash" /></label>
          <div className="row2">
            <label htmlFor="c-price">Oylik narx (so'm)<input id="c-price" type="number" min={0} step={1} required value={c.monthly_price} onChange={(e) => setC({ ...c, monthly_price: Number(e.target.value) })} /></label>
            <label htmlFor="c-dur">Davomiyligi (oy)<input id="c-dur" type="number" min={1} max={60} value={c.duration_months} onChange={(e) => setC({ ...c, duration_months: Number(e.target.value) })} /></label>
          </div>
          <fieldset><legend>Bog'liq onlayn kurslar</legend>
            {ONLINE.map(([slug, t]) => (
              <label key={slug} className="inline"><input type="checkbox" checked={c.online_slugs.includes(slug)}
                onChange={() => setC({ ...c, online_slugs: c.online_slugs.includes(slug) ? c.online_slugs.filter((s) => s !== slug) : [...c.online_slugs, slug] })} /> {t}</label>
            ))}
          </fieldset>
          <label htmlFor="c-desc">Izoh<textarea id="c-desc" rows={2} maxLength={500} value={c.description} onChange={(e) => setC({ ...c, description: e.target.value })} /></label>
          {editId && <label className="inline"><input type="checkbox" checked={c.is_active} onChange={(e) => setC({ ...c, is_active: e.target.checked })} /> Faol (yangi guruh ochish mumkin)</label>}
          <div className="row-btns">
            <button className="btn green">{editId ? "Saqlash" : "Kurs qo'shish"}</button>
            {editId && <button type="button" className="btn ghost" onClick={() => { setEditId(null); setC({ ...emptyCourse }); }}>Bekor qilish</button>}
          </div>
          <Msg m={msg} />
        </form>
      </div>

      <div className="crm-two">
        <div>
          <h2 className="sec">Xonalar</h2>
          <ul className="crm-chips">
            {rooms?.map((x) => <li key={x.id}><b>{x.name}</b> <span className="muted">{x.capacity} o'rin</span></li>)}
          </ul>
          {rooms?.length === 0 && <p className="muted">Hali xona qo'shilmagan.</p>}
        </div>
        <form className="crm-form" onSubmit={addRoom}>
          <h3>Yangi xona</h3>
          <div className="row2">
            <label htmlFor="r-name">Nomi yoki raqami<input id="r-name" required value={r.name} onChange={(e) => setR({ ...r, name: e.target.value })} placeholder="101" /></label>
            <label htmlFor="r-cap">O'rinlar<input id="r-cap" type="number" min={1} max={500} value={r.capacity} onChange={(e) => setR({ ...r, capacity: Number(e.target.value) })} /></label>
          </div>
          <button className="btn green">Xona qo'shish</button>
          <Msg m={rmsg} />
        </form>
      </div>
    </>
  );
}
