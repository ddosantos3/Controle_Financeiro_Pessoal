<template>
  <div class="panel flex flex-wrap items-center gap-3 rounded-2xl px-4 py-3">
    <span class="text-xs uppercase tracking-[0.25em] text-muted">Filtros</span>
    <div class="flex flex-wrap gap-3">
      <select class="rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="localFilters.period">
        <option value="week">Semana</option>
        <option value="month">Mes</option>
        <option value="year">Ano</option>
      </select>
      <select class="rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="localFilters.category">
        <option value="all">Todas categorias</option>
        <option value="fixed">Fixas</option>
        <option value="variable">Esporadicas</option>
      </select>
      <select class="rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="localFilters.status">
        <option value="all">Todos status</option>
        <option value="pending">Pendentes</option>
        <option value="paid">Pagos</option>
        <option value="received">Recebidos</option>
        <option value="overdue">Atrasados</option>
      </select>
      <select class="rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="localFilters.type">
        <option value="all">Todos tipos</option>
        <option value="income">Receitas</option>
        <option value="expense">Despesas</option>
        <option value="payable">A pagar</option>
        <option value="receivable">A receber</option>
      </select>
    </div>
    <button
      class="ml-auto rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
      @click="emitFilters"
    >
      Aplicar
    </button>
  </div>
</template>

<script setup>
import { reactive } from "vue";

const emit = defineEmits(["apply"]);

const localFilters = reactive({
  period: "month",
  category: "all",
  status: "all",
  type: "all",
});

function emitFilters() {
  emit("apply", { ...localFilters });
}
</script>

