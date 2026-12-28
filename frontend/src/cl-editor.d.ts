// The types cl-editor ships do not extend SvelteComponent, so svelte-check rejects <Editor />
declare module "cl-editor/src/Editor.svelte" {
  import { SvelteComponent } from "svelte";

  export default class Editor extends SvelteComponent<{
    actions?: string[];
    html?: string;
  }> {
    getHtml(): string;
    setHtml(html: string): void;
  }
}
