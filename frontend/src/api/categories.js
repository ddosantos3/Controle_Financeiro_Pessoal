import { apiGet, apiPost, apiPut, apiDelete } from "./client";

export async function fetchCategories(params = {}) {
  return apiGet("/categories", params);
}

export async function createCategory(payload) {
  return apiPost("/categories", payload);
}

export async function updateCategory(id, payload) {
  return apiPut(`/categories/${id}`, payload);
}

export async function deleteCategory(id) {
  return apiDelete(`/categories/${id}`);
}
