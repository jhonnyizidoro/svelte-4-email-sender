<script lang="ts">
  import { api } from "../api";
  import { addToast } from "../store/toast";
  import type { Email } from "../types";
  import { withLoading } from "../api/withLoading";
  import { addEmail, loadEmails, removeEmail } from "../store/emails";
  import { stripHTML } from "../utils/text";
  import Editor from "cl-editor/src/Editor.svelte";

  // TODO: remove defaults
  let to = "test2@test.com";
  let body = "<h1>Hello world</h1>";
  let subject = "Placeholder subject";
  let editor: Editor;

  // Left out: align and colors (the backend sanitizer strips them), viewHtml (getHtml misses its edits)
  const actions =
    "undo redo b i u strike sup sub h1 h2 p blockquote ol ul hr a image removeFormat".split(
      " ",
    );

  const [sendEmail, loading] = withLoading(async () => {
    body = editor.getHtml();

    const optimisticId = String(Math.random());
    addEmail({
      id: optimisticId,
      to,
      subject,
      preview: stripHTML(body),
      status: "PENDING",
      created_at: new Date().toISOString(),
    });

    const [error, data] = await api.post<Email>("email/send", {
      to,
      body,
      subject,
    });

    if (error) {
      removeEmail(optimisticId);
      addToast({
        type: "error",
        title: error.message,
        message: error.fieldErrors
          .map((e) => `<b>${e.field}</b>: ${e.message}`)
          .join("<br>"),
      });
      return;
    }

    addToast({
      type: "success",
      title: "Email sent",
      message: data.id,
    });

    to = "";
    subject = "";
    editor.setHtml("");

    // Trigger a refetch to replace optimistic data with live data
    loadEmails();
  });
</script>

<!-- self: the editor's link and image popups are forms too, and their submit bubbles up here -->
<form on:submit|preventDefault|self={sendEmail}>
  <label for="to" class="mt-6 mb-1 block text-sm font-medium">To</label>
  <input
    class="border-primary-400 w-full rounded-md border p-2"
    type="text"
    name="to"
    id="to"
    bind:value={to}
    inputmode="email"
    placeholder="email@domain.com"
  />

  <label for="subject" class="mt-6 mb-1 block text-sm font-medium"
    >Subject</label
  >
  <input
    class="border-primary-400 w-full rounded-md border p-2"
    type="text"
    name="subject"
    id="subject"
    bind:value={subject}
    placeholder="Check our newsletter for this month"
  />

  <fieldset class="mt-6">
    <legend class="mb-1 text-sm font-medium">Body</legend>
    <Editor bind:this={editor} html={body} {actions} />
  </fieldset>

  <button
    class="bg-primary-600 hover:bg-primary-700 mt-6 ml-auto block cursor-pointer rounded-md px-7 py-2 font-medium text-white disabled:cursor-not-allowed disabled:opacity-50"
    type="submit"
    disabled={$loading}
  >
    Send
  </button>
</form>
