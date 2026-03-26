import { apiGet, apiPost, apiPut, apiDelete } from "./client";

export async function fetchEntries(params = {}) {
  return apiGet("/entries", params);
}

export async function fetchRecentEntries(params = {}) {
  return apiGet("/entries/recent", params);
}

export async function createEntry(payload) {
  return apiPost("/entries", payload);
}

export async function updateEntry(id, payload) {
  return apiPut(`/entries/${id}`, payload);
}

export async function deleteEntry(id) {
  return apiDelete(`/entries/${id}`);
}
