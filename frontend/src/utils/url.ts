import { get } from "svelte/store";
import { location, querystring, replace } from "svelte-spa-router";

// All params in one call: `replace` updates the URL later, so calls in a row overwrite each other
export const replaceQueryParams = (values: Record<string, string>) => {
  // Read store values synchronously outside of a .svelte file
  const params = new URLSearchParams(get(querystring));

  for (const [key, value] of Object.entries(values)) {
    if (value) params.set(key, value);
    else params.delete(key);
  }

  const query = params.toString();
  replace(query ? `${get(location)}?${query}` : get(location));
};
