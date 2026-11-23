/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
export type WrittenExpressionTrackingItem = {
    source: WrittenExpressionTrackingItem.source;
    submitted_at: string;
    overall_score: (number | null);
    cecrl_level: (string | null);
    structure_score?: (number | null);
    cohesion_score?: (number | null);
    vocabulary_score?: (number | null);
    grammar_score?: (number | null);
    task_score?: (number | null);
    series_number?: (number | null);
    subject?: (string | null);
};
export namespace WrittenExpressionTrackingItem {
    export enum source {
        SIMULATOR = 'simulator',
        SERIES = 'series',
    }
}

