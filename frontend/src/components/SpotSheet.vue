<script setup>
defineProps({ spot: Object });
const emit = defineEmits(["close", "nav", "plan"]);
</script>

<template>
  <div class="sheet-mask" @click="emit('close')"></div>
  <div class="sheet">
    <div class="sheet-handle"></div>
    <div class="head">
      <div>
        <h3>{{ spot.name }}</h3>
        <div class="meta">
          <span class="tag">{{ spot.category }}</span>
          <span class="tag">{{ spot.province }}</span>
          <span v-if="spot.verified" class="tag ok">已核验</span>
          <span v-if="spot.favorited" class="tag warn">已收藏</span>
        </div>
      </div>
      <button class="x" @click="emit('close')">✕</button>
    </div>
    <p v-if="spot.description" class="desc">{{ spot.description }}</p>
    <p v-if="spot.addr" class="addr">📍 {{ spot.addr }}</p>
    <div class="actions">
      <button class="btn ghost" @click="emit('nav')">🧭 高德导航</button>
      <button class="btn" @click="emit('plan')">📋 设为终点规划</button>
    </div>
  </div>
</template>

<style scoped>
.head { display: flex; justify-content: space-between; align-items: flex-start; }
h3 { font-size: 18px; font-weight: 700; margin-bottom: 8px; }
.meta { display: flex; gap: 6px; flex-wrap: wrap; }
.x { border: none; background: none; color: var(--c-text-3); font-size: 16px; padding: 2px 6px; }
.desc { color: var(--c-text-2); font-size: 14px; margin: 12px 0 4px; line-height: 1.7; }
.addr { color: var(--c-text-3); font-size: 13px; margin: 8px 0; }
.actions { display: flex; gap: 10px; margin-top: 16px; }
.actions .btn { flex: 1; }
</style>
