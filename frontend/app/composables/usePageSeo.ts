// app/composables/usePageSeo.ts
// Balises SEO communes à toutes les pages publiques : title, description,
// Open Graph, Twitter et canonical, construits à partir du domaine configuré
// (NUXT_PUBLIC_SITE_URL).

import { site } from "~/config/site";

const DEFAULT_OG_IMAGE = "/images/og-ocanada.jpg";

export function usePageSeo(options: {
  title: string;
  description: string;
  image?: string;
  noindex?: boolean;
}) {
  const siteConfig = useSiteConfig();
  const route = useRoute();

  const baseUrl = siteConfig.url.replace(/\/$/, "");
  const path = route.path === "/" ? "/" : route.path.replace(/\/$/, "");
  const canonical = `${baseUrl}${path}`;
  const image = `${baseUrl}${options.image ?? DEFAULT_OG_IMAGE}`;

  useSeoMeta({
    title: options.title,
    description: options.description,
    ogTitle: options.title,
    ogDescription: options.description,
    ogImage: image,
    ogImageWidth: 1200,
    ogImageHeight: 630,
    ogUrl: canonical,
    ogType: "website",
    ogSiteName: site.name,
    ogLocale: "fr_FR",
    twitterCard: "summary_large_image",
    twitterTitle: options.title,
    twitterDescription: options.description,
    twitterImage: image,
    robots: options.noindex ? "noindex, nofollow" : "index, follow",
  });

  useHead({
    link: [{ rel: "canonical", href: canonical }],
  });
}