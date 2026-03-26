<template>
  <div class="min-h-screen px-6 py-12">
    <div class="mx-auto max-w-md">
      <div class="panel rounded-2xl p-8">
        <div class="flex items-center gap-3">
          <div class="flex h-11 w-11 items-center justify-center rounded-2xl bg-accent/15 text-accent shadow-glow">
            <BaseIcon :path="icons.lock" class="text-accent" />
          </div>
          <div>
            <p class="text-sm uppercase tracking-[0.3em] text-muted">Acesso</p>
            <h1 class="mt-1 text-2xl font-semibold text-text">Login</h1>
          </div>
        </div>

        <form class="mt-6 space-y-4" @submit.prevent="submit">
          <div>
            <label class="text-xs uppercase tracking-[0.2em] text-muted">Email</label>
            <input
              class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
              type="email"
              v-model="form.email"
              placeholder="seu@email.com"
            />
          </div>
          <div>
            <label class="text-xs uppercase tracking-[0.2em] text-muted">Senha</label>
            <input
              class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
              type="password"
              v-model="form.password"
              placeholder="Sua senha"
            />
          </div>
          <div v-if="auth.state.error" class="text-xs text-warning">{{ auth.state.error }}</div>
          <button
            class="w-full rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
            type="submit"
            :disabled="auth.state.loading"
          >
            {{ auth.state.loading ? "Entrando..." : "Entrar" }}
          </button>
          <div class="flex items-center justify-between text-xs">
            <button
              type="button"
              class="text-muted transition hover:text-accent"
            >
              Cadastrar
            </button>
            <button
              type="button"
              class="text-muted transition hover:text-accent"
            >
              Esqueci minha senha
            </button>
          </div>
        </form>

      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, watch } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/useAuthStore";
import BaseIcon from "../components/layout/BaseIcon.vue";

const auth = useAuthStore();
const router = useRouter();
const form = reactive({
  email: "",
  password: "",
});

const icons = {
  lock: "M6 10V8a6 6 0 1 1 12 0v2M6 10h12v10H6z",
};

async function submit() {
  await auth.login(form.email, form.password);
  if (auth.state.token) {
    router.push({ name: "dashboard" });
  }
}

watch(
  () => auth.state.token,
  (token) => {
    if (token) {
      router.push({ name: "dashboard" });
    }
  }
);
</script>

