import { reactive } from "vue";
import { apiPost } from "../api/client";

const state = reactive({
  token: localStorage.getItem("auth_token"),
  loading: false,
  error: null,
});

function setToken(token) {
  state.token = token;
  if (token) {
    localStorage.setItem("auth_token", token);
  } else {
    localStorage.removeItem("auth_token");
  }
}

async function login(email, password) {
  state.loading = true;
  state.error = null;
  try {
    const data = await apiPost("/auth/login", { email, password });
    setToken(data.access_token);
  } catch (err) {
    state.error = err instanceof Error ? err.message : "Falha no login";
  } finally {
    state.loading = false;
  }
}

function logout() {
  setToken(null);
}

export function useAuthStore() {
  return { state, login, logout, setToken };
}
