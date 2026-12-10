<script setup lang="ts">
import { site } from "~/config/site";
import { landing } from "~/data/landing";

const { prix } = landing;

const centresWhatsapp = `${site.supportWhatsapp}?text=${encodeURIComponent(
  "Bonjour, je dirige un centre de formation et je voudrais connaître l'offre Centres d'OCanada.",
)}`;
</script>

<template>
  <section id="tarifs" class="scroll-mt-24 px-4 py-20 sm:px-6 lg:px-8 lg:py-28">
    <div class="mx-auto max-w-7xl">
      <SectionHeading :eyebrow="prix.eyebrow" :title="prix.title" :subtitle="prix.subtitle" />

      <div class="mt-16 grid items-stretch gap-6 lg:grid-cols-3">
        <div v-reveal>
          <LandingPrixCard v-bind="prix.gratuit">
            <template #cta>
              <AppCta :to="site.primaryCta.to" :label="site.primaryCta.shortLabel" variant="outline" size="md" class="w-full" />
            </template>
          </LandingPrixCard>
        </div>

        <div v-reveal="{ delay: 100 }">
          <LandingPrixCard v-bind="prix.essentiel" featured>
            <template #cta>
              <AppCta
                :to="site.primaryCta.to"
                :label="site.primaryCta.label"
                icon="pi pi-arrow-right"
                variant="light"
                size="md"
                class="w-full"
              />
              <p class="mt-3 text-center text-xs text-white/75">{{ prix.essentiel.footnote }}</p>
            </template>
          </LandingPrixCard>
        </div>

        <div v-reveal="{ delay: 200 }">
          <LandingPrixCard v-bind="prix.centres">
            <template #cta>
              <AppCta
                :to="centresWhatsapp"
                external
                :label="prix.centres.cta"
                icon="pi pi-whatsapp"
                icon-pos="left"
                variant="outline"
                size="md"
                class="w-full"
              />
            </template>
          </LandingPrixCard>
        </div>
      </div>

      <p class="mt-10 text-center text-sm text-muted">
        Vous préférez payer à la journée ?
        <NuxtLink to="/tarifs" class="font-semibold text-primary hover:underline">Voir toutes les formules</NuxtLink>
      </p>
    </div>
  </section>
</template>