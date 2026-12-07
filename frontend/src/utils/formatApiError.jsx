export function formatApiError(error, fallback = "Terjadi kesalahan") {
  if (typeof error === "string" && error) {
    return error;
  }

  if (Array.isArray(error)) {
    const messages = error.map((item) => {
      if (typeof item === "string") {
        return item;
      }

      if (item && typeof item === "object") {
        const field = Array.isArray(item.loc)
          ? item.loc.filter((part) => part !== "body").join(".")
          : "";
        const message = typeof item.msg === "string"
          ? item.msg
          : JSON.stringify(item);
        return field ? `${field}: ${message}` : message;
      }

      return String(item);
    }).join("; ");
    return messages || fallback;
  }

  if (error && typeof error === "object") {
    if (typeof error.message === "string") {
      return error.message;
    }

    return JSON.stringify(error);
  }

  return fallback;
}
