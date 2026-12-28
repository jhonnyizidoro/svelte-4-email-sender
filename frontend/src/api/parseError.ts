interface FastAPIValidationError {
  loc: (string | number)[];
  msg: string;
  type: string;
}

export interface ParsedApiError {
  message: string;
  fieldErrors: Record<string, string>;
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export function parseFastAPIError(data: any): ParsedApiError {
  const detail = data?.detail;

  // Case 1: Standard HTTPException string
  if (typeof detail === "string") {
    return { message: detail, fieldErrors: {} };
  }

  // Case 2: 422 Validation Error array
  if (Array.isArray(detail)) {
    const fieldErrors: Record<string, string> = {};
    const messages: string[] = [];

    for (const err of detail as FastAPIValidationError[]) {
      // Skip 'body', 'query', or 'path' prefix to get the actual field name
      const fieldPath =
        err.loc.slice(1).join(".") || String(err.loc[0] ?? "general");
      fieldErrors[fieldPath] = err.msg;
      messages.push(`${fieldPath}: ${err.msg}`);
    }

    return {
      message: messages.join(" | ") || "Validation failed",
      fieldErrors,
    };
  }

  // Case 3: Custom object passed to detail, or non-JSON/network error
  if (detail && typeof detail === "object") {
    return {
      message: detail.message || JSON.stringify(detail),
      fieldErrors: {},
    };
  }

  return { message: "An unexpected error occurred.", fieldErrors: {} };
}
