<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex items-center justify-between">
      <p class="text-sm font-semibold text-text">Metas financeiras</p>
      <span class="chip">Progresso</span>
    </div>
    <div class="mt-4 space-y-4">
      <div v-for="goal in goals" :key="goal.id" class="rounded-xl border border-stroke/60 bg-ink-700/40 p-4">
        <div class="flex items-center justify-between">
          <p class="text-sm text-text">{{ goal.title }}</p>
          <p class="text-xs text-muted">{{ formatCurrency(goal.current_amount) }} / {{ formatCurrency(goal.target_amount) }}</p>
        </div>
        <div class="mt-3">
          <ProgressBar :progress="progress(goal)" />
        </div>
      </div>
      <div v-if="goals.length === 0" class="text-xs text-muted">Nenhuma meta cadastrada.</div>
    </div>
  </div>
</template>

<script setup>
import ProgressBar from "./ProgressBar.vue";
import { formatCurrency } from "../../utils/formatters";

defineProps({
  goals: { type: Array, default: () => [] },
});

function progress(goal) {
  if (!goal || !goal.target_amount) return 0;
  return Math.min((goal.current_amount / goal.target_amount) * 100, 100);
}
</script>
