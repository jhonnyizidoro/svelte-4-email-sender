<script lang="ts">
  import EmailList from "../lib/EmailList.svelte";
  import EmailListFilters from "../lib/EmailListFilters.svelte";
  import SendEmailForm from "../lib/SendEmailForm.svelte";
</script>

<main class="mx-auto max-w-[97%]">
  <SendEmailForm />
  <EmailListFilters statusEnabled toEnabled subjectEnabled />
  <EmailList />
</main>
