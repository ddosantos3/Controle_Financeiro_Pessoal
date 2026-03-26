<template>
  <div class="space-y-6">
    <div class="panel flex flex-col gap-4 rounded-2xl p-5">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <p class="text-sm font-semibold text-text">Filtros de analise</p>
          <p class="text-xs text-muted">Defina o periodo, status e tipo de lancamento</p>
        </div>
        <button
          class="rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
          @click="loadAnalytics"
        >
          Aplicar filtros
        </button>
      </div>
      <div class="grid gap-3 md:grid-cols-2 xl:grid-cols-6">
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Data inicio</label>
          <input class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" type="date" v-model="filters.start_date" />
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Data fim</label>
          <input class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" type="date" v-model="filters.end_date" />
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Tipo</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.entry_type">
            <option value="">Todos tipos</option>
            <option value="income">Receita</option>
            <option value="expense">Despesa</option>
            <option value="payable">A pagar</option>
            <option value="receivable">A receber</option>
          </select>
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Status</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.status">
            <option value="">Todos status</option>
            <option value="pending">Pendente</option>
            <option value="paid">Pago</option>
            <option value="received">Recebido</option>
            <option value="overdue">Atrasado</option>
          </select>
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Fixas</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.fixed_or_variable">
            <option value="">Fixas e esporadicas</option>
            <option value="fixed">Fixas</option>
            <option value="variable">Esporadicas</option>
          </select>
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Categoria</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.category_id">
            <option value="">Todas categorias</option>
            <option v-for="category in categoryOptions" :key="category.id" :value="category.id">{{ category.name }}</option>
          </select>
        </div>
      </div>
    </div>

    <LoadingState v-if="loading" />
    <ErrorState v-else-if="error" :message="error" @retry="loadAnalytics" />
    <EmptyState v-else-if="isEmpty" />

    <div v-else class="space-y-6">
      <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-5">
        <KpiCard label="Saldo atual" :value="formatCurrency(overview.balance)" trend="Disponivel">
          <template #icon>
            <BaseIcon :path="icons.wallet" class="text-accent" />
          </template>
        </KpiCard>
        <KpiCard label="Total receitas" :value="formatCurrency(overview.total_income)" trend="Entradas">
          <template #icon>
            <BaseIcon :path="icons.trendUp" class="text-accent" />
          </template>
        </KpiCard>
        <KpiCard label="Total despesas" :value="formatCurrency(overview.total_expense)" trend="Saidas">
          <template #icon>
            <BaseIcon :path="icons.trendDown" class="text-accent" />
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
        <div class="panel rounded-2xl p-5">
          <div class="flex items-center justify-between">
            <p class="text-sm font-semibold text-text">Ranking de gastos</p>
            <span class="chip">Top categorias</span>
          </div>
          <div class="mt-4 space-y-3">
            <div
              v-for="item in rankedCategories"
              :key="item.name"
              class="flex items-center justify-between rounded-xl border border-stroke/60 bg-ink-700/40 px-4 py-3"
            >
              <div class="flex items-center gap-3">
                <span class="h-3 w-3 rounded-full" :style="{ backgroundColor: item.color || '#00F668' }"></span>
                <div>
                  <p class="text-sm text-text">{{ item.name }}</p>
                  <p class="text-xs text-muted">{{ item.percent }}% do gasto</p>
                </div>
              </div>
              <p class="text-sm font-semibold text-text">{{ formatCurrency(item.value) }}</p>
            </div>
            <div v-if="rankedCategories.length === 0" class="text-xs text-muted">Sem dados de categoria.</div>
          </div>
        </div>

        <div class="space-y-6">
          <InsightsCard :insights="insights" />
          <FixedVariableCard :fixed="fixedVariable.fixed" :variable="fixedVariable.variable" />
          <AlertsCard :alerts="alerts" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, reactive, ref } from "vue";
