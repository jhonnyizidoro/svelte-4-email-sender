import { svelte } from "@sveltejs/vite-plugin-svelte";
import { defaultClientConditions, defineConfig, loadEnv } from "vite";
import tailwindcss from "@tailwindcss/vite";

// https://vite.dev/config/
export default defineConfig(({ mode }) => ({
  plugins: [tailwindcss(), svelte()],
  // vite-plugin-svelte 3 drops Vite's default conditions, which loads Svelte's SSR build (onMount never runs)
  resolve: { conditions: [...defaultClientConditions] },
  server: {
    port: Number(loadEnv(mode, import.meta.dirname, "FRONTEND_").FRONTEND_PORT),
  },
}));
