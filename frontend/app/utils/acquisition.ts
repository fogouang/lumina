// Choix du champ « Comment nous avez-vous connus ? » à l'inscription
import { AcquisitionSource } from "#shared/api/models/AcquisitionSource";

export const ACQUISITION_OPTIONS = [
  { label: "Facebook", value: AcquisitionSource.FACEBOOK },
  { label: "TikTok", value: AcquisitionSource.TIKTOK },
  { label: "Google", value: AcquisitionSource.GOOGLE },
  { label: "WhatsApp", value: AcquisitionSource.WHATSAPP },
  { label: "Un ambassadeur OCanada", value: AcquisitionSource.AMBASSADEUR },
  { label: "Mon centre de formation", value: AcquisitionSource.CENTRE },
  { label: "Autre", value: AcquisitionSource.AUTRE },
];