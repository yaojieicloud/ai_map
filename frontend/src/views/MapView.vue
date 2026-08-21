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

const mapEl = ref(null);
const loading = ref(true);
const q = ref("");
const sheetSpot = ref(null);   // 选中去处详情抽屉
const pick = ref(null);        // 地图点选抽屉 {lng, lat}
const pickTarget = ref(null);  // 从规划页带过来的选点目标：origin/destination/waypoint

let AMap = null;
let map = null;
let spotMarkers = [];
let allSpots = [];
let zones = [];
let resultLayer = [];

onMounted(async () => {
  // 从规划页 📍 跳来时，记录选点目标；选完点自动回填并跳回规划页
  pickTarget.value = store.plan.pickTarget || null;
  try {
    const cfg = await ensureAmapConfig();
    window._AMapSecurityConfig = { securityJsCode: cfg.amapJsSecurity };
    AMap = await AMapLoader.load({ key: cfg.amapJsKey, version: "2.0", plugins: ["AMap.Geocoder"] });
    map = new AMap.Map(mapEl.value, {
      zoom: 8.2,
      center: [HOME.lng, HOME.lat],
      mapStyle: "amap://styles/light",
      resizeEnable: true,
      zoomPosition: "rb", // 缩放控件移到右下，避免压住顶部搜索栏按钮
    });
    drawRings();
    setupLongPress();
    await Promise.all([loadZones(), loadSpots()]);
    drawResult();
  } catch (e) {
    toast("地图加载失败：" + e.message);
  } finally {
    loading.value = false;
  }
});

/* ---------- 长按弹出选点菜单 ----------
 * 关键修复：之前用 map.on("touchstart") 并读取 e.lnglat，但移动端 AMap 的触摸事件
 * 不保证携带 lnglat，导致 start() 第一行就 return、手指怎么按都不触发。
 * 改为监听地图容器上的原生 touch/mouse 事件（capture 确保一定能收到），
 * 用 map.containerToLngLat 反算经纬度，不依赖 AMap 事件 payload。 */
function setupLongPress() {
  const el = mapEl.value;
  if (!el || !map) return;
  const HOLD_MS = 700;   // 长按阈值（<1s 更跟手）
  const MOVE_TOL = 16;   // 移动超过此像素视为拖拽，取消
  let holdTimer = null;
  let sx = 0, sy = 0, mouseDown = false;

  const openAt = (clientX, clientY) => {
    const rect = el.getBoundingClientRect();
    const ll = map.containerToLngLat(new AMap.Pixel(clientX - rect.left, clientY - rect.top));
    const lng = ll.getLng(), lat = ll.getLat();
    // 先立即弹菜单（避免体感延迟），再逆地理编码补出地点名（经纬度仅留后台，不展示给用户）
    pick.value = { lng, lat, name: "地图选点（定位中…）" };
    try {
      const geocoder = new AMap.Geocoder({ timeout: 4000 });
      geocoder.getAddress([lng, lat], (status, result) => {
        if (status === "complete" && result && result.regeocode) {
          const addr = result.regeocode.formattedAddress
            || (result.regeocode.addressComponent && result.regeocode.addressComponent.street)
            || "地图选点";
          pick.value = { ...pick.value, name: addr };
        }
      });
    } catch (e) { /* 保留默认名 */ }
  };
  const clear = () => {
    if (holdTimer) { clearTimeout(holdTimer); holdTimer = null; }
  };

  // 触摸（移动端）
  const onTs = (e) => {
    const t = e.touches[0];
    if (!t) return;
    sx = t.clientX; sy = t.clientY;
    clear();
    holdTimer = setTimeout(() => { holdTimer = null; openAt(sx, sy); }, HOLD_MS);
  };
  const onTm = (e) => {
    const t = e.touches[0];
    if (!t || !holdTimer) return;
    if (Math.hypot(t.clientX - sx, t.clientY - sy) > MOVE_TOL) clear();
  };
  const onTe = () => clear();

  // 鼠标（桌面端调试用）
  const onMd = (e) => {
    mouseDown = true; sx = e.clientX; sy = e.clientY;
    clear();
    holdTimer = setTimeout(() => { holdTimer = null; if (mouseDown) openAt(sx, sy); }, HOLD_MS);
  };
  const onMm = (e) => {
    if (!mouseDown || !holdTimer) return;
    if (Math.hypot(e.clientX - sx, e.clientY - sy) > MOVE_TOL) clear();
  };
  const onMu = () => { mouseDown = false; clear(); };

  // capture:true 保证即便 AMap 内部 stopPropagation 也能收到
  const opt = { passive: true, capture: true };
  el.addEventListener("touchstart", onTs, opt);
  el.addEventListener("touchmove", onTm, opt);
  el.addEventListener("touchend", onTe, { capture: true });
  el.addEventListener("touchcancel", onTe, { capture: true });
  el.addEventListener("mousedown", onMd, opt);
  el.addEventListener("mousemove", onMm, opt);
  el.addEventListener("mouseup", onMu, opt);
}

