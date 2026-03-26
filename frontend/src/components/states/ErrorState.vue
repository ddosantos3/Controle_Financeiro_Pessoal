<template>
  <div class="panel flex flex-col items-center justify-center gap-4 rounded-2xl p-10 text-center">
    <p class="text-sm text-warning">{{ message }}</p>
    <button class="rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast" @click="$emit('retry')">
      Tentar novamente
    </button>
  </div>
</template>

<script setup>
defineProps({
  message: { type: String, default: "Falha ao carregar dados" },
});
defineEmits(["retry"]);
</script>

