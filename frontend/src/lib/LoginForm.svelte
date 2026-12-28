<script lang="ts">
  import { api } from "../api";
  import { login } from "../store/session";
  import { addToast } from "../store/toast";
  import { replace } from "svelte-spa-router";
  import { withLoading } from "../api/withLoading";

  let email = "";
  let password = "";

  const [handleSubmit, loading] = withLoading(async () => {
    const [error, data] = await api.post<{ access_token: string }>(
      "auth/login",
      { email, password },
    );

    if (error) {
      addToast({
        type: "error",
        title: error.message,
        message: error.fieldErrors
          .map((e) => `<b>${e.field}</b>: ${e.message}`)
          .join("<br>"),
      });
      return;
    }

    email = "";
    password = "";

    addToast({ type: "success", title: "Login Successful" }, 2_000);
    login(data.access_token);
    replace("/home");
  });
</script>

<form
  on:submit|preventDefault={handleSubmit}
  class="w-full max-w-100 rounded-lg bg-white p-6 shadow-md"
>
  <h1 class="text-center text-2xl font-semibold">Login</h1>
  <label for="email" class="mt-6 mb-1 block text-sm font-medium">Email</label>
  <input
    class="border-primary-400 w-full rounded-md border p-2"
    type="text"
    name="email"
    id="email"
    bind:value={email}
    inputmode="email"
    autocomplete="email"
    placeholder="email@domain.com"
  />

  <label for="password" class="mt-4 mb-1 block text-sm font-medium"
    >Password</label
  >
  <input
    class="border-primary-400 w-full rounded-md border p-2"
    type="password"
    name="password"
    id="password"
    bind:value={password}
    autocomplete="current-password"
    placeholder="Enter your password"
  />

  <button
    class="bg-primary-600 hover:bg-primary-700 mt-6 w-full cursor-pointer rounded-md p-2 font-medium text-white disabled:cursor-not-allowed disabled:opacity-50"
    type="submit"
    disabled={$loading}
  >
    Login
  </button>
</form>
