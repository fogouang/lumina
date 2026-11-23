<template>
  <div>
    <div class="mb-6">
      <h1 class="font-heading text-2xl font-extrabold tracking-tight text-ink">
        Suivi des étudiants
      </h1>
      <p class="mt-0.5 text-sm text-muted">
        Qui travaille, qui décroche : relancez ceux qui ont besoin d'un coup de
        pouce.
      </p>
    </div>

    <TrackingStudentsTracking
      endpoint="/v1/activity/students"
      detail-base="/admin/suivi"
      show-referrer
    />
  </div>
</template>

<script setup lang="ts">
import { site } from "~/config/site";

definePageMeta({ layout: "admin", middleware: "admin" });
fetch("/api/v1/activity/students", { credentials: "include" }).then((r) =>
  r.json().then((body) => console.log(r.status, body)),
);

fetch("/api/v1/auth/me", { credentials: "include" }).then((r) =>
  r
    .json()
    .then((body) =>
      console.log("me", body?.data?.role, body?.data?.is_ambassador),
    ),
);
useHead({ title: `Suivi des étudiants | Admin ${site.name}` });
</script>
