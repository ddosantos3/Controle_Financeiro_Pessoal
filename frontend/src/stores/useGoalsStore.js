import { reactive } from "vue";
import { fetchGoals } from "../api/goals";

const state = reactive({
  goals: [],
  loading: false,
  error: null,
});

async function loadGoals() {
  state.loading = true;
  state.error = null;
  try {
    state.goals = await fetchGoals();
  } catch (err) {
    state.error = err instanceof Error ? err.message : "Erro ao carregar metas";
  } finally {
    state.loading = false;
  }
}

export function useGoalsStore() {
  return { state, loadGoals };
}
