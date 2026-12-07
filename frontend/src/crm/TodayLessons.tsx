import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { endTime, uzDate } from "./ui";

type Today = { date: string; lessons: { group: { id: number; name: string }; course: string; start_time: string; duration_min: number; room: string | null; teacher: string; marked: boolean; status: string | null }[] };

export function TodayLessons() {
  const { data } = useQuery({ queryKey: ["crm-today"], queryFn: () => api<Today>("/crm/today") });
  if (!data) return null;
  return (
    <section>
      <h2 className="sec">Bugungi darslar <span className="muted small">{uzDate(data.date)}</span></h2>
      {data.lessons.length === 0 ? <p className="muted">Bugun dars yo'q.</p> : (
        <ul className="today">
          {data.lessons.map((l) => (
            <li key={l.group.id}>
              <span className="time">{l.start_time}–{endTime(l.start_time, l.duration_min)}</span>
              <span><b>{l.group.name}</b> <span className="muted">· {l.course} · {l.room ? `${l.room}-xona` : "onlayn"} · {l.teacher}</span></span>
              {l.marked
                ? <span className={"pill" + (l.status === "cancelled" ? " soon" : "")}>{l.status === "cancelled" ? "Bekor qilindi" : "Belgilandi"}</span>
                : <Link className="btn yellow small" to={`/crm/guruhlar/${l.group.id}/davomat`}>Davomatni belgilash</Link>}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
