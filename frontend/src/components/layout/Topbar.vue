<template>
  <div class="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
    <div>
      <p class="text-sm uppercase tracking-[0.3em] text-muted">{{ subtitle }}</p>
      <h1 class="mt-2 text-3xl font-semibold text-text">{{ title }}</h1>
    </div>
    <div class="flex flex-col items-end gap-2 sm:flex-row sm:items-center">
      <div class="panel flex items-center gap-3 rounded-2xl px-4 py-3">
        <BaseIcon :path="icons.search" class="text-muted" />
        <input
          class="w-56 bg-transparent text-sm text-text placeholder:text-muted focus:outline-none"
          placeholder="Buscar transacoes"
          aria-label="Buscar transacoes"
        />
      </div>
      <div class="panel flex items-center gap-3 rounded-2xl px-4 py-3">
        <div class="h-9 w-9 rounded-xl bg-accent/20"></div>
        <div>
          <p class="text-sm font-medium text-text">Douglas</p>
          <p class="text-xs text-muted">Plano Platinum</p>
        </div>
      </div>
      <button
        class="rounded-lg border border-stroke/60 px-3 py-2 text-xs text-muted transition hover:border-accent hover:text-accent"
        @click="handleLogout"
      >
        Sair
      </button>
    </div>
  </div>
</template>

<script setup>
import BaseIcon from "./BaseIcon.vue";
import { computed } from "vue";
import { useRoute, useRouter } from "vue-router";
import { useAuthStore } from "../../stores/useAuthStore";

const icons = {
  search: "M11 18a7 7 0 1 1 0-14 7 7 0 0 1 0 14zm6-1 4 4",
};

const route = useRoute();
const router = useRouter();
const auth = useAuthStore();
const title = computed(() => route.meta.title || "Dashboard financeiro");
const subtitle = computed(() => route.meta.subtitle || "Resumo");

function handleLogout() {
  auth.logout();
  router.push({ name: "login" });
}
</script>
