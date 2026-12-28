import { get } from "svelte/store";
import { parseFastAPIError, type ParsedApiError } from "./parseError";
import { session } from "../store/session";

const API_ENDPOINT = import.meta.env.VITE_API_URL;

const sendRequest = async <T>({
  method,
  route,
  body,
}: {
  method: "GET" | "POST";
  route: string;
  body?: object;
}): Promise<[ParsedApiError, null] | [null, T]> => {
  try {
    const accessToken = get(session).accessToken;

    const headers: RequestInit["headers"] = {
      "content-type": "application/json",
    };

    if (accessToken) {
      headers.Authorization = `Bearer ${accessToken}`;
    }

    const res = await fetch(`${API_ENDPOINT}/${route}`, {
      method,
      body: body ? JSON.stringify(body) : undefined,
      headers,
    });

    if (!res.ok) {
      const error = await res.json();
      return [parseFastAPIError(error), null];
    }

    const data = await res.json();

    return [null, data];
  } catch (e: unknown) {
    return [parseFastAPIError(e), null];
  }
};

export const api = {
  get: <T>(route: string) => sendRequest<T>({ route, method: "GET" }),
  post: <T>(route: string, body: object) =>
    sendRequest<T>({ route, method: "POST", body }),
};
