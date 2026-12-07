import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { onUser, restore, type User } from "./api";

type Ctx = { user: User | null; ready: boolean };
const AuthCtx = createContext<Ctx>({ user: null, ready: false });

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [ready, setReady] = useState(false);
  useEffect(() => {
    const off = onUser(setUser);
    restore().then((u) => { setUser(u); setReady(true); }).catch(() => setReady(true));
    return off;
  }, []);
  return <AuthCtx.Provider value={{ user, ready }}>{children}</AuthCtx.Provider>;
}
export const useAuth = () => useContext(AuthCtx);
