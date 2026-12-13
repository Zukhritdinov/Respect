// CRM menyusi: har bo'lim qaysi huquq bilan ko'rinadi va qaysi bosqichda ochiladi (docs/CRM_REJA.md).
// Huquqni server ham tekshiradi — bu yerda faqat menyuni rolga moslash.
// Tugagan bosqich: shu bosqichgacha bo'lgan bo'limlar ochiq, keyingilari "N-bosqich" bilan yopiq turadi.
export const DONE_PHASE = 7;

export type MenuItem = { to: string; label: string; perm: string; phase: number; group: string };

export const MENU: MenuItem[] = [
  { to: "/crm", label: "Bosh panel", perm: "crm.view", phase: 0, group: "Umumiy" },
  { to: "/crm/arizalar", label: "Arizalar", perm: "leads.manage", phase: 4, group: "O'quv jarayoni" },
  { to: "/crm/oquvchilar", label: "O'quvchilar", perm: "students.manage", phase: 1, group: "O'quv jarayoni" },
  { to: "/crm/oqituvchilar", label: "O'qituvchilar", perm: "teachers.manage", phase: 1, group: "O'quv jarayoni" },
  { to: "/crm/kurslar", label: "Kurslar va xonalar", perm: "groups.manage", phase: 1, group: "O'quv jarayoni" },
  { to: "/crm/guruhlar", label: "Guruhlar", perm: "groups.view", phase: 1, group: "O'quv jarayoni" },
  { to: "/crm/davomat", label: "Davomat", perm: "attendance.view", phase: 2, group: "O'quv jarayoni" },
  { to: "/crm/tolovlar", label: "To'lovlar", perm: "payments.accept", phase: 3, group: "Moliya" },
  { to: "/crm/qarzdorlar", label: "Qarzdorlar", perm: "debts.view", phase: 3, group: "Moliya" },
  { to: "/crm/maosh", label: "Maosh", perm: "salary.view_own", phase: 5, group: "Moliya" },
  { to: "/crm/hisobotlar", label: "Hisobotlar", perm: "reports.view", phase: 7, group: "Boshqaruv" },
  { to: "/crm/rollar", label: "Foydalanuvchilar va rollar", perm: "roles.manage", phase: 0, group: "Boshqaruv" },
  { to: "/crm/jurnal", label: "O'zgarishlar jurnali", perm: "audit.view", phase: 0, group: "Boshqaruv" },
];

export const ROLE_NAMES: Record<string, string> = {
  admin: "Direktor", manager: "Menejer", teacher: "O'qituvchi", parent: "Ota-ona", student: "O'quvchi",
};

export const ACTION_NAMES: Record<string, string> = {
  "roles.update": "Rollar o'zgartirildi",
  "user.block": "Bloklandi",
  "user.unblock": "Blokdan chiqarildi",
  "course.create": "Kurs qo'shildi",
  "course.update": "Kurs o'zgartirildi",
  "room.create": "Xona qo'shildi",
  "room.update": "Xona o'zgartirildi",
  "group.create": "Guruh ochildi",
  "group.update": "Guruh o'zgartirildi",
  "student.create": "O'quvchi qo'shildi",
  "student.update": "O'quvchi ma'lumoti o'zgardi",
  "enrollment.create": "Guruhga yozildi",
  "enrollment.leave": "Guruhdan chiqdi",
  "attendance.save": "Davomat belgilandi",
  "lesson.cancel": "Dars bekor qilindi",
  "payment.create": "To'lov qabul qilindi",
  "payment.void": "To'lov bekor qilindi",
  "discount.update": "Chegirma o'zgardi",
  "lead.create": "Ariza tushdi",
  "lead.update": "Ariza o'zgardi",
  "lead.convert": "Ariza o'quvchiga aylandi",
  "salary.rate": "Maosh foizi o'zgardi",
  "salary.payout": "Maosh to'landi",
  "parent.link": "Ota-ona biriktirildi",
  "parent.unlink": "Ota-ona ajratildi",
};
