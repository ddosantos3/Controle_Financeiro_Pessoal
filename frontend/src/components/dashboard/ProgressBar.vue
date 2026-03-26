<template>
  <div class="h-2 w-full rounded-full bg-ink-700/70">
    <div class="h-2 rounded-full bg-accent" :style="{ width: `${progress}%` }"></div>
  </div>
</template>

<script setup>
defineProps({
  progress: { type: Number, default: 0 },
});
</script>
