import type { ArticleCreate } from "#shared/api/models/ArticleCreate";
import type { ArticleUpdate } from "#shared/api/models/ArticleUpdate";
import type { SuccessResponse_ArticleAdmin_ } from "#shared/api/models/SuccessResponse_ArticleAdmin_";
import type { SuccessResponse_dict_ } from "#shared/api/models/SuccessResponse_dict_";
import type { SuccessResponse_list_ArticleAdmin__ } from "#shared/api/models/SuccessResponse_list_ArticleAdmin__";

/** Gestion des articles depuis l'admin (pages rendues côté navigateur). */
export function useBlogAdmin() {
  const { get, post, patch, del } = useApi();
  const base = "/v1/blog/admin/articles";

  return {
    list: () => get<SuccessResponse_list_ArticleAdmin__>(base),
    getOne: (id: string) => get<SuccessResponse_ArticleAdmin_>(`${base}/${id}`),
    create: (data: ArticleCreate) => post<SuccessResponse_ArticleAdmin_>(base, data),
    update: (id: string, data: ArticleUpdate) => patch<SuccessResponse_ArticleAdmin_>(`${base}/${id}`, data),
    remove: (id: string) => del<SuccessResponse_dict_>(`${base}/${id}`),
  };
}