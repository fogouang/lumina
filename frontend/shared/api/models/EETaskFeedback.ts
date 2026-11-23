/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { EEConsigneElement } from './EEConsigneElement';
import type { EEModelAnswer } from './EEModelAnswer';
import type { EENextLevel } from './EENextLevel';
import type { EETextNote } from './EETextNote';
export type EETaskFeedback = {
    corrected_text?: string;
    main_strengths?: Array<string>;
    main_weaknesses?: Array<string>;
    consigne_elements?: Array<EEConsigneElement>;
    highlights?: Array<EETextNote>;
    model_answer?: (EEModelAnswer | null);
    next_level?: (EENextLevel | null);
    opinion_start?: (string | null);
};

