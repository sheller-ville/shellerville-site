// The case study generator in /gen is source, not a page. Edge paths ignore letter case, which the redirect in netlify.toml does not.
export const config = { path: ["/gen", "/gen/*"] };

export default () => new Response("Not found", { status: 404 });
