/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
import type { ArticleListItem } from './ArticleListItem';
export type ArticleDetail = {
    slug: string;
    title: string;
    excerpt: string;
    theme: string;
    is_pillar: boolean;
    cover_image_url?: (string | null);
    cover_alt?: (string | null);
    reading_minutes: number;
    published_at?: (string | null);
    updated_at: string;
    seo_title: string;
    meta_description: string;
    content_md: string;
    author_name: string;
    pillar?: (ArticleListItem | null);
    related?: Array<ArticleListItem>;
};

