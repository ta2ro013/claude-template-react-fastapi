import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

const proxyTarget = process.env.API_PROXY_TARGET ?? "http://127.0.0.1:8000";
const isTest = process.env.VITEST === "true";

export default defineConfig({
  plugins: [react()],
  server: {
    host: "127.0.0.1",
    port: 5173,
    // Vitest loads this config in serve mode. Fast Refresh then mounts a second
    // copy of the tree, so tests turn HMR off and the React plugin skips refresh.
    hmr: !isTest,
    proxy: {
      "/api": {
        target: proxyTarget,
        changeOrigin: true,
      },
    },
  },
  test: {
    environment: "jsdom",
    setupFiles: ["./src/test/setup.ts"],
  },
});
