<script setup>
import { onMounted, ref } from "vue";
import { useRouter } from "vue-router";
import AMapLoader from "@amap/amap-jsapi-loader";
import { api } from "../api/client.js";
import { store, ensureAmapConfig } from "../store.js";
import { openAmapNav } from "../utils/nav.js";
import { toast } from "../utils/toast.js";
import SpotSheet from "../components/SpotSheet.vue";
import PickSheet from "../components/PickSheet.vue";

const router = useRouter();

/** 常驻点：上海青浦西岑（G318 沿线） */
const HOME = { name: "西岑（常驻点）", lng: 120.9175, lat: 31.0295 };

const CAT_COLORS = {
  湖: "#1a73e8", "江·河": "#0aa6a6", "山·溪": "#8e44ad", 古镇: "#c0392b",
  路: "#d35400", 吃: "#16a085", 住: "#5c6bc0", 其他: "#95a5a6",
};

const mapEl = ref(null);
const loading = ref(true);
const q = ref("");
const sheetSpot = ref(null);   // 选中去处详情抽屉
const pick = ref(null);        // 地图点选抽屉 {lng, lat}

let AMap = null;
let map = null;
let spotMarkers = [];
let allSpots = [];
let zones = [];
let resultLayer = [];

onMounted(async () => {
  try {
    const cfg = await ensureAmapConfig();
    window._AMapSecurityConfig = { securityJsCode: cfg.amapJsSecurity };
    AMap = await AMapLoader.load({ key: cfg.amapJsKey, version: "2.0" });
    map = new AMap.Map(mapEl.value, {
      zoom: 8.2,
      center: [HOME.lng, HOME.lat],
      mapStyle: "amap://styles/light",
      resizeEnable: true,
      zoomPosition: "rb", // 缩放控件移到右下，避免压住顶部搜索栏按钮
    });
    drawRings();
    map.on("click", (e) => {
      pick.value = { lng: e.lnglat.getLng(), lat: e.lnglat.getLat() };
    });
    await Promise.all([loadZones(), loadSpots()]);
    drawResult();
  } catch (e) {
    toast("地图加载失败：" + e.message);
  } finally {
    loading.value = false;
  }
});

async function loadSpots() {
  allSpots = await api.spots();
  drawSpots();
}

function drawSpots(list = allSpots) {
  spotMarkers.forEach((m) => map.remove(m));
  spotMarkers = [];
  list.forEach((s) => {
    const color = CAT_COLORS[s.category] || CAT_COLORS["其他"];
    const mk = new AMap.Marker({
      position: [s.lng, s.lat],
      anchor: "bottom-center",
      content: `<div style="width:14px;height:14px;border-radius:50%;background:${color};border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.35)"></div>`,
    });
    mk.on("click", () => {
      sheetSpot.value = s;
      pick.value = null;
    });
    map.add(mk);
    spotMarkers.push(mk);
  });
}

async function loadZones() {
  zones = await api.zones();
  zones.forEach((z) => {
    (z.boundary || []).forEach((ring) => {
      if (!Array.isArray(ring) || ring.length < 3) return;
      const poly = new AMap.Polygon({
        path: ring,
        strokeColor: z.type === "外牌" ? "#e5484d" : "#f5a623",
        strokeWeight: 1.6,
        fillColor: z.type === "外牌" ? "#e5484d" : "#f5a623",
        fillOpacity: 0.08,
        cursor: "pointer",
      });
      poly.on("click", () => toast(`${z.name}：${z.desc || ""}`, 3500));
      map.add(poly);
    });
  });
}

function drawRings() {
  [100, 200, 300].forEach((km, i) => {
    const circle = new AMap.Circle({
      center: [HOME.lng, HOME.lat],
      radius: km * 1000,
      strokeColor: "#8f959e",
      strokeWeight: 1,
      strokeStyle: "dashed",
      strokeOpacity: 0.5,
      fillOpacity: 0,
    });
    map.add(circle);
    if (i === 1) {
      const home = new AMap.Marker({
        position: [HOME.lng, HOME.lat],
        anchor: "bottom-center",
        content: `<div style="font-size:22px;line-height:1">🏠</div>`,
      });
      map.add(home);
    }
  });
}

