/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { LessonExample } from './LessonExample';
import type { LessonExercise } from './LessonExercise';
export type LessonDetail = {
    notion: string;
    family: string;
    title: string;
    duration_minutes?: number;
    rule: Array<string>;
    examples: Array<LessonExample>;
    trap?: string;
    tip?: string;
    exercises: Array<LessonExercise>;
    best_score?: (number | null);
};

