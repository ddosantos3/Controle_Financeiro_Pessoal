<template>
  <div class="space-y-6">
    <div class="panel flex flex-wrap items-center justify-between gap-4 rounded-2xl p-5">
      <div>
        <p class="text-sm font-semibold text-text">Calendario financeiro</p>
        <p class="text-xs text-muted">Vencimentos e recebimentos do mes</p>
      </div>
      <div class="flex items-end gap-3">
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Mes de referencia</label>
          <input class="mt-2 rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" type="month" v-model="month" />
        </div>
        <button
          class="rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
          @click="loadEntries"
        >
          Atualizar
        </button>
      </div>
    </div>

    <div v-if="loading" class="panel rounded-2xl p-6 text-xs text-muted">Carregando agenda...</div>
    <div v-else-if="error" class="panel rounded-2xl p-6 text-xs text-warning">{{ error }}</div>

    <div v-else class="space-y-4">
      <div
        v-for="group in groupedEntries"
        :key="group.date"
        class="panel rounded-2xl p-5"
      >
        <p class="text-sm font-semibold text-text">{{ group.date }}</p>
        <div class="mt-3 space-y-3">
          <div
            v-for="entry in group.items"
            :key="entry.id"
            class="flex items-center justify-between rounded-xl border border-stroke/60 bg-ink-700/40 px-4 py-3"
          >
            <div>
              <p class="text-sm text-text">{{ entry.description }}</p>
              <p class="text-xs text-muted">
                {{ typeLabel(entry.entry_type) }} - {{ statusLabel(entry.status) }}
              </p>
            </div>
            <p :class="entry.entry_type === 'income' ? 'text-accent' : 'text-text'" class="text-sm font-semibold">
              {{ formatCurrency(entry.amount) }}
            </p>
          </div>
        </div>
      </div>
      <div v-if="groupedEntries.length === 0" class="panel rounded-2xl p-6 text-xs text-muted">
        Nenhum vencimento no mes selecionado.
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from "vue";
import { fetchEntries } from "../api/entries";
import { formatCurrency } from "../utils/formatters";

const loading = ref(false);
const error = ref(null);
const entries = ref([]);
const month = ref(new Date().toISOString().slice(0, 7));

const groupedEntries = computed(() => {
  const map = new Map();
  entries.value.forEach((entry) => {
    const dueDate = entry.due_date || entry.competence_date;
    if (!dueDate) return;
    if (!map.has(dueDate)) map.set(dueDate, []);
    map.get(dueDate).push(entry);
  });
  return Array.from(map.entries())
    .sort((a, b) => a[0].localeCompare(b[0]))
    .map(([date, items]) => ({ date, items }));
});

function buildRangeFromMonth(value) {
  const [year, monthValue] = value.split("-").map(Number);
  const start = new Date(year, monthValue - 1, 1);
  const end = new Date(year, monthValue, 0);
  return {
    start_date: start.toISOString().slice(0, 10),
    end_date: end.toISOString().slice(0, 10),
  };
}

function statusLabel(status) {
  const map = {
    pending: "Pendente",
    paid: "Pago",
    received: "Recebido",
    overdue: "Atrasado",
  };
  return map[status] || "Pendente";
}

function typeLabel(value) {
  const map = {
    income: "Receita",
    expense: "Despesa",
    payable: "A pagar",
    receivable: "A receber",
  };
  return map[value] || "Despesa";
}

async function loadEntries() {
  loading.value = true;
  error.value = null;
  try {
    const range = buildRangeFromMonth(month.value);
    entries.value = await fetchEntries(range);
  } catch (err) {
    error.value = err instanceof Error ? err.message : "Erro ao carregar calendario";
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  loadEntries();
});
</script>

