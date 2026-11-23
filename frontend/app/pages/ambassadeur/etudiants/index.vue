<template>
  <div>
    <h1 class="account-page-title">Mes étudiants</h1>
    <p class="-mt-2 mb-6 text-sm text-muted">
      Suivez le travail des étudiants que vous avez inscrits et relancez ceux
      qui décrochent.
    </p>

    <TrackingStudentsTracking
      endpoint="/v1/activity/ambassador/students"
      detail-base="/ambassadeur/etudiants"
    />
  </div>
</template>

<script setup lang="ts">
import { site } from "~/config/site";

definePageMeta({ layout: "ambassador", middleware: "auth" });

useHead({ title: `Mes étudiants | ${site.name}` });
</script>