function doSearch() {
  const kw = q.value.trim();
  drawSpots(kw ? allSpots.filter((s) =>
    (s.name + s.province + s.category + s.addr + s.description).includes(kw)
  ) : allSpots);
}

function drawResult() {
  resultLayer.forEach((l) => map.remove(l));
  resultLayer = [];
  const r = store.lastResult?.plan;
  if (!r) return;
  const pts = [];
  if (r.origin) pts.push([r.origin.lng, r.origin.lat]);
  (r.waypoints || []).forEach((w) => pts.push([w.lng, w.lat]));
  if (r.destination) pts.push([r.destination.lng, r.destination.lat]);
  if (pts.length > 1) {
    const line = new AMap.Polyline({
      path: pts,
      strokeColor: "#1a73e8",
      strokeWeight: 4,
      strokeOpacity: 0.85,
    });
    map.add(line);
    resultLayer.push(line);
    map.setFitView(resultLayer, false, [60, 60, 60, 60]);
  }
}

/* ---------- 抽屉动作 ---------- */
function navTo(spot) {
  openAmapNav(HOME, spot, []);
}
function planTo(spot) {
  store.plan.origin = { ...HOME };
  store.plan.destination = { name: spot.name, lng: spot.lng, lat: spot.lat };
  router.push("/plan");
}
function pickAction(action) {
  const p = pick.value;
  pick.value = null;
  if (!p) return;
  const pt = { name: `地图选点(${p.lng.toFixed(4)},${p.lat.toFixed(4)})`, lng: p.lng, lat: p.lat };
  if (action === "origin") store.plan.origin = pt;
  if (action === "destination") store.plan.destination = pt;
  if (action === "waypoint") store.plan.waypoints.push(pt);
  router.push("/plan");
}
</script>

<template>
  <div class="map-view">
    <div class="search-bar">
      <input v-model="q" placeholder="搜索去处 / 省份 / 分类" @input="doSearch" />
      <button class="btn small ghost" @click="q = ''; doSearch()">清除</button>
    </div>
    <div ref="mapEl" class="map-box"></div>
    <div v-if="loading" class="map-loading">地图加载中…</div>

    <div class="legend">
      <span v-for="(c, k) in CAT_COLORS" :key="k"><i :style="{ background: c }"></i>{{ k }}</span>
    </div>

    <SpotSheet
      v-if="sheetSpot"
      :spot="sheetSpot"
      @close="sheetSpot = null"
      @nav="navTo(sheetSpot)"
      @plan="planTo(sheetSpot)"
    />
    <PickSheet v-if="pick" :point="pick" @close="pick = null" @action="pickAction" />
  </div>
</template>

<style scoped>
.map-view { height: 100%; position: relative; }
.map-box { position: absolute; inset: 0; }
.map-loading { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; color: var(--c-text-2); background: rgba(255,255,255,.6); }
.search-bar {
  position: absolute; top: 10px; left: 10px; right: 10px; z-index: 1000;
  display: flex; gap: 8px;
}
.search-bar input {
  flex: 1; border: none; border-radius: 10px; padding: 10px 12px;
  background: #fff; box-shadow: 0 2px 8px rgba(0,0,0,.12); font-size: 14px; outline: none;
}
.legend {
  position: absolute; bottom: 10px; left: 10px; z-index: 1000;
  background: rgba(255,255,255,.92); border-radius: 8px; padding: 6px 8px;
  font-size: 11px; color: var(--c-text-2); display: flex; gap: 8px; flex-wrap: wrap; max-width: 70vw;
}
.legend i { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 3px; }
</style>
