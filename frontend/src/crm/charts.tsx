// CRM uchun yengil, kutubxonasiz SVG diagrammalar. Ranglar brend CSS o'zgaruvchilaridan
// (var(--green)…) olinadi, shuning uchun hamma joyda bir xil ko'rinadi. Matn — doim matn
// rangida, rang faqat belgida: shu bois afsona (legend) va to'g'ridan-to'g'ri yorliqlar bor.
import { useRef, useState, type ReactNode } from "react";

// Qisqa so'm: 1 250 000 → "1,3 mln", 45 000 → "45 ming"
export function somShort(n: number): string {
  if (n >= 1_000_000) {
    const v = n / 1_000_000;
    return (v >= 10 ? Math.round(v).toString() : v.toFixed(1).replace(".", ",").replace(",0", "")) + " mln";
  }
  if (n >= 1_000) return Math.round(n / 1000) + " ming";
  return n.toLocaleString("ru-RU").replace(/,/g, " ");
}

/* ---------- KPI karta ---------- */
type Tone = "green" | "coral" | "yellow" | "plain";
export function StatCard({ label, value, tone = "plain", delta, spark, hint }: {
  label: string; value: ReactNode; tone?: Tone;
  delta?: { pct: number; good?: boolean } | null; spark?: number[]; hint?: string;
}) {
  return (
    <div className={`stat tone-${tone}`}>
      <span className="stat-label">{label}</span>
      <b className="stat-value">{value}</b>
      <div className="stat-foot">
        {delta && (
          <span className={`stat-delta ${(delta.good ?? delta.pct >= 0) ? "up" : "down"}`}>
            {delta.pct >= 0 ? "▲" : "▼"} {Math.abs(delta.pct)}%
          </span>
        )}
        {hint && !delta && <span className="stat-hint">{hint}</span>}
        {spark && spark.length > 1 && <Spark data={spark} />}
      </div>
    </div>
  );
}

/* ---------- mini sparkline ---------- */
export function Spark({ data, color = "var(--green)" }: { data: number[]; color?: string }) {
  const W = 72, H = 22, max = Math.max(1, ...data), min = Math.min(0, ...data);
  const span = max - min || 1;
  const pts = data.map((v, i) => [(i / (data.length - 1)) * W, H - ((v - min) / span) * (H - 4) - 2]);
  const line = pts.map((p, i) => `${i ? "L" : "M"}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" ");
  const area = `${line} L${W} ${H} L0 ${H} Z`;
  return (
    <svg className="spark" viewBox={`0 0 ${W} ${H}`} width={W} height={H} aria-hidden="true">
      <path d={area} fill={color} opacity=".12" />
      <path d={line} fill="none" stroke={color} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" />
    </svg>
  );
}

/* ---------- maydonli grafik (vaqt bo'yicha, bitta seriya) ---------- */
export function AreaChart({ points, fmt = String, color = "var(--green)", height = 210 }: {
  points: { label: string; value: number }[]; fmt?: (n: number) => string; color?: string; height?: number;
}) {
  const wrap = useRef<HTMLDivElement>(null);
  const [hi, setHi] = useState<number | null>(null);
  const W = 640, H = height, padT = 14, padB = 30, padL = 54, padR = 14;
  const n = points.length;
  const niceMax = niceCeil(Math.max(1, ...points.map((p) => p.value)));
  const px = (i: number) => padL + (n <= 1 ? (W - padL - padR) / 2 : (i / (n - 1)) * (W - padL - padR));
  const py = (v: number) => padT + (1 - v / niceMax) * (H - padT - padB);
  const pts = points.map((p, i) => [px(i), py(p.value)]);
  const line = pts.map((p, i) => `${i ? "L" : "M"}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" ");
  const area = `${line} L${px(n - 1).toFixed(1)} ${H - padB} L${px(0).toFixed(1)} ${H - padB} Z`;
  const ticks = [0, 0.5, 1].map((f) => f * niceMax);

  function move(e: React.PointerEvent) {
    const el = wrap.current; if (!el || n < 1) return;
    const r = el.getBoundingClientRect();
    const f = ((e.clientX - r.left) / r.width - padL / W) / ((W - padL - padR) / W);
    setHi(Math.max(0, Math.min(n - 1, Math.round(f * (n - 1)))));
  }

  return (
    <div className="chartbox" ref={wrap} onPointerMove={move} onPointerLeave={() => setHi(null)}>
      <svg viewBox={`0 0 ${W} ${H}`} className="chart-svg" role="img" aria-label="Tushum dinamikasi">
        {ticks.map((t, i) => (
          <g key={i}>
            <line className="grid" x1={padL} x2={W - padR} y1={py(t)} y2={py(t)} />
            <text className="axis-y" x={padL - 8} y={py(t) + 4}>{fmt(t)}</text>
          </g>
        ))}
        <path d={area} fill={color} opacity=".12" />
        <path d={line} fill="none" stroke={color} strokeWidth="2.5" strokeLinejoin="round" strokeLinecap="round" />
        {pts.map((p, i) => (
          <circle key={i} cx={p[0]} cy={p[1]} r={hi === i ? 5 : 3.2} fill={color} stroke="var(--bg)" strokeWidth="2" />
        ))}
        {points.map((p, i) => (
          <text key={i} className="axis-x" x={px(i)} y={H - 10} textAnchor="middle">{p.label}</text>
        ))}
        {hi !== null && <line className="crosshair" x1={px(hi)} x2={px(hi)} y1={padT} y2={H - padB} />}
      </svg>
      {hi !== null && (
        <div className="chart-tip" style={{ left: `${(px(hi) / W) * 100}%` }}>
          <b>{points[hi].label}</b>
          <span>{fmt(points[hi].value)}</span>
        </div>
      )}
    </div>
  );
}

