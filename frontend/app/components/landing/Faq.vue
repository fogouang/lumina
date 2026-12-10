<script setup lang="ts">
import { useJsonLd } from "~/composables/useJsonLd";
import { homeFaqs as faqs } from "~/data/faq";

useJsonLd("faq", {
  "@type": "FAQPage",
  mainEntity: faqs.map((item) => ({
    "@type": "Question",
    name: item.q,
    acceptedAnswer: { "@type": "Answer", text: item.a },
  })),
});
</script>

<template>
   <section id="faq" class="scroll-mt-24 px-4 py-20 sm:px-6 lg:px-8 lg:py-28">
    <div
      class="mx-auto grid max-w-7xl gap-12 lg:grid-cols-[0.9fr_1.1fr] lg:gap-16"
    >
      <!-- Colonne gauche : titre + contact -->
      <div class="lg:sticky lg:top-28 lg:self-start">
        <SectionHeading
          align="left"
          eyebrow="FAQ"
          title="Questions fréquentes"
          subtitle="Tout ce que vous devez savoir avant de commencer votre préparation."
        />

        <div v-reveal="{ delay: 240 }" class="mt-10">
          <div
            class="featured-panel rounded-[2rem_0.5rem] p-7 text-white shadow-brand"
          >
            <span
              class="grid size-11 place-items-center rounded-[0.95rem_0.3rem] bg-accent-400 text-accent-950"
            >
              <i class="pi pi-envelope" />
            </span>
            <p class="mt-5 font-heading text-lg font-bold">
              Vous ne trouvez pas votre réponse ?
            </p>
            <p class="mt-1 text-sm text-white/80">
              Notre équipe vous répond rapidement.
            </p>
            <AppCta
              to="/contact"
              label="Contactez-nous"
              icon="pi pi-arrow-right"
              variant="light"
              size="md"
              class="mt-6"
            />
          </div>
        </div>
      </div>

      <!-- Colonne droite : accordéon -->
      <div v-reveal="{ delay: 150 }">
        <Accordion value="0" class="flex flex-col gap-3">
          <AccordionPanel
            v-for="(item, i) in faqs"
            :key="item.q"
            :value="String(i)"
            class="overflow-hidden rounded-card border border-line bg-card shadow-soft transition-all duration-300 ease-spring [&.p-accordionpanel-active]:border-primary-200 [&.p-accordionpanel-active]:shadow-lift dark:[&.p-accordionpanel-active]:border-primary-800"
          >
            <AccordionHeader
              class="bg-card px-6 py-5 text-left font-heading text-[0.9375rem] font-semibold text-ink hover:bg-card-2 [&_.p-accordionheader-toggle-icon]:text-primary"
            >
              {{ item.q }}
            </AccordionHeader>
            <AccordionContent>
              <p
                class="border-t border-line px-6 py-5 text-[0.9375rem] leading-relaxed text-muted"
              >
                {{ item.a }}
              </p>
            </AccordionContent>
          </AccordionPanel>
        </Accordion>
      </div>
    </div>
  </section>
</template>
