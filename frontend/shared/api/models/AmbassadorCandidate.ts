/* generated using openapi-typescript-codegen -- do not edit */
/* istanbul ignore file */
/* tslint:disable */
/* eslint-disable */
/**
 * Utilisateur proposé dans la recherche lors de la création d'un contrat.
 * Les comptes se créent par téléphone : l'e-mail est facultatif.
 */
export type AmbassadorCandidate = {
    id: string;
    name: string;
    email?: (string | null);
    phone: (string | null);
    has_active_contract: boolean;
};

