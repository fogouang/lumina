/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { EECorrectionItem } from './EECorrectionItem';
import type { EECriteriaScores } from './EECriteriaScores';
import type { EEGlobalAssessment } from './EEGlobalAssessment';
import type { EETaskFeedback } from './EETaskFeedback';
export type EECombinedCorrectionResponse = {
    global_assessment: EEGlobalAssessment;
    criteria_scores: EECriteriaScores;
    task_feedbacks?: Record<string, EETaskFeedback>;
    corrections?: Array<EECorrectionItem>;
    suggestions?: Array<string>;
};

