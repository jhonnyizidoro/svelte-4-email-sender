import { writable } from "svelte/store";
import { api } from "../api";
import { withLoading } from "../api/withLoading";
import type { Email } from "../types";
import { session } from "./session";
import { addToast } from "./toast";

export const emails = writable<Email[]>([]);

export const [loadEmails, loadingEmails] = withLoading(async () => {
  const [error, data] = await api.get<Email[]>("email/get");

  if (error) {
    addToast({ type: "error", title: error.message });
    return;
  }

  emails.set(data);
});

export const addEmail = (email: Email) => {
  emails.update((all) => [email, ...all]);
};

export const removeEmail = (id: string) => {
  emails.update((all) => all.filter((e) => e.id !== id));
};

// Login and logout both clear the list, so the next user never sees it
session.subscribe(() => emails.set([]));
