<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex flex-wrap items-center justify-between gap-6">
      <div>
        <p class="text-xs uppercase tracking-[0.3em] text-muted">Saude financeira</p>
        <p class="mt-2 text-2xl font-semibold text-text">{{ healthLabel }}</p>
        <p class="mt-1 text-xs text-muted">Categoria mais forte: {{ topCategory || "N/A" }}</p>
      </div>
      <div class="min-w-[220px]">
        <p class="text-xs uppercase tracking-[0.3em] text-muted">Progresso de economia</p>
        <p class="mt-2 text-xl font-semibold text-accent">{{ Math.round(savingsProgress * 100) }}%</p>
        <div class="mt-3 h-2 w-full rounded-full bg-ink-700/70">
          <div class="h-2 rounded-full bg-accent" :style="{ width: `${Math.round(savingsProgress * 100)}%` }"></div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";

const props = defineProps({
  healthStatus: { type: String, default: "moderada" },
  topCategory: { type: String, default: "" },
  savingsProgress: { type: Number, default: 0 },
});

const healthLabel = computed(() => {
  const map = {
    boa: "Boa",
    moderada: "Moderada",
    em_risco: "Em risco",
  };
  return map[props.healthStatus] || "Moderada";
});
</script>
