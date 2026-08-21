<script setup>
import { ref, watch } from "vue";
import { api } from "../api/client.js";

/**
 * 地点输入框（高德式联想）：
 *  - 输入关键字 → 防抖调 /api/places/suggest 联想出准确地点（名称+地址+经纬度）
 *  - 点选联想项才算选中（拿到精确坐标用于规划）；只打字不选视为未选
 *  - 右侧 📍 图标：跳地图长按选点
 */
const props = defineProps({
  model: { type: Object, default: null }, // {name, lng, lat}
  placeholder: { type: String, default: "输入地点" },
});
const emit = defineEmits(["update:model", "pick"]);

const text = ref(props.model?.name || "");
const tips = ref([]);
const open = ref(false);
const loading = ref(false);
let timer = null;
let seq = 0;
let internalClear = false; // 本组件主动发 null（正在打字/点✕）时，不让 watch 清空输入框

watch(
  () => props.model,
  (m) => {
    if (internalClear) {
      internalClear = false;
      if (m) {
        text.value = m.name || "";
        tips.value = [];
        open.value = false;
      }
      return;
    }
    text.value = m?.name || "";
    if (m) {
      tips.value = [];
      open.value = false;
    }
  }
);

function onInput() {
  internalClear = true;
  emit("update:model", null); // 重新输入即视为未选中
  clearTimeout(timer);
  const kw = text.value.trim();
  if (!kw) {
    tips.value = [];
    open.value = false;
    return;
  }
  timer = setTimeout(async () => {
    const my = ++seq;
    loading.value = true;
    try {
      const list = await api.suggest(kw);
      if (my !== seq) return; // 已有更新的请求，丢弃过期结果
      tips.value = list || [];
      open.value = tips.value.length > 0;
    } catch {
      if (my === seq) tips.value = [];
    } finally {
      if (my === seq) loading.value = false;
    }
  }, 300);
}

function choose(t) {
  emit("update:model", { name: t.name, lng: t.lng, lat: t.lat, address: t.address });
  text.value = t.name;
  tips.value = [];
  open.value = false;
}

function clearAll() {
  internalClear = true;
  text.value = "";
  tips.value = [];
  open.value = false;
  emit("update:model", null);
}

function onBlur() {
  // 延迟关闭，保证点选事件先于失焦触发
  setTimeout(() => {
    open.value = false;
  }, 200);
}
</script>

<template>
  <div class="poi-input">
    <div class="row">
      <input
        v-model="text"
        class="txt"
        :placeholder="placeholder"
        @input="onInput"
        @focus="open = tips.length > 0"
        @blur="onBlur"
      />
      <button v-if="text" class="clear" type="button" @click="clearAll">✕</button>
      <button class="pick" type="button" title="地图选点" @click="emit('pick')">📍</button>
    </div>
    <div v-if="loading" class="tips-loading">联想中…</div>
    <div v-if="open" class="tips">
      <div
        v-for="(t, i) in tips"
        :key="i"
        class="tip"
        @mousedown.prevent="choose(t)"
      >
        <b>{{ t.name }}</b>
        <span class="addr">{{ [t.district, t.address].filter(Boolean).join(" · ") }}</span>
      </div>
    </div>
    <p v-if="text && !model" class="hint">从联想列表中选一个准确地点，或点 📍 去地图选点</p>
  </div>
</template>

<style scoped>
.poi-input { position: relative; }
.row { display: flex; align-items: center; gap: 8px; }
.txt {
  flex: 1; padding: 12px 14px; border: 1px solid var(--c-border);
  border-radius: var(--radius-sm); font-size: 14px; outline: none;
  background: var(--c-bg); transition: all .15s ease;
}
.txt:focus { border-color: var(--c-primary); background: #fff; }
.clear { border: none; background: none; color: var(--c-text-3); font-size: 14px; padding: 4px; }
.pick {
  border: none; background: var(--c-primary-soft); border-radius: var(--radius-sm);
  width: 44px; height: 44px; font-size: 18px; flex-shrink: 0;
  transition: background .15s ease;
}
.pick:active { background: #dce9fc; }
.tips {
  position: absolute; left: 0; right: 0; top: calc(100% + 6px); z-index: 1200;
  background: #fff; border-radius: var(--radius-sm); box-shadow: 0 8px 32px rgba(23,24,28,.14);
  max-height: 280px; overflow-y: auto;
}
.tip { padding: 11px 14px; border-bottom: 1px solid var(--c-border); cursor: pointer; }
.tip:last-child { border-bottom: none; }
.tip:active { background: var(--c-primary-soft); }
.tip b { font-size: 14px; display: block; }
.tip .addr { font-size: 12px; color: var(--c-text-3); display: block; margin-top: 2px; }
.tips-loading { font-size: 12px; color: var(--c-text-3); margin-top: 6px; }
.hint { font-size: 12px; color: var(--c-warn); margin-top: 6px; }
</style>
