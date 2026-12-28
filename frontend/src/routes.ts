import type { RouteDefinition } from "svelte-spa-router";
import LoginPage from "./pages/Login.svelte";
import HomePage from "./pages/Home.svelte";
import { get } from "svelte/store";
import { session } from "./store/session";
import wrap from "svelte-spa-router/wrap";
import type { ComponentType } from "svelte";

const protect = (component: ComponentType) =>
  wrap({
    component,
    conditions: [() => !!get(session).accessToken],
    userData: { requiresAuth: true },
  });

export const routes: RouteDefinition = {
  "/": LoginPage,
  "/home": protect(HomePage),
};
