<script lang="ts">
  import { onDestroy } from "svelte";
  import { querystring } from "svelte-spa-router";
  import type { EmailStatus } from "../types";
  import { replaceQueryParams } from "../utils/url";

  export let statusEnabled = true;
  export let toEnabled = true;
  export let subjectEnabled = true;

  // Start from the URL, so a reload keeps the filters
  const params = new URLSearchParams($querystring);
  let status = (params.get("status") ?? "") as EmailStatus | "";
  let to = params.get("to") ?? "";
  let subject = params.get("subject") ?? "";

  let timeout: number | undefined;
  $: {
    clearTimeout(timeout);
    timeout = setTimeout(
      () => replaceQueryParams({ status, to, subject }),
      500,
    );
  }

  onDestroy(() => clearTimeout(timeout));
</script>

<div class="mt-6 flex flex-wrap items-center gap-x-4 gap-y-2 text-sm">
  {#if statusEnabled}
    <div class="flex items-center gap-2">
      <label for="status" class="font-medium">Status</label>
      <select
        class="border-primary-400 rounded-md border px-2 py-1"
        name="status"
        id="status"
        bind:value={status}
      >
        <option value="">All</option>
        <option value="SENT">Sent</option>
        <option value="PENDING">Pending</option>
        <option value="FAILED">Failed</option>
      </select>
    </div>
  {/if}

  {#if toEnabled}
    <div class="flex items-center gap-2">
      <label for="filter-to" class="font-medium">To</label>
      <input
        class="border-primary-400 rounded-md border px-2 py-1"
        type="text"
        name="to"
        id="filter-to"
        bind:value={to}
        inputmode="email"
        autocomplete="email"
        placeholder="email@domain.com"
      />
    </div>
  {/if}

  {#if subjectEnabled}
    <div class="flex items-center gap-2">
      <label for="filter-subject" class="font-medium">Subject</label>
      <input
        class="border-primary-400 rounded-md border px-2 py-1"
        type="text"
        name="subject"
        id="filter-subject"
        bind:value={subject}
        placeholder="Your email subject"
      />
    </div>
  {/if}
</div>
