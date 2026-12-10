<script setup lang="ts">
import { site } from "~/config/site";
import { landing } from "~/data/landing";

const { ctaFinal } = landing;
</script>

<template>
  <section class="px-4 pb-24 sm:px-6 lg:px-8">
    <div
      v-reveal
      class="featured-panel mx-auto flex max-w-5xl flex-col items-center rounded-[2.5rem_0.5rem] px-6 py-14 text-center text-white shadow-brand sm:px-12"
    >
      <h2 class="font-heading text-3xl font-extrabold tracking-tight sm:text-4xl">{{ ctaFinal.title }}</h2>
      <p class="mt-4 max-w-xl text-lg leading-relaxed text-white/80">{{ ctaFinal.subtitle }}</p>
      <AppCta
        :to="site.primaryCta.to"
        :label="site.primaryCta.label"
        icon="pi pi-arrow-right"
        variant="light"
        class="mt-8"
      />
      <p class="mt-4 flex items-center gap-2 text-sm text-white/70">
        <i class="pi pi-check-circle text-accent-400" />
        {{ landing.hero.reassurance }}
      </p>
    </div>
  </section>
</template>