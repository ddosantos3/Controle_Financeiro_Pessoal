import { createRouter, createWebHistory } from "vue-router";
import DashboardPage from "../pages/DashboardPage.vue";
import TransactionsPage from "../pages/TransactionsPage.vue";
import AnalyticsPage from "../pages/AnalyticsPage.vue";
import CalendarPage from "../pages/CalendarPage.vue";
import SettingsPage from "../pages/SettingsPage.vue";
import LoginPage from "../pages/LoginPage.vue";

const routes = [
  {
    path: "/login",
    name: "login",
    component: LoginPage,
    meta: {
      layout: "auth",
      title: "Acesso seguro",
      subtitle: "Login",
    },
  },
  {
    path: "/",
    name: "dashboard",
    component: DashboardPage,
    meta: {
      title: "Sua vida financeira em foco",
      subtitle: "Resumo",
    },
  },
  {
    path: "/transactions",
    name: "transactions",
    component: TransactionsPage,
    meta: {
      title: "Transacoes e lancamentos",
      subtitle: "Fluxo",
    },
  },
  {
    path: "/analytics",
    name: "analytics",
    component: AnalyticsPage,
    meta: {
      title: "Analises e decisao",
      subtitle: "Insights",
    },
  },
  {
    path: "/calendar",
    name: "calendar",
    component: CalendarPage,
    meta: {
      title: "Calendario financeiro",
      subtitle: "Agenda",
    },
  },
  {
    path: "/settings",
    name: "settings",
    component: SettingsPage,
    meta: {
      title: "Ajustes e configuracoes",
      subtitle: "Preferencias",
    },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

const authRequired = import.meta.env.VITE_AUTH_REQUIRED === "true";

router.beforeEach((to) => {
  if (!authRequired) return true;
  const token = localStorage.getItem("auth_token");
  if (!token && to.name !== "login") {
    return { name: "login" };
  }
  if (token && to.name === "login") {
    return { name: "dashboard" };
  }
  return true;
});

export default router;
