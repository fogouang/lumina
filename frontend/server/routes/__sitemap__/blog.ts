import type { SuccessResponse_list_SitemapEntry__ } from "#shared/api/models/SuccessResponse_list_SitemapEntry__";

/** Articles publiés pour le sitemap (lus directement dans le backend). */
export default defineSitemapEventHandler(async (event) => {
  const config = useRuntimeConfig(event);
  const origin = String(config.apiInternalUrl || config.public.apiBaseUrl || "");
  try {
    const res = await $fetch<SuccessResponse_list_SitemapEntry__>(`${origin}/api/v1/blog/sitemap`);
    return (res.data ?? []).map((entry) => ({ loc: entry.path, lastmod: entry.lastmod }));
  } catch {
    // Backend injoignable : le sitemap reste valide, sans les articles
    return [];
  }
});