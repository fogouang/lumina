/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
/**
 * Une tentative d'une série, avec ses scores par module passé.
 */
export type AttemptTrackingItem = {
    attempt_id: string;
    status: string;
    started_at: string;
    completed_at: (string | null);
    duration_seconds: (number | null);
    co_score?: (number | null);
    co_correct?: (number | null);
    co_total?: (number | null);
    ce_score?: (number | null);
    ce_correct?: (number | null);
    ce_total?: (number | null);
};

