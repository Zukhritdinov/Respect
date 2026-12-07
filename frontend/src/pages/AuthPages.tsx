import { useState, type FormEvent, type ReactNode } from "react";
import { Link, useLocation, useNavigate, useSearchParams } from "react-router-dom";
import { login, post, register } from "../api";

function Box({ title, children }: { title: string; children: ReactNode }) {
  return <div className="page narrow"><div className="authbox"><h1>{title}</h1>{children}</div></div>;
}

function useSubmit(fn: () => Promise<void>) {
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  return {
    err, busy,
    onSubmit: async (e: FormEvent) => {
      e.preventDefault(); setErr(""); setBusy(true);
      try { await fn(); } catch (x) { setErr((x as Error).message); }
      setBusy(false);
    },
  };
}

export function Login() {
  const [l, setL] = useState(""), [p, setP] = useState("");
  const nav = useNavigate();
  const from = (useLocation().state as { from?: string } | null)?.from ?? "/kabinet";
  const f = useSubmit(async () => { await login(l, p); nav(from, { replace: true }); });
  return (
    <Box title="Kirish">
      <form onSubmit={f.onSubmit}>
        <label>Foydalanuvchi nomi yoki email<input value={l} onChange={(e) => setL(e.target.value)} autoComplete="username" required /></label>
        <label>Parol<input type="password" value={p} onChange={(e) => setP(e.target.value)} autoComplete="current-password" required /></label>
        {f.err && <p className="err">{f.err}</p>}
        <button className="btn green big" disabled={f.busy}>Kirish</button>
      </form>
      <p><Link to="/parolni-unutdim">Parolni unutdingizmi?</Link></p>
      <p>Hisobingiz yo'qmi? <Link to="/royxatdan-otish">Ro'yxatdan o'ting</Link></p>
    </Box>
  );
}

export function Register() {
  const [u, setU] = useState(""), [e, setE] = useState(""), [p, setP] = useState("");
  const nav = useNavigate();
  const f = useSubmit(async () => { await register(u, e, p); nav("/kabinet", { replace: true }); });
  return (
    <Box title="Ro'yxatdan o'tish">
      <form onSubmit={f.onSubmit}>
        <label>Foydalanuvchi nomi<input value={u} onChange={(x) => setU(x.target.value)} minLength={3} maxLength={30} pattern="[a-zA-Z0-9_]+" title="Lotin harflari, raqam va _" autoComplete="username" required /></label>
        <label>Email<input type="email" value={e} onChange={(x) => setE(x.target.value)} autoComplete="email" required /></label>
        <label>Parol (kamida 8 belgi)<input type="password" value={p} onChange={(x) => setP(x.target.value)} minLength={8} autoComplete="new-password" required /></label>
        {f.err && <p className="err">{f.err}</p>}
        <button className="btn green big" disabled={f.busy}>Hisob yaratish</button>
      </form>
      <p>Hisobingiz bormi? <Link to="/kirish">Kirish</Link></p>
    </Box>
  );
}

export function Forgot() {
  const [e, setE] = useState("");
  const [msg, setMsg] = useState("");
  const f = useSubmit(async () => { const r = await post<{ detail: string }>("/auth/forgot", { email: e }); setMsg(r.detail); });
  return (
    <Box title="Parolni tiklash">
      {msg ? <p className="good">{msg}</p> : (
        <form onSubmit={f.onSubmit}>
          <label>Ro'yxatdan o'tgan email<input type="email" value={e} onChange={(x) => setE(x.target.value)} required /></label>
          {f.err && <p className="err">{f.err}</p>}
          <button className="btn green big" disabled={f.busy}>Havola yuborish</button>
        </form>
      )}
      <p><Link to="/kirish">← Kirishga qaytish</Link></p>
    </Box>
  );
}

export function Reset() {
  const [sp] = useSearchParams();
  const [p, setP] = useState("");
  const [msg, setMsg] = useState("");
  const f = useSubmit(async () => { const r = await post<{ detail: string }>("/auth/reset", { token: sp.get("token") ?? "", new_password: p }); setMsg(r.detail); });
  return (
    <Box title="Yangi parol">
      {msg ? <><p className="good">{msg}</p><Link className="btn green" to="/kirish">Kirish</Link></> : (
        <form onSubmit={f.onSubmit}>
          <label>Yangi parol (kamida 8 belgi)<input type="password" value={p} onChange={(x) => setP(x.target.value)} minLength={8} required /></label>
          {f.err && <p className="err">{f.err}</p>}
          <button className="btn green big" disabled={f.busy}>Saqlash</button>
        </form>
      )}
    </Box>
  );
}
