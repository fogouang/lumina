/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { SkillStats } from './SkillStats';
import type { SubscriptionInfo } from './SubscriptionInfo';
export type StudentTrackingRow = {
    user_id: string;
    first_name: string;
    last_name: string;
    phone: (string | null);
    email: (string | null);
    registered_at: string;
    referrer_name?: (string | null);
    status: StudentTrackingRow.status;
    last_activity_date: (string | null);
    days_idle: (number | null);
    active_days_last_7: number;
    subscription: (SubscriptionInfo | null);
    co: SkillStats;
    ce: SkillStats;
    ee: SkillStats;
    eo: SkillStats;
};
export namespace StudentTrackingRow {
    export enum status {
        ACTIVE = 'active',
        FOLLOW_UP = 'follow_up',
        INACTIVE = 'inactive',
        NEVER_STARTED = 'never_started',
    }
}

