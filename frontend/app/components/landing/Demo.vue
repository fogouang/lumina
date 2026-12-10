<script setup lang="ts">
import { landing } from "~/data/landing";

const { demo } = landing;
</script>

<template>
  <section class="border-y border-line bg-card px-4 py-20 sm:px-6 lg:px-8 lg:py-28">
    <div class="mx-auto max-w-7xl">
      <SectionHeading :eyebrow="demo.eyebrow" :title="demo.title" :subtitle="demo.subtitle" />

      <div class="mt-14 grid gap-10 lg:grid-cols-[1.6fr_1fr] lg:items-start">
        <!-- Captures réelles -->
        <div class="flex flex-col gap-6">
          <figure v-reveal class="overflow-hidden rounded-card border border-line shadow-lift">
            <img
              :src="demo.image.src"
              :alt="demo.image.alt"
              :width="demo.image.width"
              :height="demo.image.height"
              loading="lazy"
              decoding="async"
              class="h-auto w-full"
            />
          </figure>
          <figure v-reveal="{ delay: 150 }" class="overflow-hidden rounded-card border border-line shadow-soft">
            <img
              :src="demo.secondImage.src"
              :alt="demo.secondImage.alt"
              :width="demo.secondImage.width"
              :height="demo.secondImage.height"
              loading="lazy"
              decoding="async"
              class="h-auto w-full"
            />
          </figure>
        </div>

        <!-- Les 3 points à retenir -->
        <ol class="flex flex-col gap-5">
          <li
            v-for="(point, i) in demo.points"
            :key="point.title"
            v-reveal="{ from: 'right', delay: i * 120 }"
            class="flex gap-4 rounded-card border border-line bg-canvas p-6"
          >
            <span class="brand-gradient grid size-11 shrink-0 place-items-center rounded-leaf text-white shadow-brand">
              <i :class="point.icon" />
            </span>
            <div>
              <h3 class="font-heading text-lg font-bold text-ink">{{ point.title }}</h3>
              <p class="mt-1.5 text-sm leading-relaxed text-muted">{{ point.desc }}</p>
            </div>
          </li>
        </ol>
      </div>
    </div>
  </section>
</template>