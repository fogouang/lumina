<template>
  <div class="flex flex-col items-center gap-3 rounded-card border border-line bg-card px-6 py-12 text-center shadow-soft">
    <span class="grid size-14 place-items-center rounded-leaf bg-card-2 text-faint">
      <i class="pi pi-lock text-2xl" />
    </span>
    <p class="font-heading text-base font-bold text-ink">Leçon réservée aux abonnés</p>
    <p class="max-w-sm text-sm text-muted">
      Votre essai donne accès à quelques leçons. Abonnez-vous pour débloquer toute la remise à niveau.
    </p>
    <AppCta to="/tarifs" label="Voir les offres" icon="pi pi-crown" size="md" />
  </div>
</template>