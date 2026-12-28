<script lang="ts">
  import { api } from "../api";
  import { addToast } from "../store/toast";
  import type { Email } from "../types";
  import { withLoading } from "../api/withLoading";
  import { addEmail, loadEmails, removeEmail } from "../store/emails";
  import { stripHTML } from "../utils/text";

  // TODO: remove defaults
  let to = "test2@test.com";
  let body = "<h1>Hello world</h1>";
  let subject = "Placeholder subject";

  const [sendEmail, loading] = withLoading(async () => {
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
    body = "";

    // Trigger a refetch to replace optimistic data with live data
    loadEmails();
  });
</script>

<form on:submit|preventDefault={sendEmail}>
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

  <label for="body" class="mt-6 mb-1 block text-sm font-medium">Body</label>
  <textarea
    class="border-primary-400 w-full rounded-md border p-2"
    name="body"
    id="body"
    bind:value={body}
    placeholder="Hello, check bellow our newsletter for this month..."
    rows="6"
  />

  <button
    class="bg-primary-600 hover:bg-primary-700 mt-6 ml-auto block cursor-pointer rounded-md px-7 py-2 font-medium text-white disabled:cursor-not-allowed disabled:opacity-50"
    type="submit"
    disabled={$loading}
  >
    Send
  </button>
</form>
