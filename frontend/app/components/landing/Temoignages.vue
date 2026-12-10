<script setup lang="ts">
import { landing } from "~/data/landing";

const { temoignages } = landing;
</script>

<template>
  <!-- Masquée tant qu'il n'y a pas de vrai témoignage dans data/landing.ts -->
  <section v-if="temoignages.items.length" id="temoignages" class="scroll-mt-24 px-4 py-20 sm:px-6 lg:px-8 lg:py-28">
    <div class="mx-auto max-w-7xl">
      <SectionHeading :eyebrow="temoignages.eyebrow" :title="temoignages.title" />

      <div class="mt-12 columns-1 gap-6 md:columns-2 lg:columns-3">
        <figure
          v-for="(item, i) in temoignages.items"
          :key="item.name + item.quote"
          v-reveal="{ delay: (i % 3) * 100 }"
          class="mb-6 break-inside-avoid rounded-card border border-line bg-card p-7 shadow-soft"
        >
          <blockquote class="leading-relaxed text-ink">« {{ item.quote }} »</blockquote>
          <figcaption class="mt-5 flex items-center gap-3">
            <img
              v-if="item.avatar"
              :src="item.avatar"
              :alt="item.name"
              width="44"
              height="44"
              loading="lazy"
              class="size-11 rounded-full object-cover"
            />
            <div>
              <p class="font-semibold text-ink">{{ item.name }}</p>
              <p class="text-sm text-muted">{{ item.detail }}</p>
            </div>
          </figcaption>
        </figure>
      </div>
    </div>
  </section>
</template>