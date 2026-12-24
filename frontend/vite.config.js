import { svelte } from "@sveltejs/vite-plugin-svelte";
import { defineConfig, loadEnv } from "vite";

// https://vite.dev/config/
export default defineConfig(({ mode }) => ({
  plugins: [svelte()],
  server: {
    port: Number(loadEnv(mode, import.meta.dirname, "FRONTEND_").FRONTEND_PORT),
  },
}));
