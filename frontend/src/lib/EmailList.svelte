<script lang="ts">
  import { querystring } from "svelte-spa-router";
  import { onDestroy, onMount } from "svelte";
  import { emails, loadEmails, loadingEmails } from "../store/emails";
  import { textIntro } from "../utils/text";
  import type { Email, EmailStatus } from "../types";

  onMount(loadEmails);

  $: hasPending = $emails.some((e) => e.status === "PENDING");

  $: params = new URLSearchParams($querystring);
  $: statusFilter = (params.get("status") ?? "") as EmailStatus | "";
  $: toFilter = params.get("to") ?? "";
  $: subjectFilter = params.get("subject") ?? "";

  let interval: number | undefined;
  $: {
    clearInterval(interval);
    if (hasPending) interval = setInterval(loadEmails, 5_000);
  }

  onDestroy(() => clearInterval(interval));

  let filteredEmails: Email[];
  $: {
    filteredEmails = $emails;

    if (statusFilter) {
      filteredEmails = filteredEmails.filter((e) => e.status === statusFilter);
    }

    if (toFilter) {
      filteredEmails = filteredEmails.filter((e) => e.to.includes(toFilter));
    }

    if (subjectFilter) {
      filteredEmails = filteredEmails.filter((e) =>
        e.subject.toLowerCase().includes(subjectFilter.toLowerCase()),
      );
    }
  }
</script>

<div class="my-6 overflow-x-auto rounded-lg bg-white shadow-md">
  <table
    class="w-full min-w-160 table-fixed text-left text-sm"
    aria-busy={$loadingEmails}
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
      {#if $loadingEmails && !$emails.length}
        <tr class="animate-pulse" aria-hidden="true">
          {#each [1, 2, 3, 4] as column (column)}
            <td class="px-4 py-3">
              <div class="bg-primary-200 h-5 rounded-md"></div>
            </td>
          {/each}
        </tr>
      {/if}
      {#each filteredEmails as email (email.id)}
        <tr class="hover:bg-primary-50">
          <td class="truncate px-4 py-3" title={email.to}>{email.to}</td>
          <td class="px-4 py-3">
            <div class="truncate font-medium" title={email.subject}>
              {email.subject}
            </div>
            <div class="truncate opacity-70">
              {textIntro(email.preview, 100)}
            </div>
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
