<script setup>
defineProps({ point: Object });
const emit = defineEmits(["close", "action"]);
</script>

<template>
  <div class="sheet-mask" @click="emit('close')"></div>
  <div class="sheet">
    <div class="sheet-handle"></div>
    <div class="head">
      <h3>📍 地图选点</h3>
      <button class="x" @click="emit('close')">✕</button>
    </div>
    <p class="coord">{{ point.lng.toFixed(5) }}, {{ point.lat.toFixed(5) }}</p>
    <div class="actions">
      <button class="btn ghost" @click="emit('action', 'origin')">设为起点</button>
      <button class="btn ghost" @click="emit('action', 'waypoint')">加为途经点</button>
      <button class="btn" @click="emit('action', 'destination')">设为终点</button>
    </div>
  </div>
</template>

<style scoped>
.head { display: flex; justify-content: space-between; align-items: center; }
h3 { font-size: 17px; }
.x { border: none; background: none; color: var(--c-text-3); font-size: 16px; padding: 2px 6px; }
.coord { color: var(--c-text-2); font-size: 13px; margin: 8px 0 2px; font-family: monospace; }
.actions { display: flex; gap: 8px; margin-top: 14px; flex-wrap: wrap; }
.actions .btn { flex: 1; min-width: 90px; }
</style>
