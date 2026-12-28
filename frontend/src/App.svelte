<script lang="ts">
  import Router, { replace, type RouteLoadedEvent } from "svelte-spa-router";
  import { routes } from "./routes";
  import Toast from "./lib/Toast.svelte";
  import { session } from "./store/session";
  import TopMenu from "./lib/TopMenu.svelte";

  let requiresAuth = false;

  const handleRouteLoaded = (event: RouteLoadedEvent) => {
    requiresAuth = !!event.detail.userData?.requiresAuth;
  };

  const whenLoggedOut = () => {
    replace("/");
  };

  $: if (!$session.accessToken && requiresAuth) {
    replace("/");
  }
</script>

{#if requiresAuth}
  <TopMenu />
{/if}
<Router
  {routes}
  on:conditionsFailed={whenLoggedOut}
  on:routeLoaded={handleRouteLoaded}
/>
<Toast />
