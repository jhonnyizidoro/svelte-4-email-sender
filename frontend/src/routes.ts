import type { RouteDefinition } from "svelte-spa-router";
import LoginPage from "./pages/Login.svelte";

export const routes: RouteDefinition = {
  "/": LoginPage,
};
