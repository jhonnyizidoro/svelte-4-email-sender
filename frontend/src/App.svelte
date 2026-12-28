<script>
  import Router from "svelte-spa-router";
  import { routes } from "./routes";
  import Toast from "./lib/Toast.svelte";
</script>

<Router {routes} />
<Toast />
