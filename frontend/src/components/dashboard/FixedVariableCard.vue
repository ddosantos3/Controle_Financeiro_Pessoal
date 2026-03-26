<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex items-center justify-between">
      <p class="text-sm font-semibold text-text">Fixas vs Esporadicas</p>
      <span class="chip">Comparativo</span>
    </div>
    <div class="mt-4">
      <div class="flex items-center justify-between text-sm">
        <span class="text-muted">Fixas</span>
        <span class="text-text">{{ formatCurrency(fixed) }}</span>
      </div>
      <div class="mt-2 h-2 w-full rounded-full bg-ink-700/70">
        <div class="h-2 rounded-full bg-accent" :style="{ width: `${fixedPercent}%` }"></div>
      </div>
      <div class="mt-4 flex items-center justify-between text-sm">
        <span class="text-muted">Esporadicas</span>
        <span class="text-text">{{ formatCurrency(variable) }}</span>
      </div>
      <div class="mt-2 h-2 w-full rounded-full bg-ink-700/70">
        <div class="h-2 rounded-full bg-tealMuted" :style="{ width: `${variablePercent}%` }"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";
import { formatCurrency } from "../../utils/formatters";

const props = defineProps({
  fixed: { type: Number, default: 0 },
  variable: { type: Number, default: 0 },
});

const total = computed(() => props.fixed + props.variable);
const fixedPercent = computed(() => (total.value > 0 ? (props.fixed / total.value) * 100 : 0));
const variablePercent = computed(() => (total.value > 0 ? (props.variable / total.value) * 100 : 0));
</script>
