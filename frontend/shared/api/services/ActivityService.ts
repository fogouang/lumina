/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { SuccessResponse_ActivitySummary_ } from '../models/SuccessResponse_ActivitySummary_';
import type { SuccessResponse_list_StudentTrackingRow__ } from '../models/SuccessResponse_list_StudentTrackingRow__';
import type { SuccessResponse_StudentTrackingDetail_ } from '../models/SuccessResponse_StudentTrackingDetail_';
import type { WeeklyGoalUpdate } from '../models/WeeklyGoalUpdate';
import type { CancelablePromise } from '../core/CancelablePromise';
import { OpenAPI } from '../core/OpenAPI';
import { request as __request } from '../core/request';
export class ActivityService {
    /**
     * Mon assiduité
     * Calendrier d'activité, séries, semaine en cours et objectif.
     * @param accessToken
     * @returns SuccessResponse_ActivitySummary_ Successful Response
     * @throws ApiError
     */
    public static myActivityApiV1ActivityMeGet(
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_ActivitySummary_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/activity/me',
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * Modifier mon objectif hebdomadaire
     * @param requestBody
     * @param accessToken
     * @returns SuccessResponse_ActivitySummary_ Successful Response
     * @throws ApiError
     */
    public static updateMyGoalApiV1ActivityMeGoalPatch(
        requestBody: WeeklyGoalUpdate,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_ActivitySummary_> {
        return __request(OpenAPI, {
            method: 'PATCH',
            url: '/api/v1/activity/me/goal',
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
     * [Admin] Suivi de tous les étudiants
     * @param accessToken
     * @returns SuccessResponse_list_StudentTrackingRow__ Successful Response
     * @throws ApiError
     */
    public static adminStudentsTrackingApiV1ActivityStudentsGet(
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_list_StudentTrackingRow__> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/activity/students',
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * [Ambassadeur] Suivi de mes filleuls
     * @param accessToken
     * @returns SuccessResponse_list_StudentTrackingRow__ Successful Response
     * @throws ApiError
     */
    public static ambassadorStudentsTrackingApiV1ActivityAmbassadorStudentsGet(
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_list_StudentTrackingRow__> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/activity/ambassador/students',
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
    /**
     * [Admin] Fiche de suivi d'un étudiant
     * @param userId
     * @param accessToken
     * @returns SuccessResponse_StudentTrackingDetail_ Successful Response
     * @throws ApiError
     */
    public static adminStudentDetailApiV1ActivityStudentsUserIdGet(
        userId: string,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_StudentTrackingDetail_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/activity/students/{user_id}',
            path: {
                'user_id': userId,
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
     * [Ambassadeur] Fiche de suivi d'un filleul
     * @param userId
     * @param accessToken
     * @returns SuccessResponse_StudentTrackingDetail_ Successful Response
     * @throws ApiError
     */
    public static ambassadorStudentDetailApiV1ActivityAmbassadorStudentsUserIdGet(
        userId: string,
        accessToken?: (string | null),
    ): CancelablePromise<SuccessResponse_StudentTrackingDetail_> {
        return __request(OpenAPI, {
            method: 'GET',
            url: '/api/v1/activity/ambassador/students/{user_id}',
            path: {
                'user_id': userId,
            },
            cookies: {
                'access_token': accessToken,
            },
            errors: {
                422: `Validation Error`,
            },
        });
    }
}
