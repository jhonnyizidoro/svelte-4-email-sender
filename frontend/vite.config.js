import { svelte } from "@sveltejs/vite-plugin-svelte";
import { defineConfig, loadEnv } from "vite";
import tailwindcss from "@tailwindcss/vite";

// https://vite.dev/config/
export default defineConfig(({ mode }) => ({
  plugins: [tailwindcss(), svelte()],
  server: {
    port: Number(loadEnv(mode, import.meta.dirname, "FRONTEND_").FRONTEND_PORT),
  },
}));
