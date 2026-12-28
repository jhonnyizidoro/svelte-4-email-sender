// Makes this file a module, so the block below extends the router's types instead of replacing them
export {};

declare module "svelte-spa-router" {
  interface RouteDetailLoaded {
    userData?: { requiresAuth?: boolean };
  }
}
