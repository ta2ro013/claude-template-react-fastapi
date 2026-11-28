import { request } from "./client.ts";
import type { Health } from "./types.ts";

export function getHealth(): Promise<Health> {
  return request<Health>("/api/health");
}
