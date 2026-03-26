<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex items-center justify-between">
      <p class="text-sm font-semibold text-text">Lancamentos recentes</p>
      <span class="chip">Ultimos 6</span>
    </div>
    <div class="mt-4 space-y-3">
      <div
        v-for="entry in entries"
        :key="entry.id"
        class="flex items-center justify-between rounded-xl border border-stroke/60 bg-ink-700/40 px-4 py-3"
      >
        <div>
          <p class="text-sm text-text">{{ entry.description }}</p>
          <p class="text-xs text-muted">
            {{ entry.category || "Sem categoria" }} - {{ formatDateShort(entry.competence_date) }}
          </p>
        </div>
        <div class="text-right">
          <p :class="entry.entry_type === 'income' ? 'text-accent' : 'text-text'" class="text-sm font-semibold">
            {{ formatCurrency(entry.amount) }}
          </p>
          <p class="text-xs text-muted">{{ statusLabel(entry.status) }}</p>
        </div>
      </div>
      <div v-if="entries.length === 0" class="text-xs text-muted">Nenhum lancamento no periodo.</div>
    </div>
  </div>
</template>

<script setup>
import { formatCurrency, formatDateShort } from "../../utils/formatters";

defineProps({
  entries: { type: Array, default: () => [] },
});

function statusLabel(status) {
  const map = {
    pending: "Pendente",
    paid: "Pago",
    received: "Recebido",
    overdue: "Atrasado",
  };
  return map[status] || "Pendente";
}
</script>
