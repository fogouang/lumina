<script setup lang="ts">
import { landing } from "~/data/landing";

const { inclus } = landing;
</script>

<template>
  <section class="px-4 py-20 sm:px-6 lg:px-8 lg:py-28">
    <div class="mx-auto max-w-7xl">
      <SectionHeading :eyebrow="inclus.eyebrow" :title="inclus.title" :subtitle="inclus.subtitle" />

      <!-- Les 4 épreuves (liens internes vers les pages épreuves) -->
      <ul class="mt-12 grid grid-cols-2 gap-3 lg:grid-cols-4">
        <li v-for="(epreuve, i) in inclus.epreuves" :key="epreuve.to" v-reveal="{ delay: i * 80 }">
          <NuxtLink
            :to="epreuve.to"
            class="group flex items-center gap-3 rounded-card border border-line bg-card p-4 shadow-soft transition-all duration-300 ease-spring hover:-translate-y-1 hover:border-primary-200 hover:shadow-lift dark:hover:border-primary-800"
          >
            <span
              class="grid size-10 shrink-0 place-items-center rounded-leaf bg-primary-50 text-primary-700 dark:bg-primary-950 dark:text-primary-300"
            >
              <i :class="epreuve.icon" />
            </span>
            <span class="text-sm font-semibold text-ink group-hover:text-primary">{{ epreuve.label }}</span>
          </NuxtLink>
        </li>
      </ul>

      <!-- Les fonctionnalités -->
      <div class="mt-6 grid gap-6 sm:grid-cols-2">
        <article
          v-for="(feature, i) in inclus.features"
          :key="feature.title"
          v-reveal="{ delay: i * 100 }"
          class="rounded-card border border-line bg-card p-7 shadow-soft"
        >
          <span class="grid size-12 place-items-center rounded-[1.2rem_0.4rem] bg-accent-400 text-accent-950 shadow-soft">
            <i :class="[feature.icon, 'text-lg']" />
          </span>
          <h3 class="mt-5 font-heading text-xl font-bold text-ink">{{ feature.title }}</h3>
          <p class="mt-2 leading-relaxed text-muted">{{ feature.desc }}</p>
        </article>
      </div>
    </div>
  </section>
</template>