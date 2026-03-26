<template>
  <div>
    <FiltersBar @apply="applyFilters" />

    <div class="mt-6 space-y-6">
      <LoadingState v-if="state.loading" />
      <ErrorState v-else-if="state.error" :message="state.error" @retry="reload" />
      <EmptyState v-else-if="isEmpty" />

      <div v-else class="space-y-6">
        <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          <KpiCard label="Saldo disponivel" :value="formatCurrency(overview.balance)" trend="Saldo atual">
            <template #icon>
              <BaseIcon :path="icons.wallet" class="text-accent" />
            </template>
          </KpiCard>
          <KpiCard label="Total recebido" :value="formatCurrency(overview.total_income)" trend="Receitas">
            <template #icon>
              <BaseIcon :path="icons.trendUp" class="text-accent" />
            </template>
          </KpiCard>
          <KpiCard label="Total a pagar" :value="formatCurrency(overview.total_payable)" trend="Compromissos">
            <template #icon>
              <BaseIcon :path="icons.alert" class="text-accent" />
            </template>
          </KpiCard>
          <KpiCard label="Total a receber" :value="formatCurrency(overview.total_receivable)" trend="Previsto">
            <template #icon>
              <BaseIcon :path="icons.spark" class="text-accent" />
            </template>
          </KpiCard>
        </div>

        <HealthSummary
          :health-status="overview.health_status"
          :top-category="overview.top_category"
          :savings-progress="overview.savings_progress"
        />

        <div class="grid gap-6 xl:grid-cols-2">
          <LineChart :series="series" />
          <DonutChart :items="categories" />
        </div>

        <div class="grid gap-6 xl:grid-cols-[1.4fr_1fr]">
          <RecentTransactions :entries="recentEntries" />
          <div class="space-y-6">
            <InsightsCard :insights="insights" />
            <FixedVariableCard :fixed="fixedVariable.fixed" :variable="fixedVariable.variable" />
            <GoalsCard :goals="goals" />
            <AlertsCard :alerts="alerts" />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted } from "vue";
import { useDashboardStore } from "../stores/useDashboardStore";
import { formatCurrency } from "../utils/formatters";
import BaseIcon from "../components/layout/BaseIcon.vue";
import FiltersBar from "../components/dashboard/FiltersBar.vue";
import KpiCard from "../components/dashboard/KpiCard.vue";
import HealthSummary from "../components/dashboard/HealthSummary.vue";
import InsightsCard from "../components/dashboard/InsightsCard.vue";
import GoalsCard from "../components/dashboard/GoalsCard.vue";
import AlertsCard from "../components/dashboard/AlertsCard.vue";
import FixedVariableCard from "../components/dashboard/FixedVariableCard.vue";
import RecentTransactions from "../components/dashboard/RecentTransactions.vue";
import LineChart from "../components/charts/LineChart.vue";
import DonutChart from "../components/charts/DonutChart.vue";
import LoadingState from "../components/states/LoadingState.vue";
import ErrorState from "../components/states/ErrorState.vue";
import EmptyState from "../components/states/EmptyState.vue";

const { state, loadDashboard } = useDashboardStore();

const overview = computed(() => state.data?.overview || {});
const series = computed(() => state.data?.series || []);
const categories = computed(() => state.data?.categories || []);
const recentEntries = computed(() => state.data?.recent_entries || []);
const goals = computed(() => state.data?.goals || []);
const insights = computed(() => state.data?.insights || []);
const alerts = computed(() => state.data?.alerts || []);
const fixedVariable = computed(() => state.data?.fixed_variable || { fixed: 0, variable: 0 });

const isEmpty = computed(() => {
  return (
    !state.loading &&
    !state.error &&
    state.data &&
    series.value.length === 0 &&
    recentEntries.value.length === 0
  );
});

const icons = {
  wallet: "M4 7.5A2.5 2.5 0 0 1 6.5 5h11A2.5 2.5 0 0 1 20 7.5v9A2.5 2.5 0 0 1 17.5 19h-11A2.5 2.5 0 0 1 4 16.5v-9z",
  trendUp: "M4 15l5-5 4 4 7-7M14 7h6v6",
  alert: "M12 8v4m0 4h.01M4 20h16l-8-16-8 16z",
  spark: "M12 3l2.2 4.6L19 9l-4.2 2.1L12 16l-2.8-4.9L5 9l4.8-1.4L12 3z",
};

function buildDateRange(period) {
  const now = new Date();
  const start = new Date(now);
  const end = new Date(now);

  if (period === "week") {
    const day = now.getDay();
    const diff = (day === 0 ? 6 : day - 1);
    start.setDate(now.getDate() - diff);
    end.setDate(start.getDate() + 6);
  } else if (period === "year") {
    start.setMonth(0, 1);
    end.setMonth(11, 31);
  } else {
    start.setDate(1);
    end.setMonth(now.getMonth() + 1, 0);
  }

  return {
    start_date: start.toISOString().slice(0, 10),
    end_date: end.toISOString().slice(0, 10),
  };
}

function applyFilters(filters) {
  state.filters = filters;
  const range = buildDateRange(filters.period);
  const payload = { ...range };
  if (filters.type && filters.type !== "all") payload.entry_type = filters.type;
  if (filters.status && filters.status !== "all") payload.status = filters.status;
  if (filters.category === "fixed" || filters.category === "variable") {
    payload.fixed_or_variable = filters.category;
  }
  loadDashboard(payload);
}

function reload() {
  const range = buildDateRange(state.filters.period);
  const payload = { ...range };
  if (state.filters.type && state.filters.type !== "all") payload.entry_type = state.filters.type;
  if (state.filters.status && state.filters.status !== "all") payload.status = state.filters.status;
  if (state.filters.category === "fixed" || state.filters.category === "variable") {
    payload.fixed_or_variable = state.filters.category;
  }
  loadDashboard(payload);
}

onMounted(() => {
  const range = buildDateRange(state.filters.period);
  loadDashboard({ ...range });
});
</script>
