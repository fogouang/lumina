import { StudentTrackingRow } from "#shared/api/models/StudentTrackingRow";
import { site } from "~/config/site";

const Status = StudentTrackingRow.status;

const STATUS_UI = {
  [Status.ACTIVE]: {
    label: "Actif",
    badge: "bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300",
    dot: "bg-emerald-500",
  },
  [Status.FOLLOW_UP]: {
    label: "À relancer",
    badge: "bg-amber-100 text-amber-700 dark:bg-amber-500/15 dark:text-amber-300",
    dot: "bg-amber-500",
  },
  [Status.INACTIVE]: {
    label: "Inactif",
    badge: "bg-red-100 text-red-700 dark:bg-red-500/15 dark:text-red-300",
    dot: "bg-red-500",
  },
  [Status.NEVER_STARTED]: {
    label: "Jamais commencé",
    badge: "bg-card-2 text-muted",
    dot: "bg-faint",
  },
};

const ATTEMPT_STATUS_UI: Record<string, { label: string; badge: string }> = {
  completed: {
    label: "Terminée",
    badge: "bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300",
  },
  in_progress: {
    label: "En cours",
    badge: "bg-amber-100 text-amber-700 dark:bg-amber-500/15 dark:text-amber-300",
  },
  abandoned: {
    label: "Abandonnée",
    badge: "bg-red-100 text-red-700 dark:bg-red-500/15 dark:text-red-300",
  },
};

/** Logique partagée du suivi : liste des étudiants et fiche détaillée. */
export function useStudentTracking() {
  function statusUi(status: StudentTrackingRow.status) {
    return STATUS_UI[status];
  }

  function attemptStatusUi(status: string) {
    return ATTEMPT_STATUS_UI[status] ?? { label: status, badge: "bg-card-2 text-muted" };
  }

  function initials(r: StudentTrackingRow): string {
    return `${r.first_name?.[0] ?? ""}${r.last_name?.[0] ?? ""}`.toUpperCase();
  }

  function lastActivityLabel(r: StudentTrackingRow): string {
    if (r.days_idle === null) return "Aucune activité";
    if (r.days_idle === 0) return "Actif aujourd'hui";
    if (r.days_idle === 1) return "Actif hier";
    return `Il y a ${r.days_idle} jours`;
  }

  function formatScore(n: number | null | undefined): string {
    if (n == null) return "-";
    return Number.isInteger(n) ? String(n) : n.toFixed(1);
  }

  function scoreClass(score: number | null | undefined, max: number): string {
    if (score == null) return "text-faint";
    const ratio = score / max;
    if (ratio >= 0.65) return "text-emerald-600 dark:text-emerald-400";
    if (ratio >= 0.5) return "text-amber-600 dark:text-amber-400";
    return "text-red-600 dark:text-red-400";
  }

  function formatDuration(seconds: number | null | undefined): string {
    if (seconds == null) return "-";
    const h = Math.floor(seconds / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    const s = seconds % 60;
    const mm = String(m).padStart(2, "0");
    const ss = String(s).padStart(2, "0");
    return h > 0 ? `${h}:${mm}:${ss}` : `${m}:${ss}`;
  }

  function formatDate(d: string, withTime = false): string {
    return new Date(d).toLocaleDateString("fr-FR", {
      day: "2-digit",
      month: "short",
      year: "numeric",
      ...(withTime ? { hour: "2-digit", minute: "2-digit" } : {}),
    });
  }

  function relanceMessage(r: StudentTrackingRow): string {
    const name = r.first_name;
    const sub = r.subscription;
    const isLive = !!sub && sub.days_left >= 0;
    const daysLeft = isLive
      ? ` Il ne vous reste que ${sub!.days_left} jour${sub!.days_left > 1 ? "s" : ""} d'abonnement.`
      : "";

    if (sub && !isLive) {
      return `Bonjour ${name}, votre abonnement ${site.name} a expiré. Répondez à ce message pour le renouveler et continuer votre préparation au TCF Canada.`;
    }

    switch (r.status) {
      case Status.NEVER_STARTED:
        return `Bonjour ${name}, bienvenue sur ${site.name} ! Vous n'avez pas encore commencé votre préparation.${daysLeft} Lancez votre première série aujourd'hui : chaque jour compte pour réussir votre TCF Canada.`;
      case Status.FOLLOW_UP:
        return `Bonjour ${name}, ça fait ${r.days_idle} jours qu'on ne vous a pas vu sur ${site.name}.${daysLeft} Une série aujourd'hui suffit pour garder le rythme !`;
      case Status.INACTIVE:
        return `Bonjour ${name}, ça fait ${r.days_idle} jours que vous n'avez pas pratiqué sur ${site.name}.${daysLeft} Reprenez dès aujourd'hui avec une série de compréhension ou une expression écrite, ne laissez pas filer votre préparation.`;
      default:
        return `Bonjour ${name}, bravo pour votre régularité sur ${site.name} ! Continuez comme ça, c'est la clé pour réussir votre TCF Canada.`;
    }
  }

  function whatsappUrl(r: StudentTrackingRow): string {
    const phone = (r.phone ?? "").replace(/\D/g, "");
    return `https://wa.me/${phone}?text=${encodeURIComponent(relanceMessage(r))}`;
  }

  return {
    Status,
    statusUi,
    attemptStatusUi,
    initials,
    lastActivityLabel,
    formatScore,
    scoreClass,
    formatDuration,
    formatDate,
    whatsappUrl,
  };
}