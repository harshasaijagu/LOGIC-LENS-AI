<script setup>
import { computed, onBeforeUnmount, ref, watch } from "vue";
import AboutSection from "./components/AboutSection.vue";
import CodePanel from "./components/CodePanel.vue";
import FlowPanel from "./components/FlowPanel.vue";
import ChatPanel from "./components/ChatPanel.vue";
import { askChat, generateFlow } from "./services/api";

const code = ref("def add(a, b):\n    return a + b");
const summary = ref("");
const mermaidChart = ref("");
const messages = ref([]);
const flowLoading = ref(false);
const chatLoading = ref(false);
const errorMessage = ref("");
const theme = ref(localStorage.getItem("logiclens-theme") || "light");
const activeView = ref("visualizer");
const hasGeneratedFlow = ref(false);
const isChatOpen = ref(false);
const workspaceRef = ref(null);

const paneSizes = ref({
  code: 40,
  flow: 40,
  chat: 20,
  codeFlowOnly: 50,
  flowOnly: 50,
  codeNoFlow: 75,
  chatNoFlow: 25
});

const canChat = computed(() => summary.value.length > 0 && mermaidChart.value.length > 0);
const isDarkMode = computed(() => theme.value === "dark");
const showFlowPane = computed(() => hasGeneratedFlow.value);
const showChatPane = computed(() => isChatOpen.value);

const codePaneWidth = computed(() => {
  if (!showFlowPane.value && showChatPane.value) {
    return `${paneSizes.value.codeNoFlow}%`;
  }
  if (showFlowPane.value && !showChatPane.value) {
    return `${paneSizes.value.codeFlowOnly}%`;
  }
  if (showFlowPane.value && showChatPane.value) {
    return `${paneSizes.value.code}%`;
  }
  return "100%";
});

const flowPaneWidth = computed(() => {
  if (!showFlowPane.value) {
    return "0%";
  }
  if (showChatPane.value) {
    return `${paneSizes.value.flow}%`;
  }
  return `${paneSizes.value.flowOnly}%`;
});

const chatPaneWidth = computed(() => {
  if (!showChatPane.value) {
    return "0%";
  }
  if (showFlowPane.value) {
    return `${paneSizes.value.chat}%`;
  }
  return `${paneSizes.value.chatNoFlow}%`;
});

const dragState = {
  mode: null,
  startX: 0,
  containerWidth: 1
};

watch(
  theme,
  (nextTheme) => {
    document.documentElement.setAttribute("data-theme", nextTheme);
    localStorage.setItem("logiclens-theme", nextTheme);
  },
  { immediate: true }
);

function toggleTheme() {
  theme.value = isDarkMode.value ? "light" : "dark";
}

function toggleChatPanel() {
  errorMessage.value = "";
  isChatOpen.value = !isChatOpen.value;
}

function clampPercent(value) {
  return Math.max(15, Math.min(85, value));
}

function startResize(mode, event) {
  if (!workspaceRef.value) {
    return;
  }
  dragState.mode = mode;
  dragState.startX = event.clientX;
  dragState.containerWidth = workspaceRef.value.getBoundingClientRect().width || 1;

  window.addEventListener("mousemove", onResizeMove);
  window.addEventListener("mouseup", stopResize);
}

function onResizeMove(event) {
  if (!dragState.mode) {
    return;
  }

  const deltaPercent = ((event.clientX - dragState.startX) / dragState.containerWidth) * 100;

  if (dragState.mode === "code-flow") {
    const nextCode = clampPercent(paneSizes.value.codeFlowOnly + deltaPercent);
    paneSizes.value.codeFlowOnly = nextCode;
    paneSizes.value.flowOnly = 100 - nextCode;
  }

  if (dragState.mode === "code-chat") {
    const nextCode = clampPercent(paneSizes.value.codeNoFlow + deltaPercent);
    paneSizes.value.codeNoFlow = nextCode;
    paneSizes.value.chatNoFlow = 100 - nextCode;
  }

  if (dragState.mode === "code-flow-chat-left") {
    const maxCode = 100 - paneSizes.value.chat - 15;
    const nextCode = Math.max(15, Math.min(maxCode, paneSizes.value.code + deltaPercent));
    paneSizes.value.code = nextCode;
    paneSizes.value.flow = 100 - paneSizes.value.chat - nextCode;
  }

  if (dragState.mode === "code-flow-chat-right") {
    const minFlow = 15;
    const maxFlow = 100 - paneSizes.value.code - 15;
    const nextFlow = Math.max(minFlow, Math.min(maxFlow, paneSizes.value.flow + deltaPercent));
    paneSizes.value.flow = nextFlow;
    paneSizes.value.chat = 100 - paneSizes.value.code - nextFlow;
  }

  dragState.startX = event.clientX;
}

