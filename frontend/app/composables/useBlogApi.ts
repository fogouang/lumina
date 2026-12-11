import type { SuccessResponse_ArticleDetail_ } from "#shared/api/models/SuccessResponse_ArticleDetail_";
import type { SuccessResponse_ArticleListResponse_ } from "#shared/api/models/SuccessResponse_ArticleListResponse_";

/**
 * Lecture publique du blog.
 * Pendant le rendu serveur, on joint le backend directement (NUXT_API_INTERNAL_URL),
 * car l'adresse relative /api n'est servie que par Nginx, côté navigateur.
 */
export function useBlogApi() {
  const config = useRuntimeConfig();
  const internal = import.meta.server ? String(config.apiInternalUrl || "") : "";
  const base = `${internal || config.public.apiBaseUrl || ""}/api/v1/blog`;

  function listArticles(theme: string | null = null, limit = 50, offset = 0) {
    return $fetch<SuccessResponse_ArticleListResponse_>(`${base}/articles`, {
      query: { theme: theme || undefined, limit, offset },
    });
  }

  function getArticle(slug: string) {
    return $fetch<SuccessResponse_ArticleDetail_>(`${base}/articles/${encodeURIComponent(slug)}`);
  }

  return { listArticles, getArticle };
}