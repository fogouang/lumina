// https://nuxt.com/docs/api/configuration/nuxt-config
import tailwindcss from "@tailwindcss/vite";

// Zones privées : jamais indexées, jamais dans le sitemap
const PRIVATE_PATHS = [
  "/admin",
  "/mon-compte",
  "/ambassadeur",
  "/simulateur",
  "/simulateur-oral",
  "/epreuve/*/series",
  "/epreuve/*/resultats",
  "/epreuve/*/sujets-actualites",
];

const AI_BOTS = [
  "GPTBot",
  "OAI-SearchBot",
  "ClaudeBot",
  "PerplexityBot",
  "Google-Extended",
];

export default defineNuxtConfig({
  compatibilityDate: "2025-07-15",

  modules: [
    "@primevue/nuxt-module",
    "@pinia/nuxt",
    "@nuxtjs/robots",
    "@nuxtjs/sitemap",
    "@vite-pwa/nuxt",
  ],
  css: ["~/assets/css/main.css", "primeicons/primeicons.css"],
  primevue: {
    importTheme: { from: "@/theme/app-theme.ts" },
    autoImport: true,
  },
  components: [{ path: "~/components/ui", pathPrefix: false }, "~/components"],

  app: {
    head: {
      script: [
        {
          src: "https://stats.ocanadatcf.online/insights.js",
          defer: true,
          "data-website-id": "dacef692-4004-4078-8ac9-b980ee6d8383",
          // Ne compte que les vrais domaines (pas localhost), ancien domaine compris pendant la transition
          "data-domains":
            "ocanadatcf.online,www.ocanadatcf.online,lumina-tcf.online",
        },
      ],
      htmlAttrs: { lang: "fr" },
      meta: [{ name: "theme-color", content: "#08214e" }],
      link: [
        { rel: "apple-touch-icon", href: "/apple-touch-icon-180x180.png" },
      ],
    },
  },

  // Domaine du site : une seule variable, NUXT_PUBLIC_SITE_URL (lue aussi au runtime).
  // La valeur ci-dessous ne sert que si la variable est absente.
  site: {
    url: process.env.NUXT_PUBLIC_SITE_URL ?? "https://ocanadatcf.online",
    name: "OCanada",
    defaultLocale: "fr",
  },

  robots: {
    groups: [
      { userAgent: ["*"], allow: ["/"], disallow: PRIVATE_PATHS },
      { userAgent: AI_BOTS, allow: ["/"], disallow: PRIVATE_PATHS },
    ],
  },

  sitemap: {
    exclude: [
      ...PRIVATE_PATHS.map((p) => `${p}/**`),
      ...PRIVATE_PATHS,
      "/register",
    ],
    urls: [
      "/blog",
      "/epreuve/expression-ecrite",
      "/epreuve/expression-orale",
      "/epreuve/comprehension-ecrite",
      "/epreuve/comprehension-orale",
    ],
    // Articles publiés, lus dans le backend à chaque génération du sitemap
    sources: ["/__sitemap__/blog"],
  },

  // Application installable (PWA). Le service worker ne met en cache que les fichiers
  // statiques du build : les pages (SSR) et l'API passent toujours par le réseau.
  pwa: {
    registerType: "autoUpdate",
    manifest: {
      name: "OCanada : préparation TCF Canada",
      short_name: "OCanada",
      description:
        "Préparez les 4 épreuves du TCF Canada : séries en conditions réelles, examinateur oral en direct et correction IA qui explique chaque faute.",
      lang: "fr",
      start_url: "/mon-compte",
      scope: "/",
      display: "standalone",
      orientation: "portrait",
      background_color: "#ffffff",
      theme_color: "#08214e",
      icons: [
        { src: "/pwa-192x192.png", sizes: "192x192", type: "image/png" },
        { src: "/pwa-512x512.png", sizes: "512x512", type: "image/png" },
        {
          src: "/maskable-icon-512x512.png",
          sizes: "512x512",
          type: "image/png",
          purpose: "maskable",
        },
      ],
    },
    generateSW: {
      navigateFallback: null,
      // Pas de pré-téléchargement des 4 Mo de JS : on ne garde que les icônes,
      // le reste est mis en cache au fil de la navigation (économise la data mobile)
      globPatterns: ["*.png", "favicon.ico"],
      cleanupOutdatedCaches: true,
      runtimeCaching: [
        {
          // API, uploads et audios : jamais servis depuis le cache
          urlPattern: ({ url }) =>
            url.pathname.startsWith("/api") ||
            url.pathname.startsWith("/uploads"),
          handler: "NetworkOnly",
        },
        {
          // Fichiers du build (noms versionnés) : servis depuis le cache après la 1re visite
          urlPattern: ({ url }) => url.pathname.startsWith("/_nuxt/"),
          handler: "CacheFirst",
          options: {
            cacheName: "ocanada-build",
            expiration: { maxEntries: 200, maxAgeSeconds: 60 * 60 * 24 * 30 },
          },
        },
        {
          urlPattern: ({ url }) => url.pathname.startsWith("/images/"),
          handler: "CacheFirst",
          options: {
            cacheName: "ocanada-images",
            expiration: { maxEntries: 60, maxAgeSeconds: 60 * 60 * 24 * 30 },
          },
        },
      ],
    },
    client: {
      installPrompt: true,
      periodicSyncForUpdates: 3600,
    },
    devOptions: { enabled: false },
  },

  routeRules: {
    "/**": {
      headers: {
        "Cross-Origin-Resource-Policy": "cross-origin",
        "Cross-Origin-Embedder-Policy": "unsafe-none",
      },
    },
    "/mon-compte/**": { ssr: false },
    "/admin/**": { ssr: false },
    // Les pages de présentation /epreuve/<slug> sont rendues côté serveur (SEO),
    // seules les parties réservées aux élèves restent côté client.
    "/epreuve/*/series": { ssr: false },
    "/epreuve/*/series/**": { ssr: false },
    "/epreuve/*/resultats/**": { ssr: false },
    "/epreuve/*/sujets-actualites": { ssr: false },
    "/epreuve/*/sujets-actualites/**": { ssr: false },
    "/blog": { swr: 300 },
    "/blog/**": { swr: 300 },
    // Anciennes adresses des pages légales (contenus et URL étaient inversés)
    "/condition-remboursement": {
      redirect: { to: "/conditions-generales", statusCode: 301 },
    },
  },

  nitro: {
    devProxy: {
      "/api": {
        target: "http://localhost:8002/api",
        changeOrigin: true,
      },
      "/uploads": {
        target: "http://localhost:8002/uploads",
        changeOrigin: true,
      },
    },
  },

  runtimeConfig: {
    // Côté serveur uniquement : adresse directe du backend (réseau Docker en production)
    apiInternalUrl: process.env.NUXT_API_INTERNAL_URL ?? "",
    public: {
      apiBaseUrl: process.env.NUXT_PUBLIC_API_BASE_URL ?? "",
      siteUrl: process.env.NUXT_PUBLIC_SITE_URL ?? "https://ocanadatcf.online",
      expressionOraleWsBaseUrl:
        process.env.NUXT_PUBLIC_EXPRESSION_ORALE_WS_BASE_URL ??
        "ws://localhost:8002",
    },
  },

  devtools: { enabled: true },
  vite: {
    optimizeDeps: {
      include: [
        "@primevue/forms/form",
        "zod",
        "@primevue/forms/resolvers/zod",
        "chart.js",
      ],
    },
    plugins: [tailwindcss() as any],
  },
});
