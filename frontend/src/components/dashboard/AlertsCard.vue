<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex items-center justify-between">
      <p class="text-sm font-semibold text-text">Alertas</p>
      <span class="chip">Vencimentos</span>
    </div>
    <div class="mt-4 space-y-3">
      <div
        v-for="alert in alerts"
        :key="alert.title"
        class="flex items-center justify-between rounded-xl border border-stroke/60 bg-ink-700/40 px-4 py-3"
      >
        <div>
          <p class="text-sm text-text">{{ alert.title }}</p>
          <p class="text-xs text-muted">{{ alert.due_date || "-" }}</p>
        </div>
        <span
          class="rounded-full px-3 py-1 text-xs uppercase tracking-[0.2em]"
          :class="alert.severity === 'overdue' ? 'bg-warning/20 text-warning' : 'bg-accent/15 text-accent'"
        >
          {{ alert.severity === "overdue" ? "Atrasado" : "Proximo" }}
        </span>
      </div>
      <div v-if="alerts.length === 0" class="text-xs text-muted">Sem alertas no periodo.</div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  alerts: { type: Array, default: () => [] },
});
</script>
