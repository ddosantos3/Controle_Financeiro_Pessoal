import { apiGet } from "./client";

export async function fetchDashboard(filters = {}) {
  return apiGet("/dashboard", filters);
}
