<script setup>
import { computed, onMounted, watch } from "vue";
import mermaid from "mermaid";

const props = defineProps({
  summary: {
    type: String,
    default: ""
  },
  mermaidChart: {
    type: String,
    default: ""
  },
  theme: {
    type: String,
    default: "light"
  }
});

function initializeMermaidTheme(theme) {
  mermaid.initialize({
    startOnLoad: true,
    securityLevel: "loose",
    theme: theme === "dark" ? "dark" : "default"
  });
}

onMounted(() => {
  initializeMermaidTheme(props.theme);
});

watch(
  [() => props.mermaidChart, () => props.theme],
  () => {
    initializeMermaidTheme(props.theme);
    mermaid.contentLoaded();
  }
);

const hasFlow = computed(() => props.mermaidChart.trim().length > 0);
</script>

<template>
  <section class="card flow-panel">
    <h3>Flow Visualizer</h3>
    <div v-if="hasFlow" class="mermaid-wrap">
      <div class="mermaid">{{ mermaidChart }}</div>
    </div>
    <p v-else class="muted">Generate a flowchart to visualize your code logic.</p>

    <h3>Summary</h3>
    <pre class="summary-box">{{ summary || "No summary generated yet." }}</pre>
  </section>
</template>
