import { writable } from "svelte/store";

// No try/finally: `api` returns errors instead of throwing, so `fn` must not throw.
export const withLoading = (fn: () => Promise<void>) => {
  const loading = writable(false);

  const run = async () => {
    loading.set(true);
    await fn();
    loading.set(false);
  };

  return [run, loading] as const;
};
