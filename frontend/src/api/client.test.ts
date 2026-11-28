import { afterEach, describe, expect, it, vi } from "vitest";

import { type ApiError, request } from "./client.ts";

afterEach(() => {
  vi.unstubAllGlobals();
  vi.unstubAllEnvs();
});

describe("request", () => {
  it("returns JSON from the same origin when no base URL is set", async () => {
    // --------
    // Arrange
    // --------
    const fetchMock = vi.fn().mockResolvedValue(Response.json({ status: "ok" }));
    vi.stubGlobal("fetch", fetchMock);

    // --------
    // Act
    // --------
    const body = await request("/api/health");

    // --------
    // Assert
    // --------
    expect(body).toEqual({ status: "ok" });
    expect(fetchMock).toHaveBeenCalledWith(
      "/api/health",
      expect.objectContaining({ headers: expect.any(Headers) }),
    );
  });

  it("prefixes an absolute base URL", async () => {
    // --------
    // Arrange
    // --------
    vi.stubEnv("VITE_API_BASE_URL", "http://api.test/");
    const fetchMock = vi.fn().mockResolvedValue(Response.json({ status: "ok" }));
    vi.stubGlobal("fetch", fetchMock);

    // --------
    // Act
    // --------
    await request("/api/health");

    // --------
    // Assert
    // --------
    expect(fetchMock.mock.calls[0]?.[0]).toBe("http://api.test/api/health");
  });

  it("throws ApiError with the server detail", async () => {
    // --------
    // Arrange
    // --------
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue(Response.json({ detail: "missing" }, { status: 404 })),
    );

    // --------
    // Act
    // --------
    const act = request("/api/notes/1");

    // --------
    // Assert
    // --------
    await expect(act).rejects.toMatchObject({
      name: "ApiError",
      status: 404,
      message: "missing",
    } satisfies Partial<ApiError>);
  });

  it("treats 204 as an empty success", async () => {
    // --------
    // Arrange
    // --------
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(null, { status: 204 })));

    // --------
    // Act
    // --------
    const body = await request("/api/notes/1", { method: "DELETE" });

    // --------
    // Assert
    // --------
    expect(body).toBeUndefined();
  });
});
