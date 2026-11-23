/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { AttemptTrackingItem } from './AttemptTrackingItem';
export type SeriesTrackingItem = {
    series_id: string;
    series_number: (number | null);
    series_title: (string | null);
    attempts_count: number;
    best_co?: (number | null);
    best_ce?: (number | null);
    last_attempt_at: string;
    attempts: Array<AttemptTrackingItem>;
};