/* ---------- donut (ulushlar) ---------- */
export function Donut({ slices, center, sub, fmt = String }: {
  slices: { label: string; value: number; color: string }[]; center?: string; sub?: string; fmt?: (n: number) => string;
}) {
  const [hi, setHi] = useState<number | null>(null);
  const total = slices.reduce((s, x) => s + x.value, 0);
  let acc = 0;
  return (
    <div className="donut-wrap">
      <div className="donut">
        <svg viewBox="0 0 42 42" role="img" aria-label="Ulushlar diagrammasi">
          <circle className="donut-track" cx="21" cy="21" r="15.915" />
          {total > 0 && slices.map((s, i) => {
            const pct = (s.value / total) * 100;
            const dash = Math.max(0, pct - 1.2); // 1.2 — ulushlar orasidagi tirqish
            const off = 25 - acc; // 25 → tepadan boshlanadi
            acc += pct;
            return (
              <circle key={i} cx="21" cy="21" r="15.915" fill="none" stroke={s.color}
                strokeWidth={hi === i ? 5.4 : 4} strokeDasharray={`${dash} ${100 - dash}`}
                strokeDashoffset={off} pathLength={100}
                onPointerEnter={() => setHi(i)} onPointerLeave={() => setHi(null)}
                style={{ transition: "stroke-width .12s" }} />
            );
          })}
          <text className="donut-center" x="21" y="20.5">{center ?? total}</text>
          {sub && <text className="donut-sub" x="21" y="25.5">{sub}</text>}
        </svg>
      </div>
      <ul className="chart-legend">
        {slices.map((s, i) => (
          <li key={i} className={hi === i ? "on" : ""} onPointerEnter={() => setHi(i)} onPointerLeave={() => setHi(null)}>
            <i style={{ background: s.color }} />
            <span>{s.label}</span>
            <b>{fmt(s.value)}{total > 0 && <small> · {Math.round((s.value / total) * 100)}%</small>}</b>
          </li>
        ))}
      </ul>
    </div>
  );
}

/* ---------- gorizontal ustunlar (voronka / reyting) ---------- */
export function HBars({ rows, fmt = String }: {
  rows: { label: string; value: number; color?: string }[]; fmt?: (n: number) => string;
}) {
  const max = Math.max(1, ...rows.map((r) => r.value));
  return (
    <div className="hbars">
      {rows.map((r, i) => (
        <div key={i} className="hbar-row">
          <span className="hbar-label">{r.label}</span>
          <span className="hbar-track">
            <i style={{ width: `${Math.round((100 * r.value) / max)}%`, background: r.color ?? "var(--green)" }} />
          </span>
          <b className="hbar-val">{fmt(r.value)}</b>
        </div>
      ))}
    </div>
  );
}

/* ---------- halqali indikator (foiz) ---------- */
export function Gauge({ pct, label, color = "var(--green)" }: { pct: number; label?: string; color?: string }) {
  const p = Math.max(0, Math.min(100, pct));
  return (
    <div className="gauge">
      <svg viewBox="0 0 42 42" role="img" aria-label={`${label ?? ""} ${p}%`}>
        <circle className="donut-track" cx="21" cy="21" r="15.915" />
        <circle cx="21" cy="21" r="15.915" fill="none" stroke={color} strokeWidth="4" strokeLinecap="round"
          strokeDasharray={`${p} ${100 - p}`} strokeDashoffset={25} pathLength={100} />
        <text className="donut-center" x="21" y="21.5">{p}%</text>
      </svg>
      {label && <span className="gauge-label muted small">{label}</span>}
    </div>
  );
}

// Grafik o'qi uchun chiroyli yuqori chegara (120000 → 150000)
function niceCeil(n: number): number {
  if (n <= 0) return 1;
  const mag = Math.pow(10, Math.floor(Math.log10(n)));
  const f = n / mag;
  const step = f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10;
  return step * mag;
}
