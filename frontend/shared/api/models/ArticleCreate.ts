/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
export type ArticleCreate = {
    title: string;
    slug?: (string | null);
    seo_title: string;
    meta_description: string;
    excerpt?: string;
    focus_keyword?: (string | null);
    theme: ArticleCreate.theme;
    is_pillar?: boolean;
    content_md?: string;
    cover_image_url?: (string | null);
    cover_alt?: (string | null);
    author_name?: string;
    status?: ArticleCreate.status;
};
export namespace ArticleCreate {
    export enum theme {
        ECRIT = 'ecrit',
        ORAL = 'oral',
        COMPREHENSION = 'comprehension',
        EXAMEN = 'examen',
    }
    export enum status {
        DRAFT = 'draft',
        PUBLISHED = 'published',
    }
}

