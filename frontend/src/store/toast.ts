import { writable } from "svelte/store";

type Toast = {
  type: "success" | "error" | "warn";
  title: string;
  message?: string;
  id: number;
};

export const toasts = writable<Toast[]>([]);

export const addToast = (toast: Omit<Toast, "id">, timeout = 5_000) => {
  const id = Math.random();
  toasts.update((all) => [...all, { id, ...toast }]);
  setTimeout(() => removeToast(id), timeout);
};

export const removeToast = (id: number) => {
  toasts.update((all) => all.filter((t) => t.id !== id));
};
