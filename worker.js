const ORIGIN_PREFIX = "https://nghiendev.github.io/lo-trinh-thac-si-ai-duc";

export default {
  async fetch(request) {
    const incoming = new URL(request.url);
    const target = ORIGIN_PREFIX + incoming.pathname + incoming.search;
    const response = await fetch(target, {
      method: request.method,
      redirect: "manual",
      headers: {
        Accept: request.headers.get("Accept") || "*/*",
      },
    });
    const headers = new Headers(response.headers);
    const location = headers.get("Location");
    if (location) {
      headers.set("Location", location.replace(ORIGIN_PREFIX, incoming.origin));
    }
    return new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers,
    });
  },
};
