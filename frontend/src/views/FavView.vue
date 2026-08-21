<script setup>
import { onMounted, ref } from "vue";
import { api } from "../api/client.js";
import { openAmapNav, splitNav } from "../utils/nav.js";
import { toast } from "../utils/toast.js";

const tab = ref("fav");
const favs = ref([]);
const routes = ref([]);
const loading = ref(true);
const expanded = ref(null); // 展开查看路线详情的路线 id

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

/* ---------- 路线详情与分段导航 ----------
 * 交互：点路线卡片 → 展开详情（起点→终点 + 分段导航列表）→ 点「第 N 段」跳高德。
 * 钉点优先用服务端沿真实路线加密的 navWaypoints，无则回退 LLM 途经点。
 * 分段规则：途经点 ≤16 单段；>16 按 16 个一段切分，段间首尾衔接。 */
function navWpsOf(r) {
  return r.navWaypoints && r.navWaypoints.length ? r.navWaypoints : (r.waypoints || []);
}

function toggle(r) {
  expanded.value = expanded.value === r.id ? null : r.id;
}

function segList(r) {
  if (!r.origin || !r.destination) return [];
  return splitNav(r.origin, r.destination, navWpsOf(r), 16);
}

function navSeg(seg) {
  // splitNav 已为无名的加密钉点补「途经点N」，这里直接传
  openAmapNav(seg.origin, seg.destination, seg.waypoints);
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
      <div v-for="r in routes" :key="r.id" class="card item route" @click="toggle(r)">
        <div class="row">
          <div class="grow">
            <b>{{ r.name }}</b>
            <div class="sub">
              <span class="tag">{{ r.mode }}</span>
              {{ r.origin?.name || "?" }} → {{ r.destination?.name || "?" }}
              · {{ navWpsOf(r).length }} 个钉点
            </div>
          </div>
          <div class="ops" @click.stop>
            <button class="btn small danger" @click="delRoute(r)">删</button>
          </div>
        </div>

        <!-- 路线详情：起终点 + 分段导航 -->
        <div v-if="expanded === r.id" class="detail" @click.stop>
          <div class="od">
            <div class="od-line"><i class="dot o"></i>{{ r.origin?.name || "起点" }}</div>
            <div v-for="(w, i) in (r.waypoints || [])" :key="i" class="od-line wp-line">
              <i class="dot w"></i>{{ w.name }}
            </div>
            <div class="od-line"><i class="dot d"></i>{{ r.destination?.name || "终点" }}</div>
          </div>
          <div class="segs-head">分段导航（途经点 ≤16 为一段，点段跳转高德）</div>
          <div class="segs">
            <button
              v-for="(seg, i) in segList(r)"
              :key="i"
              class="seg"
              @click="navSeg(seg)"
            >
              <span class="seg-no">{{ i + 1 }}</span>
              <span class="seg-od">
                {{ seg.origin?.name }} → {{ seg.destination?.name }}
                <em>途经 {{ seg.waypoints.length }} 点</em>
              </span>
              <span class="seg-go">🧭</span>
            </button>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<style scoped>
.tabs { display: flex; margin: 4px 12px 0; gap: 10px; }
.tabs button {
  flex: 1; padding: 11px 0; border: none; border-radius: var(--radius-sm);
  background: #eceef1; color: var(--c-text-2); font-weight: 600; font-size: 14px;
  transition: all .15s ease;
}
.tabs button.on { background: var(--c-primary); color: #fff; }
.item { margin-top: 12px; }
.item .row { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.item .grow { flex: 1; min-width: 0; }
.item b { font-size: 15px; }
.sub { color: var(--c-text-3); font-size: 12px; margin-top: 5px; display: flex; gap: 6px; align-items: center; flex-wrap: wrap; }
.ops { display: flex; gap: 6px; flex-shrink: 0; }

/* 路线详情 */
.route { cursor: pointer; }
.detail { margin-top: 14px; padding-top: 14px; border-top: 1px solid var(--c-border); cursor: default; }
.od { border-left: 2px solid var(--c-border); margin-left: 5px; padding-left: 14px; }
.od-line { display: flex; align-items: center; gap: 8px; padding: 3px 0; font-size: 13px; color: var(--c-text-2); }
.od-line .dot { margin-left: -24px; }
.dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.dot.o { background: var(--c-ok); }
.dot.d { background: var(--c-danger); }
.dot.w { background: var(--c-primary); width: 7px; height: 7px; margin-left: -22.5px; }
.wp-line { color: var(--c-text-3); }
.segs-head { font-size: 12px; color: var(--c-text-3); margin: 14px 0 8px; }
.segs { display: flex; flex-direction: column; gap: 8px; }
.seg {
  display: flex; align-items: center; gap: 12px;
  border: 1px solid var(--c-border); border-radius: var(--radius-sm);
  background: var(--c-bg); padding: 12px 14px; text-align: left;
  transition: background .15s ease;
}
.seg:active { background: var(--c-primary-soft); }
.seg-no {
  width: 26px; height: 26px; border-radius: 50%; flex-shrink: 0;
  background: var(--c-primary); color: #fff; font-size: 13px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}
.seg-od { flex: 1; font-size: 13px; font-weight: 600; color: var(--c-text); min-width: 0; }
.seg-od em { display: block; font-style: normal; font-weight: 400; font-size: 11px; color: var(--c-text-3); margin-top: 2px; }
.seg-go { font-size: 16px; flex-shrink: 0; }
</style>
