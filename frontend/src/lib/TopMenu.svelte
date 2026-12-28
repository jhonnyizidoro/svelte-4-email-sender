<script>
  import { logout } from "../store/session";
</script>

<nav class="bg-primary-600 flex items-center justify-between p-3">
  <div>
    <h1 class="text-xl font-bold text-white">Emails panel</h1>
  </div>
  <button
    type="button"
    class="cursor-pointer rounded-md bg-white px-3 py-1"
    on:click={logout}>Logout</button
  >
</nav>
