<template>
  <div class="mx-auto w-full max-w-6xl px-4 py-14 sm:px-6 lg:py-24">
    <header class="mb-8 max-w-3xl">
      <p class="mb-2 text-xs font-bold uppercase tracking-widest text-primary">
        Blog OCanada
      </p>
      <h1
        class="font-heading text-[1.6rem] font-extrabold leading-tight tracking-tight text-ink sm:text-4xl"
      >
        Réussir le TCF Canada : méthodes, exemples corrigés et conseils
      </h1>
      <p class="mt-3 text-[1.0625rem] leading-relaxed text-muted">
        Des articles concrets pour comprendre ce que les correcteurs attendent,
        éviter les fautes qui coûtent des points et viser le NCLC dont vous avez
        besoin.
      </p>
    </header>

    <BlogThemeFilter :active="theme" class="mb-8" />

    <template v-if="articles.length">
      <section v-if="pillars.length" class="mb-10">
        <h2
          class="mb-4 font-heading text-lg font-extrabold text-ink sm:text-xl"
        >
          Les guides essentiels
        </h2>
        <div class="grid grid-cols-1 gap-5 md:grid-cols-2">
          <BlogArticleCard v-for="a in pillars" :key="a.slug" :article="a" />
        </div>
      </section>

      <section v-if="others.length">
        <h2
          v-if="pillars.length"
          class="mb-4 font-heading text-lg font-extrabold text-ink sm:text-xl"
        >
          Tous les articles
        </h2>
        <div class="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-3">
          <BlogArticleCard v-for="a in others" :key="a.slug" :article="a" />
        </div>
      </section>
    </template>

    <div
      v-else
      class="flex flex-col items-center rounded-card border border-dashed border-line bg-card px-6 py-14 text-center"
    >
      <span
        class="mb-3 grid size-14 place-items-center rounded-leaf bg-card-2 text-faint"
      >
        <i class="pi pi-book text-2xl" />
      </span>
      <p class="text-sm font-medium text-muted">
        Les premiers articles arrivent bientôt.
      </p>
    </div>

    <BlogCta variant="final" />
  </div>
</template>

<script setup lang="ts">
import BlogArticleCard from "~/components/blog/BlogArticleCard.vue";
import BlogCta from "~/components/blog/BlogCta.vue";
import BlogThemeFilter from "~/components/blog/BlogThemeFilter.vue";

const route = useRoute();
const config = useRuntimeConfig();
const { listArticles } = useBlogApi();

const theme = computed(() =>
  typeof route.query.theme === "string" ? route.query.theme : null,
);

const { data } = await useAsyncData(
  () => `blog-list-${theme.value ?? "all"}`,
  () => listArticles(theme.value),
  { watch: [theme] },
);

const articles = computed(() => data.value?.data?.items ?? []);
const pillars = computed(() => articles.value.filter((a) => a.is_pillar));
const others = computed(() => articles.value.filter((a) => !a.is_pillar));

const pageTitle = computed(() =>
  theme.value
    ? `${blogThemeLabel(theme.value)} au TCF Canada : articles et méthodes | OCanada`
    : "Blog TCF Canada : méthodes et exemples corrigés | OCanada",
);
const description =
  "Méthodes, exemples corrigés et conseils pour réussir le TCF Canada : expression écrite, expression orale, compréhension et NCLC.";

useSeoMeta({
  title: pageTitle,
  description,
  ogTitle: pageTitle,
  ogDescription: description,
  ogType: "website",
});

useHead({
  link: [
    {
      rel: "canonical",
      href: `${config.public.siteUrl}/blog${theme.value ? `?theme=${theme.value}` : ""}`,
    },
  ],
});
</script>
