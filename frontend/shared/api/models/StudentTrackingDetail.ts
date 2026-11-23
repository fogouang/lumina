/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { ActivityDay } from './ActivityDay';
import type { OralExpressionTrackingItem } from './OralExpressionTrackingItem';
import type { SeriesTrackingItem } from './SeriesTrackingItem';
import type { StudentTrackingRow } from './StudentTrackingRow';
import type { WrittenExpressionTrackingItem } from './WrittenExpressionTrackingItem';
export type StudentTrackingDetail = {
    student: StudentTrackingRow;
    heatmap: Array<ActivityDay>;
    series: Array<SeriesTrackingItem>;
    written_expressions: Array<WrittenExpressionTrackingItem>;
    oral_expressions: Array<OralExpressionTrackingItem>;
};

