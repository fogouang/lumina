/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { LessonResultRequest } from '../models/LessonResultRequest';
import type { SuccessResponse_LessonCatalog_ } from '../models/SuccessResponse_LessonCatalog_';
import type { SuccessResponse_LessonDetail_ } from '../models/SuccessResponse_LessonDetail_';
import type { SuccessResponse_LessonProgressResponse_ } from '../models/SuccessResponse_LessonProgressResponse_';
import type { CancelablePromise } from '../core/CancelablePromise';
import { OpenAPI } from '../core/OpenAPI';
import { request as __request } from '../core/request';
export class LessonsService {
    /**
     * Catalogue de la remise à niveau
     * @param accessToken
     * @returns SuccessResponse_LessonCatalog_ Successful Response
     * @throws ApiError
     */
    public static getCatalogApiV1LessonsGet(
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_LessonCatalog_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/lessons',
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * Une fiche de remise à niveau
     * @param notion
     * @param accessToken
     * @returns SuccessResponse_LessonDetail_ Successful Response
     * @throws ApiError
     */
    public static getLessonApiV1LessonsNotionGet(
        notion: string,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_LessonDetail_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/lessons/{notion}',
            path: {
                'notion': notion,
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
     * Enregistrer le résultat des exercices d'une fiche
     * @param notion
     * @param requestBody
     * @param accessToken
     * @returns SuccessResponse_LessonProgressResponse_ Successful Response
     * @throws ApiError
     */
    public static saveResultApiV1LessonsNotionResultPost(
        notion: string,
        requestBody: LessonResultRequest,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_LessonProgressResponse_> {
        return __request(OpenAPI, {
            method: 'POST',
            url: '/api/v1/lessons/{notion}/result',
            path: {
                'notion': notion,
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
}
