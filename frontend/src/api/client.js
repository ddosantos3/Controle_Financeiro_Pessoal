const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

function buildQuery(params = {}) {
  const query = new URLSearchParams();
  Object.entries(params).forEach(([key, value]) => {
    if (value === undefined || value === null || value === "") return;
    query.append(key, value);
  });
  const queryString = query.toString();
  return queryString ? `?${queryString}` : "";
}

async function request(path, options = {}) {
  let response;
  try {
    const token = localStorage.getItem("auth_token");
    const authHeader = token ? { Authorization: `Bearer ${token}` } : {};
    response = await fetch(`${API_BASE_URL}${path}`, {
      headers: { "Content-Type": "application/json", ...authHeader, ...(options.headers || {}) },
      ...options,
    });
  } catch (err) {
    throw new Error("Falha de conexao com a API");
  }

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || "Erro de requisicao");
  }
  return response.json();
}

export async function apiGet(path, params) {
  return request(`${path}${buildQuery(params)}`, { method: "GET" });
}

export async function apiPost(path, data) {
  return request(path, { method: "POST", body: JSON.stringify(data) });
}

export async function apiPut(path, data) {
  return request(path, { method: "PUT", body: JSON.stringify(data) });
}

export async function apiDelete(path) {
  return request(path, { method: "DELETE" });
}
