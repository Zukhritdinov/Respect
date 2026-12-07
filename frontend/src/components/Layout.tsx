import { useState, type ReactNode } from "react";
import { Link, NavLink, useLocation, useNavigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api, logout, type Course } from "../api";
import { useAuth } from "../auth";

export function Logo() {
  // Logodagidek ramka: yashil ustun — chapda, marjon uchi va sariq qalam — pastda; yozuv burchak ichida.
  // Brend uslubi: https://claude.ai/artifact/4T5EuX7mKPtUezWr3j6k2F
  return (
    <Link to="/" className="logo" aria-label="Respect — bosh sahifa">
      <i className="lg-bar" aria-hidden />
      <span className="lg-txt"><b>RESPECT</b><small>IT Education o‘quv markazi</small></span>
      <i className="lg-cap" aria-hidden />
      <i className="lg-pen" aria-hidden />
    </Link>
  );
}

export default function Layout({ children }: { children: ReactNode }) {
  const { user } = useAuth();
  const nav = useNavigate();
  const [open, setOpen] = useState(false);
  const { data: courses } = useQuery({ queryKey: ["courses"], queryFn: () => api<Course[]>("/courses") });
  // CRM havolasi faqat xodimlarga (huquqni server ham tekshiradi)
  const { data: crm } = useQuery({
    queryKey: ["crm-me", user?.id], enabled: !!user, staleTime: 60_000,
    queryFn: () => api<{ permissions: string[] }>("/crm/me"),
  });
  const inCrm = useLocation().pathname.startsWith("/crm");

  return (
    <>
      <header className="top">
        <div className="top-in">
          <Logo />
          <button className="burger" onClick={() => setOpen(!open)} aria-label="Menyu">☰</button>
          <div className={"top-r" + (open ? " open" : "")} onClick={() => setOpen(false)}>
            <NavLink to="/">Bosh sahifa</NavLink>
            {user && <NavLink to="/kabinet">Kabinet</NavLink>}
            {crm?.permissions.includes("crm.view") && <NavLink to="/crm">CRM</NavLink>}
            {user?.role === "admin" && <NavLink to="/admin">Admin</NavLink>}
            {user ? (
              <button className="btn ghost" onClick={async () => { await logout(); nav("/"); }}>Chiqish ({user.username})</button>
            ) : (
              <>
                <Link to="/kirish" className="btn ghost">Kirish</Link>
                <Link to="/royxatdan-otish" className="btn yellow">Ro'yxatdan o'tish</Link>
              </>
            )}
          </div>
        </div>
      </header>
      <nav className="courses-bar" aria-label="Kurslar" hidden={inCrm}>
        {courses?.map((c) =>
          c.status === "ready" ? (
            <NavLink key={c.slug} to={`/kurs/${c.slug}`}>{c.title}</NavLink>
          ) : (
            <Link key={c.slug} to={`/kurs/${c.slug}`} className="soon-link">{c.title}</Link>
          ),
        )}
      </nav>
      <main className="main">{children}</main>
      <footer className="foot">
        <div><Logo /></div>
        <p>© {new Date().getFullYear()} Respect — dasturlashni o'zbek tilida o'rganing.</p>
      </footer>
    </>
  );
}