import { fetchDashboard } from "../api/dashboard";
import { fetchCategories } from "../api/categories";
import { formatCurrency } from "../utils/formatters";
import BaseIcon from "../components/layout/BaseIcon.vue";
import KpiCard from "../components/dashboard/KpiCard.vue";
import HealthSummary from "../components/dashboard/HealthSummary.vue";
import InsightsCard from "../components/dashboard/InsightsCard.vue";
import FixedVariableCard from "../components/dashboard/FixedVariableCard.vue";
import AlertsCard from "../components/dashboard/AlertsCard.vue";
import LineChart from "../components/charts/LineChart.vue";
import DonutChart from "../components/charts/DonutChart.vue";
import LoadingState from "../components/states/LoadingState.vue";
import ErrorState from "../components/states/ErrorState.vue";
import EmptyState from "../components/states/EmptyState.vue";

const loading = ref(false);
const error = ref(null);
const data = ref(null);
const categoryOptions = ref([]);

const filters = reactive({
  start_date: new Date(new Date().setDate(1)).toISOString().slice(0, 10),
  end_date: new Date(new Date().setMonth(new Date().getMonth() + 1, 0)).toISOString().slice(0, 10),
  entry_type: "",
  status: "",
  fixed_or_variable: "",
  category_id: "",
});

const overview = computed(() =>
  data.value?.overview || {
    total_income: 0,
    total_expense: 0,
    total_payable: 0,
    total_receivable: 0,
    balance: 0,
    savings_progress: 0,
    top_category: "",
    health_status: "moderada",
  }
);
const series = computed(() => data.value?.series || []);
const categories = computed(() => data.value?.categories || []);
const insights = computed(() => data.value?.insights || []);
const fixedVariable = computed(() => data.value?.fixed_variable || { fixed: 0, variable: 0 });
const alerts = computed(() => data.value?.alerts || []);

const isEmpty = computed(() => {
  return !loading.value && !error.value && data.value && series.value.length === 0 && categories.value.length === 0;
});

const rankedCategories = computed(() => {
  const total = categories.value.reduce((sum, item) => sum + Number(item.value || 0), 0);
  return categories.value.map((item) => ({
    ...item,
    percent: total > 0 ? Math.round((Number(item.value || 0) / total) * 100) : 0,
  }));
});

const icons = {
  wallet: "M4 7.5A2.5 2.5 0 0 1 6.5 5h11A2.5 2.5 0 0 1 20 7.5v9A2.5 2.5 0 0 1 17.5 19h-11A2.5 2.5 0 0 1 4 16.5v-9z",
  trendUp: "M4 15l5-5 4 4 7-7M14 7h6v6",
  trendDown: "M4 9l5 5 4-4 7 7M20 13V7h-6",
  alert: "M12 8v4m0 4h.01M4 20h16l-8-16-8 16z",
  spark: "M12 3l2.2 4.6L19 9l-4.2 2.1L12 16l-2.8-4.9L5 9l4.8-1.4L12 3z",
};

function buildPayload() {
  const payload = {
    start_date: filters.start_date,
    end_date: filters.end_date,
  };
  if (filters.entry_type) payload.entry_type = filters.entry_type;
  if (filters.status) payload.status = filters.status;
  if (filters.fixed_or_variable) payload.fixed_or_variable = filters.fixed_or_variable;
  if (filters.category_id) payload.category_id = filters.category_id;
  return payload;
}

async function loadCategories() {
  try {
    categoryOptions.value = await fetchCategories();
  } catch (err) {
    error.value = err instanceof Error ? err.message : "Erro ao carregar categorias";
  }
}

async function loadAnalytics() {
  loading.value = true;
  error.value = null;
  try {
    data.value = await fetchDashboard(buildPayload());
  } catch (err) {
    error.value = err instanceof Error ? err.message : "Erro ao carregar analises";
  } finally {
    loading.value = false;
  }
}

onMounted(async () => {
  await loadCategories();
  await loadAnalytics();
});
</script>
