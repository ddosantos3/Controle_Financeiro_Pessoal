import { reactive } from "vue";
import { fetchDashboard } from "../api/dashboard";
const state = reactive({
  loading: true,
  error: null,
  data: null,
  filters: {
    period: "month",
    category: "all",
    status: "all",
    type: "all",
  },
});

async function loadDashboard(filters = {}) {
  state.loading = true;
  state.error = null;
  try {
    state.data = await fetchDashboard(filters);
  } catch (err) {
    state.error = err instanceof Error ? err.message : "Erro ao carregar dados";
    state.data = null;
  } finally {
    state.loading = false;
  }
}

export function useDashboardStore() {
  return { state, loadDashboard };
}
