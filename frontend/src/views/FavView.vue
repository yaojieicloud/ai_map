<script setup>
import { onMounted, ref } from "vue";
import { api } from "../api/client.js";
import { store } from "../store.js";
import { openAmapNav } from "../utils/nav.js";
import { toast } from "../utils/toast.js";

const tab = ref("fav");
const favs = ref([]);
const routes = ref([]);
const loading = ref(true);

onMounted(load);

async function load() {
  loading.value = true;
  try {
    const [all, rs] = await Promise.all([api.spots(), api.routes()]);
    favs.value = all.filter((s) => s.favorited);
    routes.value = rs;
  } finally {
    loading.value = false;
  }
}

async function unfav(s) {
  await api.setFavorite(s.id, false);
  favs.value = favs.value.filter((x) => x.id !== s.id);
  toast("已取消收藏");
}

function navRoute(r) {
  openAmapNav(r.origin, r.destination, r.waypoints || []);
}

async function delRoute(r) {
  if (!confirm(`删除路线「${r.name}」？`)) return;
  await api.deleteRoute(r.id);
  toast("已删除");
  load();
}
</script>

<template>
  <div class="page">
    <div class="page-head">收藏</div>
    <div class="tabs">
      <button :class="{ on: tab === 'fav' }" @click="tab = 'fav'">去处 ({{ favs.length }})</button>
      <button :class="{ on: tab === 'routes' }" @click="tab = 'routes'">路线 ({{ routes.length }})</button>
    </div>

    <div v-if="loading" class="empty">加载中…</div>

    <template v-if="tab === 'fav'">
      <div v-if="!favs.length && !loading" class="empty">暂无收藏去处，去地图页收藏吧</div>
      <div v-for="s in favs" :key="s.id" class="card item">
        <div class="row">
          <div>
            <b>{{ s.name }}</b>
            <div class="sub"><span class="tag">{{ s.category }}</span> {{ s.province }}</div>
          </div>
          <div class="ops">
            <button class="btn small ghost" @click="openAmapNav(null, s, [])">导航</button>
            <button class="btn small" @click="unfav(s)">取消</button>
          </div>
        </div>
      </div>
    </template>

    <template v-if="tab === 'routes'">
      <div v-if="!routes.length && !loading" class="empty">暂无收藏路线，规划完成后保存吧</div>
      <div v-for="r in routes" :key="r.id" class="card item">
        <div class="row">
          <div>
            <b>{{ r.name }}</b>
            <div class="sub">
              <span class="tag">{{ r.mode }}</span>
              {{ r.wp_count ?? (r.waypoints?.length || 0) }} 个途经点
            </div>
          </div>
          <div class="ops">
            <button class="btn small ghost" @click="navRoute(r)">导航</button>
            <button class="btn small danger" @click="delRoute(r)">删</button>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<style scoped>
.tabs { display: flex; margin: 0 12px; gap: 8px; }
.tabs button {
  flex: 1; padding: 9px 0; border: none; border-radius: 10px;
  background: #eef0f3; color: var(--c-text-2); font-weight: 600;
}
.tabs button.on { background: var(--c-primary); color: #fff; }
.item .row { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.sub { color: var(--c-text-3); font-size: 12px; margin-top: 4px; display: flex; gap: 6px; align-items: center; }
.ops { display: flex; gap: 6px; flex-shrink: 0; }
</style>
