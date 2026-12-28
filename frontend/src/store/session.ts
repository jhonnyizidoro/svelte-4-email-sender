import { writable } from "svelte/store";

type Session = {
  accessToken: string | null;
};

export const session = writable<Session>({
  accessToken: localStorage.getItem("accessToken"),
});

export const login = (accessToken: string) => {
  localStorage.setItem("accessToken", accessToken);
  session.update(() => ({ accessToken }));
};

export const logout = () => {
  localStorage.removeItem("accessToken");
  session.update(() => ({ accessToken: null }));
};
