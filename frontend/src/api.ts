// Server bilan aloqa: token saqlash, 401 bo'lsa avtomatik yangilash.
export type User = { id: number; username: string; email: string; role: "student" | "admin" };
type AuthOut = { access_token: string; refresh_token: string; user: User };

const KEY = "rs_tokens";
let access: string | null = null;

function loadRefresh(): string | null {
  try { return localStorage.getItem(KEY); } catch { return null; }
}
function saveRefresh(t: string | null) {
  try { t ? localStorage.setItem(KEY, t) : localStorage.removeItem(KEY); } catch { /* private rejim */ }
}

export class ApiError extends Error {
  constructor(public status: number, message: string) { super(message); }
}

function message(data: unknown, status: number): string {
  const d = (data as { detail?: unknown } | null)?.detail;
  if (typeof d === "string") return d;
  if (Array.isArray(d) && d[0]?.msg) return String(d[0].msg).replace("String", "Qiymat");
  return `Xatolik (${status})`;
}

async function raw(path: string, init: RequestInit = {}, token = access): Promise<Response> {
  const headers = new Headers(init.headers);
  if (init.body) headers.set("Content-Type", "application/json");
  if (token) headers.set("Authorization", `Bearer ${token}`);
  return fetch(`/api${path}`, { ...init, headers });
}

let refreshing: Promise<boolean> | null = null;
export function refreshSession(): Promise<boolean> {
  refreshing ??= (async () => {
    const rt = loadRefresh();
    if (!rt) return false;
    const r = await raw("/auth/refresh", { method: "POST", body: JSON.stringify({ refresh_token: rt }) }, null);
    if (!r.ok) { setSession(null); return false; }
    setSession(await r.json());
    return true;
  })().finally(() => { refreshing = null; });
  return refreshing;
}

export function setSession(a: AuthOut | null) {
  access = a?.access_token ?? null;
  saveRefresh(a?.refresh_token ?? null);
  listeners.forEach((l) => l(a?.user ?? null));
}
const listeners = new Set<(u: User | null) => void>();
export const onUser = (fn: (u: User | null) => void) => { listeners.add(fn); return () => { listeners.delete(fn); }; };

export async function api<T>(path: string, init: RequestInit = {}): Promise<T> {
  let r = await raw(path, init);
  if (r.status === 401 && loadRefresh() && !path.startsWith("/auth/")) {
    if (await refreshSession()) r = await raw(path, init);
  }
  const text = await r.text();
  const data = text ? JSON.parse(text) : null;
  if (!r.ok) throw new ApiError(r.status, message(data, r.status));
  return data as T;
}
export const post = <T,>(path: string, body: unknown) => api<T>(path, { method: "POST", body: JSON.stringify(body) });

export async function login(loginName: string, password: string) {
  const a = await post<AuthOut>("/auth/login", { login: loginName, password });
  setSession(a); return a.user;
}
export async function register(username: string, email: string, password: string) {
  const a = await post<AuthOut>("/auth/register", { username, email, password });
  setSession(a); return a.user;
}
export async function logout() {
  const rt = loadRefresh();
  if (rt) await post("/auth/logout", { refresh_token: rt }).catch(() => {});
  setSession(null);
}
export async function restore(): Promise<User | null> {
  if (!loadRefresh()) return null;
  return (await refreshSession()) ? await api<User>("/auth/me") : null;
}

// ---- turlar ----
export type Course = { slug: string; title: string; icon: string; color: string; status: "ready" | "soon"; description: string };
export type LessonRef = { id: string; title: string; quiz: number; exercises: number; sections?: number };
export type Topic = { group?: string; id: number; title: string; emoji: string; description: string; lessons: LessonRef[]; homework: string };
export type CourseFull = Course & { topics: Topic[] };
export type Lesson = {
  id: string; topic: number; title: string; html: string; has_init: boolean;
  exercises: string[]; exercise_kinds?: string[]; interactive?: boolean; quiz_count: number; prev: string | null; next: string | null;
};
export type QuizQ = { key: string; q: string; options: string[] };
export type QuizStart = { seed: string; sig: string; questions: QuizQ[] };
export type QuizResult = {
  score: number; total: number; saved: boolean;
  results: { key: string; selected: number | null; correct: boolean; correct_index: number; explanation?: string | null }[];
};
export type TopicProgress = {
  id: number; title: string; emoji: string; lessons_total: number; lessons_done: number;
  questions_total: number; answered: number; correct: number; accuracy: number | null;
  status: "not_started" | "started" | "mastered" | "partial" | "review";
};
export type CourseProgress = {
  slug: string; title: string; total_lessons: number; completed_lessons: number; percent: number;
  completed_ids: string[]; topics: TopicProgress[];
};
export type Progress = {
  courses: CourseProgress[];
  review_topics: { course: string; topic_id: number; title: string; accuracy: number }[];
  recent_attempts: { id: number; course: string; topic_id: number; lesson_id: string | null; score: number; total: number; created_at: string }[];
};
export const STATUS_LABEL: Record<TopicProgress["status"], string> = {
  not_started: "Boshlanmagan", started: "Boshlangan", mastered: "O'zlashtirilgan ✅",
  partial: "Qisman", review: "Takrorlash kerak 🔁",
};
