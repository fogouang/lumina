<script setup lang="ts">
import { landing } from "~/data/landing";

const { probleme } = landing;
</script>

<template>
  <section class="px-4 py-20 sm:px-6 lg:px-8 lg:py-28">
    <div class="mx-auto grid max-w-7xl items-center gap-12 lg:grid-cols-2 lg:gap-16">
      <SectionHeading
        align="left"
        :eyebrow="probleme.eyebrow"
        :title="probleme.title"
        :subtitle="probleme.subtitle"
      />

      <div v-reveal="{ from: 'right' }" class="rounded-card border border-line bg-card p-7 shadow-soft sm:p-8">
        <ul class="flex flex-col gap-4">
          <li v-for="pain in probleme.pains" :key="pain" class="flex gap-3 text-ink">
            <i class="pi pi-times-circle mt-1 text-red-500" />
            <span class="leading-relaxed">{{ pain }}</span>
          </li>
        </ul>

        <p
          class="mt-7 flex gap-3 rounded-2xl bg-primary-50 p-4 font-semibold text-primary-800 dark:bg-primary-950 dark:text-primary-200"
        >
          <i class="pi pi-check-circle mt-1 text-primary" />
          <span class="leading-relaxed">{{ probleme.answer }}</span>
        </p>
      </div>
    </div>
  </section>
</template>