<template>
  <svg
    :width="size"
    :height="size"
    :viewBox="viewBox"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
    :class="iconClass"
  >
    <path :d="path" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
  </svg>
</template>

<script setup>
const props = defineProps({
  path: { type: String, required: true },
  size: { type: Number, default: 20 },
  viewBox: { type: String, default: "0 0 24 24" },
  iconClass: { type: String, default: "text-muted" },
});
</script>
