import { apiGet, apiPost, apiPut, apiDelete } from "./client";

export async function fetchGoals() {
  return apiGet("/goals");
}

export async function createGoal(payload) {
  return apiPost("/goals", payload);
}

export async function updateGoal(id, payload) {
  return apiPut(`/goals/${id}`, payload);
}

export async function deleteGoal(id) {
  return apiDelete(`/goals/${id}`);
}
