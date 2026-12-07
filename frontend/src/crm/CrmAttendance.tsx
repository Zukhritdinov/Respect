import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { TodayLessons } from "./TodayLessons";
import { daysText, endTime, type Group } from "./ui";

// Davomat bo'limi: bugungi darslar va guruhlar ro'yxati — guruhni tanlab jurnalga o'tiladi.
export default function CrmAttendance() {
  const { data: groups } = useQuery({ queryKey: ["crm-groups", "active"], queryFn: () => api<Group[]>("/crm/groups?status=active") });
  return (
    <>
      <p className="crm-eyebrow">O'quv jarayoni</p>
      <h1>Davomat</h1>
      <TodayLessons />
      <h2 className="sec">Faol guruhlar</h2>
      <div className="crm-cards">
        {groups?.map((g) => (
          <Link key={g.id} to={`/crm/guruhlar/${g.id}/davomat`} className="crm-card">
            <b>{g.name}</b>
            <span className="muted">{g.course.name} · {daysText(g.days)} {g.start_time}–{endTime(g.start_time, g.duration_min)}</span>
            <span className="muted small">{g.teacher.username} · {g.members} o'quvchi</span>
          </Link>
        ))}
      </div>
      {groups?.length === 0 && <p className="muted">Faol guruh yo'q.</p>}
    </>
  );
}
