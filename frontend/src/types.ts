export type EmailStatus = "SENT" | "PENDING" | "FAILED";

export type Email = {
  id: string;
  to: string;
  subject: string;
  preview: string;
  status: EmailStatus;
  created_at: string;
};
