import { lazy, Suspense } from "react";
import { Navigate, Route, Routes, useLocation } from "react-router-dom";
import Layout from "./components/Layout";
import { useAuth } from "./auth";
import Home from "./pages/Home";
import CoursePage from "./pages/CoursePage";
import LessonPage from "./pages/LessonPage";
import TopicTestPage from "./pages/TopicTestPage";
import { Forgot, Login, Register, Reset } from "./pages/AuthPages";
import Dashboard from "./pages/Dashboard";

const Admin = lazy(() => import("./pages/Admin"));
const CrmLayout = lazy(() => import("./crm/CrmLayout"));
const CrmHome = lazy(() => import("./crm/CrmHome"));
const CrmRoles = lazy(() => import("./crm/CrmRoles"));
const CrmAudit = lazy(() => import("./crm/CrmAudit"));
const CrmCourses = lazy(() => import("./crm/CrmCourses"));
const CrmGroups = lazy(() => import("./crm/CrmGroups"));
const CrmGroupDetail = lazy(() => import("./crm/CrmGroupDetail"));
const CrmStudents = lazy(() => import("./crm/CrmStudents"));
const CrmTeachers = lazy(() => import("./crm/CrmTeachers"));
const CrmStudentDetail = lazy(() => import("./crm/CrmStudentDetail"));
const CrmAttendance = lazy(() => import("./crm/CrmAttendance"));
const CrmJournal = lazy(() => import("./crm/CrmJournal"));
const CrmPayments = lazy(() => import("./crm/CrmPayments"));
const CrmDebtors = lazy(() => import("./crm/CrmDebtors"));
const CrmSalary = lazy(() => import("./crm/CrmSalary"));
const CrmReports = lazy(() => import("./crm/CrmReports"));
const CrmLeads = lazy(() => import("./crm/CrmLeads"));
const CrmLeadDetail = lazy(() => import("./crm/CrmLeadDetail"));

function Protected({ children, admin = false }: { children: JSX.Element; admin?: boolean }) {
  const { user, ready } = useAuth();
  const loc = useLocation();
  if (!ready) return <p className="center muted">Yuklanmoqda…</p>;
  if (!user) return <Navigate to="/kirish" state={{ from: loc.pathname }} replace />;
  if (admin && user.role !== "admin") return <Navigate to="/" replace />;
  return children;
}

function NotFound() {
  return <div className="page narrow center"><h1>404</h1><p>Bunday sahifa topilmadi.</p></div>;
}

export default function App() {
  return (
    <Layout>
      <Suspense fallback={<p className="center muted">Yuklanmoqda…</p>}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/kurs/:slug" element={<CoursePage />} />
          <Route path="/kurs/:slug/dars/:lessonId" element={<LessonPage />} />
          <Route path="/kurs/:slug/mavzu/:topicId/test" element={<TopicTestPage />} />
          <Route path="/kirish" element={<Login />} />
          <Route path="/royxatdan-otish" element={<Register />} />
          <Route path="/parolni-unutdim" element={<Forgot />} />
          <Route path="/reset" element={<Reset />} />
          <Route path="/kabinet" element={<Protected><Dashboard /></Protected>} />
          <Route path="/admin" element={<Protected admin><Admin /></Protected>} />
          <Route path="/crm" element={<Protected><CrmLayout /></Protected>}>
            <Route index element={<CrmHome />} />
            <Route path="rollar" element={<CrmRoles />} />
            <Route path="jurnal" element={<CrmAudit />} />
            <Route path="kurslar" element={<CrmCourses />} />
            <Route path="guruhlar" element={<CrmGroups />} />
            <Route path="guruhlar/:id" element={<CrmGroupDetail />} />
            <Route path="guruhlar/:id/davomat" element={<CrmJournal />} />
            <Route path="davomat" element={<CrmAttendance />} />
            <Route path="tolovlar" element={<CrmPayments />} />
            <Route path="qarzdorlar" element={<CrmDebtors />} />
            <Route path="maosh" element={<CrmSalary />} />
            <Route path="hisobotlar" element={<CrmReports />} />
            <Route path="arizalar" element={<CrmLeads />} />
            <Route path="arizalar/:id" element={<CrmLeadDetail />} />
            <Route path="oquvchilar" element={<CrmStudents />} />
            <Route path="oquvchilar/:id" element={<CrmStudentDetail />} />
            <Route path="oqituvchilar" element={<CrmTeachers />} />
            <Route path="*" element={<NotFound />} />
          </Route>
          <Route path="*" element={<NotFound />} />
        </Routes>
      </Suspense>
    </Layout>
  );
}
