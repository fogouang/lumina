<template>
  <TrackingStudentDetail
    :endpoint="`/v1/activity/ambassador/students/${route.params.id}`"
    back-link="/ambassadeur/etudiants"
  />
</template>

<script setup lang="ts">
import { site } from "~/config/site";

definePageMeta({ layout: "ambassador", middleware: "auth" });

const route = useRoute();

useHead({ title: `Fiche étudiant | ${site.name}` });
</script>