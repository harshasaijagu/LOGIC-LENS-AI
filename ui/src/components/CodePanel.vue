<script setup>
defineProps({
  code: {
    type: String,
    required: true
  },
  loading: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(["update:code", "generate"]);

function onInput(event) {
  emit("update:code", event.target.value);
}
</script>

<template>
  <section class="card">
    <div class="panel-header">
      <h3>Code Input</h3>
      <button class="primary-btn" :disabled="loading" @click="emit('generate')">
        {{ loading ? "Generating..." : "Generate Flow" }}
      </button>
    </div>
    <textarea
      class="code-input"
      :value="code"
      placeholder="Paste Python code here..."
      @input="onInput"
    />
  </section>
</template>
