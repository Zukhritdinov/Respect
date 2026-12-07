import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api, type Course } from "../api";
import LeadForm from "../components/LeadForm";

export default function Home() {
  const { data, isLoading, error } = useQuery({ queryKey: ["courses"], queryFn: () => api<Course[]>("/courses") });
  return (
    <>
      <section className="hero">
        {/* Logodagidek ramka: yashil ustun chapda, marjon uchi va sariq qalam pastda, matn burchak ichida */}
        <div className="hero-in hero-frame">
          <i className="hf-bar" aria-hidden />
          <div className="hf-body">
            <h1>Dasturlashni<br /> <span className="hl">o'zbek tilida</span> o'rganing</h1>
            <p>Oddiy tushuntirishlar, jonli misollar, mashqlar va testlar. Progressingiz saqlanadi, o'zlashtirishingiz hisoblanadi.</p>
            <div className="hero-btns">
              <Link to="/royxatdan-otish" className="btn yellow big">Bepul ro'yxatdan o'tish</Link>
              <Link to="/kurs/python" className="btn ghost big">Python'dan boshlash</Link>
            </div>
          </div>
          <i className="hf-cap" aria-hidden />
          <i className="hf-pen" aria-hidden />
          <p className="label">IT Education · o‘quv markazi</p>
        </div>
      </section>
      <div className="page">
        <h2 className="sec">Kurslar</h2>
        {isLoading && <p className="muted">Yuklanmoqda…</p>}
        {error && <p className="err">Kurslarni yuklab bo'lmadi. Server ishlayaptimi?</p>}
        <div className="grid">
          {data?.map((c) => (
            <Link to={`/kurs/${c.slug}`} key={c.slug} className={"ccard" + (c.status === "soon" ? " soon" : "")}>
              <div className="cicon">{c.icon}</div>
              <h3>{c.title}</h3>
              <p>{c.description}</p>
              <span className={"badge " + c.status}>{c.status === "ready" ? "Tayyor" : "Tez orada"}</span>
            </Link>
          ))}
        </div>
        <LeadForm courses={data ?? []} />
        <h2 className="sec">Nega Respect?</h2>
        <div className="grid three">
          <div className="feat"><i className="m3" aria-hidden="true" /><b>Aniq o'zlashtirish</b><p>Har mavzu bo'yicha test natijangiz hisoblanadi: 80% dan yuqori — o'zlashtirilgan.</p></div>
          <div className="feat"><i className="m2" aria-hidden="true" /><b>Jonli misollar</b><p>Nazariya o'qib qolmaysiz — kodni sahifaning o'zida ishga tushirib ko'rasiz.</p></div>
          <div className="feat"><i className="m1" aria-hidden="true" /><b>O'zbek tilida</b><p>Tushunarli, qadamma-qadam, hayotiy misollar bilan.</p></div>
        </div>
      </div>
    </>
  );
}
