import { apiRequest } from "./client";

const API_URL = import.meta.env.VITE_COMMUNITY_API_URL;

export interface Community {
  id: string;
  name: string;
  description: string | null;
  created_at: string;
}

export async function getCommunities() {
  return apiRequest<Community[]>(`${API_URL}/communities`);
}

export async function createCommunity(
  name: string,
  description: string,
) {
  return apiRequest<Community>(`${API_URL}/communities`, {
    method: "POST",
    body: JSON.stringify({
      name,
      description,
    }),
  });
}