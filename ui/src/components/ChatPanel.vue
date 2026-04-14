<script setup>
import { ref } from "vue";

const props = defineProps({
  messages: {
    type: Array,
    default: () => []
  },
  loading: {
    type: Boolean,
    default: false
  },
  canSend: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(["send", "blocked-send"]);
const userInput = ref("");

function sendMessage() {
  const value = userInput.value.trim();
  if (!value || props.loading) {
    return;
  }

  if (!props.canSend) {
    emit("blocked-send");
    return;
  }

  emit("send", value);
  userInput.value = "";
}
</script>

<template>
  <section class="card chat-panel">
    <div class="panel-header">
      <h3>Ask LogicLens</h3>
      <span class="muted" v-if="!canSend">Generate flow to enable sending</span>
    </div>
    <div class="chat-messages">
      <div v-if="messages.length === 0" class="muted">Your conversation appears here.</div>
      <div
        v-for="(message, index) in messages"
        :key="index"
        :class="['chat-message', message.role]"
      >
        {{ message.content }}
      </div>
    </div>
    <div class="chat-input-row">
      <input
        v-model="userInput"
        class="chat-input"
        :disabled="loading"
        placeholder="Ask a question about your code..."
        @keyup.enter="sendMessage"
      />
      <button class="primary-btn" :disabled="loading" @click="sendMessage">
        {{ loading ? "Sending..." : "Send" }}
      </button>
    </div>
  </section>
</template>