function stopResize() {
  dragState.mode = null;
  window.removeEventListener("mousemove", onResizeMove);
  window.removeEventListener("mouseup", stopResize);
}

onBeforeUnmount(() => {
  stopResize();
});

function onBlockedChatSend() {
  errorMessage.value = "Generate flow first. You can type now, but sending is enabled after flow is generated.";
}

async function onGenerateFlow() {
  if (!code.value.trim()) {
    errorMessage.value = "Please enter Python code before generating the flow.";
    return;
  }

  errorMessage.value = "";
  flowLoading.value = true;

  try {
    const result = await generateFlow(code.value);
    summary.value = result.summary || "";
    mermaidChart.value = result.mermaid || "";
    hasGeneratedFlow.value = true;
    messages.value = [
      {
        role: "assistant",
        content: `Here is your explanation:\n\n${summary.value || "No summary returned."}`
      }
    ];
  } catch (error) {
    errorMessage.value = `Unable to generate flow: ${error.message}`;
  } finally {
    flowLoading.value = false;
  }
}

async function onSendMessage(userText) {
  if (!canChat.value) {
    return;
  }

  errorMessage.value = "";
  const nextMessages = [...messages.value, { role: "user", content: userText }];
  messages.value = nextMessages;
  chatLoading.value = true;

  try {
    const result = await askChat({
      code: code.value,
      summary: summary.value,
      mermaid: mermaidChart.value,
      messages: nextMessages
    });
    messages.value = [...nextMessages, { role: "assistant", content: result.content || "" }];
  } catch (error) {
    errorMessage.value = `Unable to send chat message: ${error.message}`;
  } finally {
    chatLoading.value = false;
  }
}
</script>

<template>
  <div class="app-shell">
    <header class="topbar">
      <div class="brand-block">
        <h1>LogicLens AI</h1>
        <p>See the logic behind the code.</p>
      </div>

      <nav class="view-nav" aria-label="Primary view navigation">
        <button
          class="view-nav-btn"
          :class="{ active: activeView === 'visualizer' }"
          @click="activeView = 'visualizer'"
        >
          Visualizer
        </button>
        <button
          class="view-nav-btn"
          :class="{ active: activeView === 'about' }"
          @click="activeView = 'about'"
        >
          About
        </button>
      </nav>

      <button class="theme-switch" @click="toggleTheme" :aria-pressed="isDarkMode">
        <span class="theme-switch-label">{{ isDarkMode ? "Dark" : "Light" }}</span>
        <span class="theme-switch-track">
          <span class="theme-switch-thumb" :class="{ on: isDarkMode }" />
        </span>
      </button>
    </header>

    <p v-if="errorMessage" class="error-banner">{{ errorMessage }}</p>

    <main v-if="activeView === 'visualizer'" class="visualizer-stage">
      <div class="workspace-actions">
        <button class="chat-fab" @click="toggleChatPanel">
          {{ isChatOpen ? "Hide LogicLens Chat" : "LogicLens Chat" }}
        </button>
      </div>

      <section ref="workspaceRef" class="workspace-flex">
        <div class="workspace-pane code-pane" :style="{ width: codePaneWidth }">
          <CodePanel v-model:code="code" :loading="flowLoading" @generate="onGenerateFlow" />
        </div>

        <div
          v-if="showFlowPane && !showChatPane"
          class="pane-splitter"
          title="Drag to resize panels"
          @mousedown="startResize('code-flow', $event)"
        />

        <div
          v-if="!showFlowPane && showChatPane"
          class="pane-splitter"
          title="Drag to resize panels"
          @mousedown="startResize('code-chat', $event)"
        />

        <div
          v-if="showFlowPane && showChatPane"
          class="pane-splitter"
          title="Drag to resize panels"
          @mousedown="startResize('code-flow-chat-left', $event)"
        />

        <FlowPanel
          v-if="showFlowPane"
          class="workspace-pane flow-pane"
          :style="{ width: flowPaneWidth }"
          :summary="summary"
          :mermaid-chart="mermaidChart"
          :theme="theme"
        />

        <div
          v-if="showFlowPane && showChatPane"
          class="pane-splitter"
          title="Drag to resize panels"
          @mousedown="startResize('code-flow-chat-right', $event)"
        />

        <ChatPanel
          v-if="showChatPane"
          class="workspace-pane chat-pane"
          :style="{ width: chatPaneWidth }"
          :messages="messages"
          :loading="chatLoading"
          :can-send="canChat"
          @send="onSendMessage"
          @blocked-send="onBlockedChatSend"
        />
      </section>

      <p v-if="!hasGeneratedFlow" class="workspace-hint">
        Start by adding your Python code and click <strong>Generate Flow</strong>. Once the
        diagram is ready, chat sending will activate automatically.
      </p>
    </main>

    <main v-else class="about-layout">
      <AboutSection />
    </main>
  </div>
</template>
