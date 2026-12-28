<script lang="ts">
  import { api } from "../api";

  let email = "";
  let password = "";

  const handleSubmit = async () => {
    const [error, data] = await api.post<{ access_token: string }>(
      "auth/login",
      { email, password },
    );

    if (error) {
      alert(JSON.stringify(error));
      return;
    }

    console.log(data.access_token);
  };
</script>

<form on:submit|preventDefault={handleSubmit} class="mx-auto w-100">
  <h1 class="text-center text-2xl">Login</h1>
  <label for="email" class="mt-6 block">Email</label>
  <input
    class="w-full rounded-md border border-gray-500 p-2"
    type="text"
    name="email"
    id="email"
    bind:value={email}
    inputmode="email"
    autocomplete="email"
    placeholder="email@domain.com"
  />

  <label for="password" class="mt-3 block">Password</label>
  <input
    class="w-full rounded-md border border-gray-500 p-2"
    type="password"
    name="password"
    id="password"
    bind:value={password}
    autocomplete="current-password"
    placeholder="Enter your password"
  />

  <button
    class="mt-3 w-full rounded-md bg-gray-500 p-2 text-white"
    type="submit"
  >
    Login
  </button>
</form>
