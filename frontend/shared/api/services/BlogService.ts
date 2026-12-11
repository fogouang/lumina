/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { ArticleCreate } from '../models/ArticleCreate';
import type { ArticleUpdate } from '../models/ArticleUpdate';
import type { SuccessResponse_ArticleAdmin_ } from '../models/SuccessResponse_ArticleAdmin_';
import type { SuccessResponse_ArticleDetail_ } from '../models/SuccessResponse_ArticleDetail_';
import type { SuccessResponse_ArticleListResponse_ } from '../models/SuccessResponse_ArticleListResponse_';
import type { SuccessResponse_dict_ } from '../models/SuccessResponse_dict_';
import type { SuccessResponse_list_ArticleAdmin__ } from '../models/SuccessResponse_list_ArticleAdmin__';
import type { SuccessResponse_list_SitemapEntry__ } from '../models/SuccessResponse_list_SitemapEntry__';
import type { CancelablePromise } from '../core/CancelablePromise';
import { OpenAPI } from '../core/OpenAPI';
import { request as __request } from '../core/request';
export class BlogService {
    /**
     * [Admin] Tous les articles
     * @param accessToken
     * @returns SuccessResponse_list_ArticleAdmin__ Successful Response
     * @throws ApiError
     */
    public static adminListApiV1BlogAdminArticlesGet(
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_list_ArticleAdmin__> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/blog/admin/articles',
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * [Admin] Créer un article
     * @param requestBody
     * @param accessToken
     * @returns SuccessResponse_ArticleAdmin_ Successful Response
     * @throws ApiError
     */
    public static adminCreateApiV1BlogAdminArticlesPost(
        requestBody: ArticleCreate,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_ArticleAdmin_> {
        return __request(OpenAPI, {
            method: 'POST',
            url: '/api/v1/blog/admin/articles',
            cookies: {
                'access_token': accessToken,
            },
            body: requestBody,
            mediaType: 'application/json',
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * [Admin] Un article
     * @param articleId
     * @param accessToken
     * @returns SuccessResponse_ArticleAdmin_ Successful Response
     * @throws ApiError
     */
    public static adminGetApiV1BlogAdminArticlesArticleIdGet(
        articleId: string,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_ArticleAdmin_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/blog/admin/articles/{article_id}',
            path: {
                'article_id': articleId,
            },
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * [Admin] Modifier un article
     * @param articleId
     * @param requestBody
     * @param accessToken
     * @returns SuccessResponse_ArticleAdmin_ Successful Response
     * @throws ApiError
     */
    public static adminUpdateApiV1BlogAdminArticlesArticleIdPatch(
        articleId: string,
        requestBody: ArticleUpdate,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_ArticleAdmin_> {
        return __request(OpenAPI, {
            method: 'PATCH',
            url: '/api/v1/blog/admin/articles/{article_id}',
            path: {
                'article_id': articleId,
            },
            cookies: {
                'access_token': accessToken,
            },
            body: requestBody,
            mediaType: 'application/json',
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * [Admin] Supprimer un article
     * @param articleId
     * @param accessToken
     * @returns SuccessResponse_dict_ Successful Response
     * @throws ApiError
     */
    public static adminDeleteApiV1BlogAdminArticlesArticleIdDelete(
        articleId: string,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_dict_> {
        return __request(OpenAPI, {
            method: 'DELETE',
            url: '/api/v1/blog/admin/articles/{article_id}',
            path: {
                'article_id': articleId,
            },
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * Articles publiés
     * @param theme
     * @param limit
     * @param offset
     * @returns SuccessResponse_ArticleListResponse_ Successful Response
     * @throws ApiError
     */
    public static listArticlesApiV1BlogArticlesGet(
        theme?: (string | null),
        limit: number = 12,
        offset?: number,
    ): CancelablePromise<SuccessResponse_ArticleListResponse_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/blog/articles',
            query: {
                'theme': theme,
                'limit': limit,
                'offset': offset,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * Adresses du blog pour le sitemap
     * @returns SuccessResponse_list_SitemapEntry__ Successful Response
     * @throws ApiError
     */
    public static sitemapApiV1BlogSitemapGet(): CancelablePromise<SuccessResponse_list_SitemapEntry__> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/blog/sitemap',
        });
    }
    /**
     * Un article publié
     * @param slug
     * @returns SuccessResponse_ArticleDetail_ Successful Response
     * @throws ApiError
     */
    public static getArticleApiV1BlogArticlesSlugGet(
        slug: string,
    ): CancelablePromise<SuccessResponse_ArticleDetail_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/blog/articles/{slug}',
            path: {
                'slug': slug,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
}
