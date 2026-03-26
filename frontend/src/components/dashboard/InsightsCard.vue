<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex items-center justify-between">
      <p class="text-sm font-semibold text-text">Insights automaticos</p>
      <span class="chip">AI</span>
    </div>
    <div class="mt-4 space-y-3">
      <div
        v-for="insight in insights"
        :key="insight.title"
        class="rounded-xl border border-stroke/60 bg-ink-700/40 p-4"
      >
        <p :class="insight.type === 'warning' ? 'text-warning' : 'text-accent'" class="text-sm font-medium">
          {{ insight.title }}
        </p>
        <p class="mt-1 text-xs text-muted">{{ insight.detail }}</p>
      </div>
      <div v-if="insights.length === 0" class="text-xs text-muted">Nenhum insight no periodo.</div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  insights: { type: Array, default: () => [] },
});
</script>
