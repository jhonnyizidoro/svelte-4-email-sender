<script lang="ts">
  import { toasts, removeToast } from "../store/toast";
</script>

<div
  class="fixed top-4 right-4 z-50 flex w-80 max-w-[calc(100vw-2rem)] flex-col gap-2"
  aria-live="polite"
>
  {#each $toasts as toast (toast.id)}
    <div
      data-type={toast.type}
      class="data-[type=error]:border-error data-[type=success]:border-success data-[type=warn]:border-warn flex items-start gap-3 rounded-md border-l-4 bg-white p-3 text-sm shadow-lg"
    >
      <div class="min-w-0 flex-1 wrap-break-word">
        <strong>{toast.title}</strong>
        {#if toast.message}
          <!-- eslint-disable-next-line svelte/no-at-html-tags -->
          <div class="mt-1">{@html toast.message}</div>
        {/if}
      </div>
      <button
        class="text-primary-600 hover:text-primary-900 cursor-pointer text-lg leading-none"
        aria-label="Dismiss"
        on:click={() => removeToast(toast.id)}>×</button
      >
    </div>
  {/each}
</div>
