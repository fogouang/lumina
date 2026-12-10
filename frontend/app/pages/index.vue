<script setup lang="ts">
import { pageSeo } from "~/data/seo";
import { site } from "~/config/site";
import { useJsonLd } from "~/composables/useJsonLd";
import { usePageSeo } from "~/composables/usePageSeo";

definePageMeta({ navbarOverlay: true });

usePageSeo(pageSeo.home);

const siteConfig = useSiteConfig();
useJsonLd("organization", {
  "@type": "Organization",
  name: site.name,
  url: siteConfig.url,
  logo: `${siteConfig.url.replace(/\/$/, "")}/images/logo.png`,
  description: site.description,
  parentOrganization: { "@type": "Organization", name: site.company.name, url: site.company.url },
  contactPoint: {
    "@type": "ContactPoint",
    telephone: site.contact.phone,
    contactType: "customer support",
    areaServed: "CM",
    availableLanguage: "French",
  },
});
</script>

<template>
  <div>
    <LandingHero />
    <LandingProbleme />
    <LandingDemo />
    <LandingInclus />
    <LandingComparatif />
    <LandingTemoignages />
    <LandingPrix />
    <LandingFaq />
    <LandingCtaFinal />
  </div>
</template>