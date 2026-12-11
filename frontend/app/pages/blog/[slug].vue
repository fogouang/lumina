<template>
  <div>
    <BlogReadingProgress />
    <BlogArticleHeader :article="article" :url="url" />

    <div class="mx-auto w-full max-w-6xl px-4 py-10 sm:px-6 lg:py-12">
      <img
        v-if="article.cover_image_url"
        :src="article.cover_image_url"
        :alt="article.cover_alt ?? article.title"
        class="mb-10 aspect-[16/9] w-full max-w-3xl rounded-card object-cover shadow-soft"
      />

      <div class="grid grid-cols-1 gap-12 lg:grid-cols-[minmax(0,1fr)_17rem]">
        <article class="min-w-0 max-w-3xl">
          <BlogTocMobile :items="rendered.toc" />
          <BlogArticleContent :parts="rendered.parts" />
          <BlogCta variant="final" />

          <div class="mt-8 flex flex-wrap items-center justify-between gap-4 border-t border-line pt-6">
            <p class="text-sm text-muted">Cet article vous a aidé ? Partagez-le à un candidat qui prépare le TCF.</p>
            <BlogShare :url="url" :title="article.title" />
          </div>
        </article>

        <aside class="hidden lg:block">
          <div class="sticky top-24 flex flex-col gap-4">
            <BlogToc :items="rendered.toc" />
            <BlogSidebarCta />
          </div>
        </aside>
      </div>

      <BlogRelated :articles="article.related ?? []" :pillar="article.pillar" />
    </div>
  </div>
</template>

<script setup lang="ts">
import BlogArticleContent from "~/components/blog/BlogArticleContent.vue";
import BlogArticleHeader from "~/components/blog/BlogArticleHeader.vue";
import BlogCta from "~/components/blog/BlogCta.vue";
import BlogReadingProgress from "~/components/blog/BlogReadingProgress.vue";
import BlogRelated from "~/components/blog/BlogRelated.vue";
import BlogShare from "~/components/blog/BlogShare.vue";
import BlogSidebarCta from "~/components/blog/BlogSidebarCta.vue";
import BlogToc from "~/components/blog/BlogToc.vue";
import BlogTocMobile from "~/components/blog/BlogTocMobile.vue";

const route = useRoute();
const config = useRuntimeConfig();
const { getArticle } = useBlogApi();
const { render } = useArticleMarkdown();

const slug = String(route.params.slug);
const { data, error } = await useAsyncData(`blog-${slug}`, () => getArticle(slug));

if (error.value || !data.value?.data) {
  throw createError({ statusCode: 404, statusMessage: "Article introuvable", fatal: true });
}

const article = computed(() => data.value!.data!);
const rendered = computed(() => render(article.value.content_md));
const url = `${config.public.siteUrl}/blog/${slug}`;

// Les réseaux sociaux et Google veulent une adresse d'image complète
const coverAbsolute = computed(() => {
  const cover = article.value.cover_image_url;
  if (!cover) return undefined;
  return cover.startsWith("/") ? `${config.public.siteUrl}${cover}` : cover;
});

useSeoMeta({
  title: () => article.value.seo_title,
  description: () => article.value.meta_description,
  ogTitle: () => article.value.seo_title,
  ogDescription: () => article.value.meta_description,
  ogType: "article",
  ogUrl: url,
  ogImage: () => coverAbsolute.value,
  articlePublishedTime: () => article.value.published_at ?? undefined,
  articleModifiedTime: () => article.value.updated_at,
});

useHead({
  link: [{ rel: "canonical", href: url }],
  script: [
    {
      type: "application/ld+json",
      innerHTML: () =>
        JSON.stringify([
          {
            "@context": "https://schema.org",
            "@type": "Article",
            headline: article.value.title,
            description: article.value.meta_description,
            image: coverAbsolute.value,
            datePublished: article.value.published_at,
            dateModified: article.value.updated_at,
            author: { "@type": "Organization", name: article.value.author_name },
            publisher: { "@type": "Organization", name: "OCanada", url: config.public.siteUrl },
            mainEntityOfPage: url,
          },
          {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            itemListElement: [
              { "@type": "ListItem", position: 1, name: "Accueil", item: `${config.public.siteUrl}/` },
              { "@type": "ListItem", position: 2, name: "Blog", item: `${config.public.siteUrl}/blog` },
              { "@type": "ListItem", position: 3, name: article.value.title, item: url },
            ],
          },
        ]),
    },
  ],
});
</script>