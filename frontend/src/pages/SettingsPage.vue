<template>
  <div class="space-y-6">
    <div class="grid gap-6 xl:grid-cols-2">
      <div class="panel rounded-2xl p-5">
        <div class="flex items-center justify-between">
          <p class="text-sm font-semibold text-text">Categorias</p>
          <span class="chip">Cadastro</span>
        </div>
        <form class="mt-4 space-y-3" @submit.prevent="submitCategory">
          <div>
            <label class="text-xs uppercase tracking-[0.2em] text-muted">Nome da categoria</label>
            <input
              class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
              placeholder="Nome da categoria"
              v-model="categoryForm.name"
            />
          </div>
          <div class="grid gap-3 md:grid-cols-2">
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Tipo</label>
              <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="categoryForm.type">
                <option value="expense">Despesa</option>
                <option value="income">Receita</option>
              </select>
            </div>
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Cor</label>
              <input
                class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
                type="color"
                v-model="categoryForm.color"
              />
            </div>
          </div>
          <div v-if="categoryError" class="text-xs text-warning">{{ categoryError }}</div>
          <button
            class="w-full rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
            type="submit"
          >
            Salvar categoria
          </button>
        </form>
        <div class="mt-6 space-y-3">
          <div v-if="categoryLoadError" class="text-xs text-warning">{{ categoryLoadError }}</div>
          <div
            v-for="category in categories"
            :key="category.id"
            class="flex items-center justify-between rounded-xl border border-stroke/60 bg-ink-700/40 px-4 py-3"
          >
            <div class="flex items-center gap-3">
              <span class="h-3 w-3 rounded-full" :style="{ backgroundColor: category.color || '#00F668' }"></span>
              <p class="text-sm text-text">{{ category.name }}</p>
            </div>
            <button
              class="rounded-lg border border-stroke/60 px-3 py-1 text-xs text-muted hover:border-warning hover:text-warning"
              @click="removeCategory(category.id)"
            >
              Excluir
            </button>
          </div>
          <div v-if="categories.length === 0" class="text-xs text-muted">Nenhuma categoria cadastrada.</div>
        </div>
      </div>

      <div class="panel rounded-2xl p-5">
        <div class="flex items-center justify-between">
          <p class="text-sm font-semibold text-text">Metas financeiras</p>
          <span class="chip">Progresso</span>
        </div>
        <form class="mt-4 space-y-3" @submit.prevent="submitGoal">
          <div>
            <label class="text-xs uppercase tracking-[0.2em] text-muted">Titulo da meta</label>
            <input
              class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
              placeholder="Titulo da meta"
              v-model="goalForm.title"
            />
          </div>
          <div class="grid gap-3 md:grid-cols-2">
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Valor meta</label>
              <input
                class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
                type="number"
                min="0"
                step="0.01"
                placeholder="Valor meta"
                v-model.number="goalForm.target_amount"
              />
            </div>
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Valor atual</label>
              <input
                class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
                type="number"
                min="0"
                step="0.01"
                placeholder="Valor atual"
                v-model.number="goalForm.current_amount"
              />
            </div>
          </div>
          <div class="grid gap-3 md:grid-cols-2">
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Data inicio</label>
              <input class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" type="date" v-model="goalForm.start_date" />
            </div>
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Data fim</label>
              <input class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" type="date" v-model="goalForm.end_date" />
            </div>
          </div>
          <div>
            <label class="text-xs uppercase tracking-[0.2em] text-muted">Status</label>
            <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="goalForm.status">
              <option value="active">Ativa</option>
              <option value="paused">Pausada</option>
              <option value="completed">Concluida</option>
            </select>
          </div>
          <div v-if="goalError" class="text-xs text-warning">{{ goalError }}</div>
          <button
            class="w-full rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
            type="submit"
          >
            Salvar meta
          </button>
        </form>
        <div class="mt-6 space-y-3">
          <div v-if="goalLoadError" class="text-xs text-warning">{{ goalLoadError }}</div>
          <div
            v-for="goal in goalsState.goals"
            :key="goal.id"
            class="flex items-center justify-between rounded-xl border border-stroke/60 bg-ink-700/40 px-4 py-3"
          >
            <div>
              <p class="text-sm text-text">{{ goal.title }}</p>
              <p class="text-xs text-muted">
                {{ formatCurrency(goal.current_amount) }} / {{ formatCurrency(goal.target_amount) }}
              </p>
            </div>
            <button
              class="rounded-lg border border-stroke/60 px-3 py-1 text-xs text-muted hover:border-warning hover:text-warning"
              @click="removeGoal(goal.id)"
            >
              Excluir
            </button>
          </div>
          <div v-if="goalsState.goals.length === 0" class="text-xs text-muted">Nenhuma meta cadastrada.</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from "vue";
import { createCategory, deleteCategory, fetchCategories } from "../api/categories";
import { createGoal, deleteGoal } from "../api/goals";
import { formatCurrency } from "../utils/formatters";
import { useGoalsStore } from "../stores/useGoalsStore";

const categories = ref([]);
const { state: goalsState, loadGoals } = useGoalsStore();
const categoryError = ref(null);
const goalError = ref(null);
const categoryLoadError = ref(null);
const goalLoadError = ref(null);

const categoryForm = reactive({
  name: "",
  type: "expense",
  color: "#00F668",
});

const goalForm = reactive({
  title: "",
  target_amount: null,
  current_amount: 0,
  start_date: "",
  end_date: "",
  status: "active",
});

async function loadCategories() {
  categoryLoadError.value = null;
  try {
    categories.value = await fetchCategories();
  } catch (err) {
    categoryLoadError.value = err instanceof Error ? err.message : "Erro ao carregar categorias";
  }
}

async function refreshGoals() {
  goalLoadError.value = null;
  await loadGoals();
  if (goalsState.error) {
    goalLoadError.value = goalsState.error;
  }
}

async function submitCategory() {
  categoryError.value = null;
  if (!categoryForm.name) {
    categoryError.value = "Nome da categoria obrigatorio.";
    return;
  }
  try {
    await createCategory({ ...categoryForm });
    categoryForm.name = "";
    await loadCategories();
  } catch (err) {
    categoryError.value = err instanceof Error ? err.message : "Erro ao salvar categoria";
  }
}

async function removeCategory(categoryId) {
  await deleteCategory(categoryId);
  await loadCategories();
}

async function submitGoal() {
  goalError.value = null;
  if (!goalForm.title || !goalForm.target_amount) {
    goalError.value = "Titulo e valor da meta sao obrigatorios.";
    return;
  }
  try {
    await createGoal({
      title: goalForm.title,
      target_amount: Number(goalForm.target_amount),
      current_amount: Number(goalForm.current_amount || 0),
      start_date: goalForm.start_date || null,
      end_date: goalForm.end_date || null,
      status: goalForm.status,
    });
    goalForm.title = "";
    goalForm.target_amount = null;
    goalForm.current_amount = 0;
    goalForm.start_date = "";
    goalForm.end_date = "";
    goalForm.status = "active";
    await refreshGoals();
  } catch (err) {
    goalError.value = err instanceof Error ? err.message : "Erro ao salvar meta";
  }
}

async function removeGoal(goalId) {
  await deleteGoal(goalId);
  await refreshGoals();
}

onMounted(async () => {
  await loadCategories();
  await refreshGoals();
});
</script>