async function loadSpots() {
  allSpots = await api.spots();
  drawSpots();
}

function drawSpots(list = allSpots) {
  spotMarkers.forEach((m) => map.remove(m));
  spotMarkers = [];
  list.forEach((s) => {
    const mk = new AMap.Marker({
      position: [s.lng, s.lat],
      anchor: "bottom-center",
      bubble: true, // 不吞地图事件，长按选点仍能命中地图
      content: `<div style="font-size:18px;line-height:1;text-shadow:0 1px 3px rgba(0,0,0,.35)">⭐</div>`,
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
        bubble: true, // 不吞地图事件，长按选点仍能命中地图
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
  const navWps = store.lastResult?.navWaypoints;
  let pts = [];
  if (navWps && navWps.length > 1) {
    // 优先用后端沿真实驾车路线加密的点，线与高德一致
    pts = navWps.map((p) => [p.lng, p.lat]);
  } else if (r) {
    if (r.origin) pts.push([r.origin.lng, r.origin.lat]);
    if (r.waypoints) r.waypoints.forEach((w) => pts.push([w.lng, w.lat]));
    if (r.destination) pts.push([r.destination.lng, r.destination.lat]);
  }
  if (pts.length > 1) {
    const line = new AMap.Polyline({
      path: pts,
      strokeColor: "#0a9b57", // 高德路线绿
      strokeWeight: 7,
      strokeOpacity: 0.9,
      showDir: true, // 方向箭头，便于区分前进/后退
      lineJoin: "round",
      lineCap: "round",
      zIndex: 50,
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
  const pt = { name: p.name || `地图选点(${p.lng.toFixed(4)},${p.lat.toFixed(4)})`, lng: p.lng, lat: p.lat };
  // 从规划页带目标来时：直接写入指定字段并跳回规划页
  const target = pickTarget.value;
  pickTarget.value = null;
  store.plan.pickTarget = null;
  if (target) {
    if (target === "origin") store.plan.origin = pt;
    if (target === "destination") store.plan.destination = pt;
    if (target === "waypoint") store.plan.waypoints.push(pt);
    router.push("/plan");
    return;
  }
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

    <div v-if="pickTarget" class="pick-target">
      {{ pickTarget === 'origin' ? '📍 长按地图选「起点」' : pickTarget === 'destination' ? '📍 长按地图选「终点」' : '📍 长按地图加「途经点」' }}
    </div>

    <div class="legend">
      <span>⭐ 推荐去处</span>
      <span class="lg-zone"><i style="background:#e5484d"></i>外牌禁行</span>
      <span class="lg-zone"><i style="background:#f5a623"></i>限摩区</span>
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
.pick-target {
  position: absolute; top: 60px; left: 50%; transform: translateX(-50%); z-index: 1001;
  background: var(--c-primary); color: #fff; font-size: 13px; font-weight: 600;
  padding: 9px 18px; border-radius: 99px; box-shadow: 0 4px 16px rgba(37,99,235,.35); white-space: nowrap;
}
.search-bar {
  position: absolute; top: 12px; left: 12px; right: 12px; z-index: 1000;
  display: flex; gap: 8px;
}
.search-bar input {
  flex: 1; border: none; border-radius: var(--radius-sm); padding: 12px 16px;
  background: #fff; box-shadow: var(--shadow); font-size: 14px; outline: none;
}
.legend {
  position: absolute; bottom: 12px; left: 12px; z-index: 1000;
  background: rgba(255,255,255,.94); border-radius: var(--radius-sm); padding: 8px 12px;
  font-size: 11px; color: var(--c-text-2); display: flex; gap: 12px; flex-wrap: wrap; max-width: 72vw;
  box-shadow: var(--shadow);
}
.legend i { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 3px; }
</style>
