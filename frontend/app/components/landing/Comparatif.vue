<script setup lang="ts">
import { landing } from "~/data/landing";

const { comparatif } = landing;
</script>

<template>
  <section class="border-y border-line bg-card px-4 py-20 sm:px-6 lg:px-8 lg:py-28">
    <div class="mx-auto max-w-4xl">
      <SectionHeading :eyebrow="comparatif.eyebrow" :title="comparatif.title" />

      <div v-reveal class="mt-12 overflow-hidden rounded-card border border-line bg-canvas shadow-soft">
        <table class="w-full text-left text-sm">
          <thead>
            <tr class="border-b border-line">
              <th scope="col" class="px-3 py-4 sm:px-5 font-semibold text-muted"><span class="sr-only">Critère</span></th>
              <th scope="col" class="brand-gradient w-[28%] px-3 py-4 sm:px-5 text-center font-heading font-bold text-white">
                {{ comparatif.columns.us }}
              </th>
              <th scope="col" class="w-[28%] px-3 py-4 sm:px-5 text-center font-heading font-bold text-muted">
                {{ comparatif.columns.them }}
              </th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in comparatif.rows" :key="row.label" class="border-b border-line last:border-b-0">
              <th scope="row" class="px-3 py-4 sm:px-5 font-medium text-ink">{{ row.label }}</th>
              <LandingComparatifCell :value="row.us" highlight />
              <LandingComparatifCell :value="row.them" />
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>
</template>