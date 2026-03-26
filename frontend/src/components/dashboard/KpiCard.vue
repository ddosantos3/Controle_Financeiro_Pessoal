<template>
  <div
    v-motion
    :initial="{ opacity: 0, y: 16 }"
    :enter="{ opacity: 1, y: 0 }"
    class="panel relative overflow-hidden rounded-2xl p-5"
  >
    <div class="absolute right-0 top-0 h-24 w-24 rounded-full bg-accent/10 blur-2xl"></div>
    <div class="flex items-center justify-between">
      <p class="text-xs uppercase tracking-[0.3em] text-muted">{{ label }}</p>
      <div class="flex h-9 w-9 items-center justify-center rounded-xl bg-accent/15 text-accent">
        <slot name="icon" />
      </div>
    </div>
    <div class="mt-4 flex items-end justify-between">
      <p class="text-2xl font-semibold text-text">{{ value }}</p>
      <span class="text-xs text-accent">{{ trend }}</span>
    </div>
  </div>
</template>

<script setup>
defineProps({
  label: String,
  value: String,
  trend: String,
});
</script>
