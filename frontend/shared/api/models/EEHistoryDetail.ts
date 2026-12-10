/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { EECombinedCorrectionResponse } from './EECombinedCorrectionResponse';
/**
 * Une copie d'EE passée, avec sa correction, pour la rouvrir depuis l'historique.
 */
export type EEHistoryDetail = {
    source: string;
    series_number?: (number | null);
    created_at: string;
    texts: Array<string>;
    subjects: Array<string>;
    documents?: Array<string>;
    correction?: (EECombinedCorrectionResponse | null);
};

