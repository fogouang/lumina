<script setup lang="ts">
import { site } from "~/config/site";
import { landing } from "~/data/landing";

const { hero } = landing;

// Versions claires des variables du design system, pour le fond sombre du hero
const darkSurfaceVars = {
  "--app-text-gradient":
    "linear-gradient(120deg, var(--p-brand-200) 0%, var(--p-brand-400) 55%, var(--p-accent-400) 100%)",
};
</script>

<template>
  <section
    class="relative isolate flex min-h-[92vh] items-center overflow-hidden"
    :style="darkSurfaceVars"
  >
    <!-- Image de fond -->
    <div class="absolute inset-0 -z-10">
      <img
        src="/images/hero.webp"
        alt=""
        width="1920"
        height="1280"
        fetchpriority="high"
        decoding="async"
        class="hero-zoom h-full w-full object-cover object-[70%_20%]"
      />
      <!-- Voile de marque : dense à gauche pour le texte, léger à droite pour la photo -->
      <div
        class="absolute inset-0 bg-linear-to-r from-primary-950/95 via-primary-950/80 to-primary-950/30"
      />
      <div
        class="absolute inset-0 bg-linear-to-t from-primary-950/60 via-transparent to-primary-950/40"
      />
      <!-- Halo jaune -->
      <div
        class="animate-float absolute -left-24 bottom-0 size-104 rounded-full bg-accent-400/15 blur-3xl"
      />
      <!-- Fondu vers la section suivante -->
      <div
        class="absolute inset-x-0 bottom-0 h-32 bg-linear-to-b from-transparent to-canvas"
      />
    </div>

    <div
      class="mx-auto grid w-full max-w-7xl items-center gap-12 px-4 pb-28 pt-32 sm:px-6 lg:grid-cols-[1.2fr_1fr] lg:px-8 lg:pt-40"
    >
      <!-- Texte -->
      <div>
        <h1
          v-reveal="{ delay: 100 }"
          class="mt-6 max-w-2xl font-heading text-4xl font-extrabold leading-[1.08] tracking-tight text-white sm:text-5xl lg:text-6xl"
        >
          {{ hero.titleStart }}
          <span class="text-accent-400">{{ hero.titleHighlight }}</span>
          {{ hero.titleEnd }}
        </h1>

        <p
          v-reveal="{ delay: 200 }"
          class="mt-6 max-w-xl text-lg leading-relaxed text-white/80"
        >
          {{ hero.subtitle }}
        </p>

        <div
          v-reveal="{ delay: 300 }"
          class="mt-10 flex flex-col items-start gap-3"
        >
          <AppCta
            :to="site.primaryCta.to"
            :label="site.primaryCta.label"
            icon="pi pi-arrow-right"
            variant="light"
          />
          <p class="flex items-center gap-2 text-sm text-white/70">
            <i class="pi pi-check-circle text-accent-400" />
            {{ hero.reassurance }}
          </p>
        </div>

        <ul
          v-reveal="{ delay: 400 }"
          class="mt-12 flex max-w-xl flex-wrap gap-3 border-t border-white/20 pt-8"
        >
          <li
            v-for="chip in hero.chips"
            :key="chip.label"
            class="inline-flex items-center gap-2 rounded-full border border-white/20 bg-white/10 px-4 py-2 text-sm font-medium text-white backdrop-blur-sm"
          >
            <i :class="[chip.icon, 'text-accent-400']" />
            {{ chip.label }}
          </li>
        </ul>
      </div>

      <!-- Aperçu d'une correction (desktop) -->
      <div class="hidden lg:block">
        <LandingHeroCorrectionCard v-reveal="{ from: 'right', delay: 500 }" />
      </div>
    </div>
  </section>
</template>

<style scoped>
/* Léger zoom arrière de l'image au chargement */
.hero-zoom {
  animation: hero-zoom 1.8s var(--ease-spring) both;
}

@keyframes hero-zoom {
  from {
    transform: scale(1.08);
  }
  to {
    transform: scale(1);
  }
}

@media (prefers-reduced-motion: reduce) {
  .hero-zoom {
    animation: none;
  }
}
</style>
