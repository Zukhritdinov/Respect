import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { uzDate } from "./ui";

type Online = {
  slugs: string[];
  students: { student_id: number; full_name: string; has_account: boolean; last_activity: string | null;
    courses: { slug: string; title: string; completed: number; total: number; percent: number; mastered: number; topics: number; review: string[] }[] }[];
};

// O'qituvchiga: guruh o'quvchilarining bog'liq onlayn kurslardagi natijasi.
export function OnlineProgress({ groupId }: { groupId: number }) {
  const { data } = useQuery({ queryKey: ["crm-online", groupId], queryFn: () => api<Online>(`/crm/groups/${groupId}/online`) });
  if (!data) return null;
  return (
    <section>
      <h2 className="sec">Onlayn natijalar</h2>
      {data.slugs.length === 0 ? <p className="muted">Bu kurs onlayn kursga bog'lanmagan («Kurslar va xonalar» sahifasida bog'lash mumkin).</p> : (
        <div className="tablewrap">
          <table className="crm-table">
            <thead><tr><th>O'quvchi</th><th>Kurs</th><th>Darslar</th><th>O'zlashtirilgan mavzular</th><th>Takrorlash kerak</th><th>Oxirgi faollik</th></tr></thead>
            <tbody>
              {data.students.map((s) => !s.has_account ? (
                <tr key={s.student_id}><td>{s.full_name}</td><td colSpan={5} className="muted">Sayt akkaunti bog'lanmagan</td></tr>
              ) : s.courses.map((c, i) => (
                <tr key={`${s.student_id}-${c.slug}`}>
                  {i === 0 && <td rowSpan={s.courses.length}>{s.full_name}</td>}
                  <td>{c.title}</td>
                  <td><div className="mini-bar"><i style={{ width: `${c.percent}%` }} /></div><span className="num small">{c.completed} / {c.total}</span></td>
                  <td className="num">{c.mastered} / {c.topics}</td>
                  <td className="small">{c.review.length ? c.review.join(", ") : <span className="muted">—</span>}</td>
                  {i === 0 && <td rowSpan={s.courses.length} className="nowrap">{s.last_activity ? uzDate(s.last_activity, false) : <span className="muted">hali yo'q</span>}</td>}
                </tr>
              )))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
