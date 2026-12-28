<script lang="ts">
  import { onMount } from "svelte";
  import type { Email } from "../types";
  import { api } from "../api";
  import { addToast } from "../store/toast";
  import { withLoading } from "../api/withLoading";

  let emails: Email[] = [];

  const [loadEmails, loading] = withLoading(async () => {
    const [error, data] = await api.get<Email[]>("email/get");

    if (error) {
      addToast({ type: "error", title: error.message });
      return;
    }

    emails = data;
  });

  onMount(loadEmails);
</script>

<div class="my-6 overflow-x-auto rounded-lg bg-white shadow-md">
  <table
    class="w-full min-w-160 table-fixed text-left text-sm"
    aria-busy={$loading}
  >
    <thead class="bg-primary-100">
      <tr>
        <th scope="col" class="w-1/4 px-4 py-3">To</th>
        <th scope="col" class="px-4 py-3">Email</th>
        <th scope="col" class="w-28 px-4 py-3">Status</th>
        <th scope="col" class="w-48 px-4 py-3">Date</th>
      </tr>
    </thead>
    <tbody class="divide-primary-100 divide-y">
      {#if $loading}
        <tr class="animate-pulse" aria-hidden="true">
          {#each [1, 2, 3, 4] as column (column)}
            <td class="px-4 py-3">
              <div class="bg-primary-200 h-5 rounded-md"></div>
            </td>
          {/each}
        </tr>
      {/if}
      {#each emails as email (email.id)}
        <tr class="hover:bg-primary-50">
          <td class="truncate px-4 py-3" title={email.to}>{email.to}</td>
          <td class="px-4 py-3">
            <div class="truncate font-medium" title={email.subject}>
              {email.subject}
            </div>
            <div class="truncate opacity-70">{email.preview}</div>
          </td>
          <td class="px-4 py-3">
            <span
              data-status={email.status}
              class="data-[status=FAILED]:before:bg-error data-[status=PENDING]:before:bg-warn data-[status=SENT]:before:bg-success flex items-center gap-2 before:size-2 before:rounded-full"
            >
              {email.status}
            </span>
          </td>
          <td class="px-4 py-3">
            {new Date(email.created_at).toLocaleString()}
          </td>
        </tr>
      {/each}
    </tbody>
  </table>
</div>
