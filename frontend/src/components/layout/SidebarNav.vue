<template>
  <aside
    class="relative hidden h-full w-64 flex-col gap-10 bg-gradient-to-b from-ink-800/70 via-ink-800/45 to-transparent px-6 py-8 backdrop-blur-2xl lg:flex"
  >
    <div class="pointer-events-none absolute inset-x-0 bottom-0 h-24 bg-gradient-to-b from-transparent to-ink-900"></div>
    <div class="flex items-center gap-3">
      <div class="flex h-10 w-10 items-center justify-center rounded-2xl bg-accent/15 text-accent shadow-glow">
        <BaseIcon :path="icons.spark" class="text-accent" />
      </div>
      <div>
        <p class="text-lg font-semibold text-text">Controle Financeiro</p>
        <p class="text-xs uppercase tracking-[0.3em] text-muted">Dashboard</p>
      </div>
    </div>

    <nav class="flex flex-col gap-3">
      <RouterLink
        v-for="item in navItems"
        :key="item.label"
        :to="item.to"
        class="flex items-center gap-3 rounded-2xl px-4 py-3 text-sm transition hover:-translate-y-0.5 hover:bg-surface/70"
        :class="isActive(item) ? 'bg-surface/80 text-text shadow-glow' : 'text-muted'"
      >
        <BaseIcon :path="item.icon" :icon-class="isActive(item) ? 'text-accent' : 'text-muted'" />
        <span>{{ item.label }}</span>
      </RouterLink>
    </nav>

    <div class="mt-auto rounded-2xl border border-stroke/60 bg-surface/80 p-4">
      <p class="text-sm text-text">Meta do trimestre</p>
      <div v-if="goalSummary">
        <p class="mt-2 text-xl font-semibold text-accent">{{ formatCurrency(goalSummary.totalTarget) }}</p>
        <p class="mt-1 text-xs text-muted">{{ Math.round(goalSummary.progress * 100) }}% atingido</p>
        <div class="mt-3 h-2 w-full rounded-full bg-ink-700">
          <div class="h-2 rounded-full bg-accent" :style="{ width: `${Math.round(goalSummary.progress * 100)}%` }"></div>
        </div>
      </div>
      <div v-else class="mt-2 text-xs text-muted">Sem metas cadastradas</div>
    </div>
  </aside>
</template>

<script setup>
import BaseIcon from "./BaseIcon.vue";
import { computed, onMounted } from "vue";
import { useRoute } from "vue-router";
import { formatCurrency } from "../../utils/formatters";
import { useGoalsStore } from "../../stores/useGoalsStore";

const icons = {
  spark: "M12 3l2.2 4.6L19 9l-4.2 2.1L12 16l-2.8-4.9L5 9l4.8-1.4L12 3z",
  home: "M4 10.5l8-6 8 6v8.5a1.5 1.5 0 0 1-1.5 1.5H5.5A1.5 1.5 0 0 1 4 19v-8.5z",
  wallet: "M4 7.5A2.5 2.5 0 0 1 6.5 5h11A2.5 2.5 0 0 1 20 7.5v9A2.5 2.5 0 0 1 17.5 19h-11A2.5 2.5 0 0 1 4 16.5v-9z",
  analytics: "M4 17h16M6 15V9M12 15V6M18 15v-4",
  calendar: "M7 4v3M17 4v3M4 9h16M6 13h4M6 16h6",
  settings: "M12 8.5a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7zM4 12h2M18 12h2M12 4v2M12 18v2",
};

const navItems = [
  { label: "Overview", icon: icons.home, to: "/", name: "dashboard" },
  { label: "Transacoes", icon: icons.wallet, to: "/transactions", name: "transactions" },
  { label: "Analises", icon: icons.analytics, to: "/analytics", name: "analytics" },
  { label: "Calendario", icon: icons.calendar, to: "/calendar", name: "calendar" },
  { label: "Ajustes", icon: icons.settings, to: "/settings", name: "settings" },
];

const route = useRoute();
const { state, loadGoals } = useGoalsStore();

const goalSummary = computed(() => {
  if (!state.goals.length) return null;
  const totalTarget = state.goals.reduce((sum, goal) => sum + Number(goal.target_amount || 0), 0);
  const totalCurrent = state.goals.reduce((sum, goal) => sum + Number(goal.current_amount || 0), 0);
  if (totalTarget <= 0) return null;
  return {
    totalTarget,
    totalCurrent,
    progress: Math.min(totalCurrent / totalTarget, 1),
  };
});

function isActive(item) {
  return route.name === item.name;
}

onMounted(() => {
  loadGoals();
});
</script>
