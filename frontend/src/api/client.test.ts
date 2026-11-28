import { afterEach, describe, expect, it, vi } from "vitest";

import { ApiError, request } from "./client.ts";

afterEach(() => {
  vi.unstubAllGlobals();
  vi.unstubAllEnvs();
});

describe("request", () => {
  it("returns JSON from the same origin when no base URL is set", async () => {
    const fetchMock = vi.fn().mockResolvedValue(Response.json({ status: "ok" }));
    vi.stubGlobal("fetch", fetchMock);

    await expect(request("/api/health")).resolves.toEqual({ status: "ok" });
    expect(fetchMock).toHaveBeenCalledWith(
      "/api/health",
      expect.objectContaining({ headers: expect.any(Headers) }),
    );
  });

  it("prefixes an absolute base URL and throws ApiError with the server detail", async () => {
    vi.stubEnv("VITE_API_BASE_URL", "http://api.test/");
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue(Response.json({ detail: "missing" }, { status: 404 })),
    );

    await expect(request("/api/notes/1")).rejects.toMatchObject({
      name: "ApiError",
      status: 404,
      message: "missing",
    } satisfies Partial<ApiError>);
    expect(vi.mocked(fetch).mock.calls[0]?.[0]).toBe("http://api.test/api/notes/1");
  });

  it("treats 204 as an empty success", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(null, { status: 204 })));
    await expect(request("/api/notes/1", { method: "DELETE" })).resolves.toBeUndefined();
  });
});
