<script setup>
import { onMounted, onUnmounted, ref, computed } from "vue";
import { api } from "../api/client.js";
import { store, setMode, clearPlan } from "../store.js";
import { openAmapNav, splitNav } from "../utils/nav.js";
import { toast } from "../utils/toast.js";

const MODES = ["时间优先", "风景优先", "自定义"];
const busy = ref(false);
const step = ref("");
const result = ref(null); // {plan, mileage, quality, critique, zoneHits, model, elapsedMs}
let pollTimer = null;

onMounted(() => {
  restore();
});
onUnmounted(() => clearInterval(pollTimer));

async function restore() {
  try {
    const job = await api.planLatest();
    if (!job) return;
    if (job.status === "running") {
      step.value = job.step || "恢复规划任务…";
      startPoll(job.id);
    } else if (job.status === "done" && job.result) {
      result.value = job.result;
      store.lastResult = job.result;
    }
  } catch { /* 无历史任务 */ }
}

async function startPlan() {
  if (!store.plan.origin || !store.plan.destination) {
    toast("请先在地图页点选起点与终点");
    return;
  }
  busy.value = true;
  result.value = null;
  step.value = "已提交，正在排队…";
  try {
    const { jobId } = await api.createPlan({
      mode: store.plan.mode,
      text: store.plan.text,
      origin: store.plan.origin,
      destination: store.plan.destination,
      waypoints: store.plan.waypoints,
    });
    startPoll(jobId);
  } catch (e) {
    busy.value = false;
    toast("提交失败：" + e.message);
  }
}

function startPoll(jobId) {
  busy.value = true;
  clearInterval(pollTimer);
  pollTimer = setInterval(async () => {
    try {
      const job = await api.planJob(jobId);
      step.value = job.step || "";
      if (job.status === "done") {
        clearInterval(pollTimer);
        busy.value = false;
        result.value = job.result;
        store.lastResult = job.result;
        toast("规划完成，已切到地图页查看");
      } else if (job.status === "error") {
        clearInterval(pollTimer);
        busy.value = false;
        toast("规划失败：" + (job.error || "未知错误"));
      }
    } catch { /* 忽略瞬时错误 */ }
  }, 3000);
}

function removeWp(i) {
  store.plan.waypoints.splice(i, 1);
}

function navAll() {
  if (!result.value?.plan) return;
  const p = result.value.plan;
  // 优先用服务端沿真实路线加密后的钉点（防高德偏航），无则回退 LLM 途经点
  const navWps = result.value.navWaypoints || p.waypoints || [];
  openAmapNav(p.origin, p.destination, navWps);
}

// 分段导航：途经点 >16 时切成多段（每段 ≤16），首尾衔接
const navSegments = computed(() => {
  if (!result.value?.plan) return [];
  const p = result.value.plan;
  const navWps = result.value.navWaypoints || p.waypoints || [];
  return splitNav(p.origin, p.destination, navWps, 16);
});

function navSegment(seg) {
  openAmapNav(seg.origin, seg.destination, seg.waypoints);
}

function saveAsRoute() {
  if (!result.value?.plan) return;
  const p = result.value.plan;
  api.saveRoute({
    name: p.summary || `${p.origin?.name || "起点"} → ${p.destination?.name || "终点"}`,
    origin: p.origin,
    destination: p.destination,
    waypoints: p.waypoints || [],
    mode: store.plan.mode,
  }).then(() => toast("已保存到收藏-路线")).catch((e) => toast("保存失败：" + e.message));
}

function reset() {
  clearInterval(pollTimer);
  busy.value = false;
  result.value = null;
  step.value = "";
  clearPlan();
}
</script>

<template>
  <div class="page">
    <div class="page-head">路线规划</div>

    <!-- 模式选择前置 -->
    <div class="card">
      <div class="label">规划模式</div>
      <div class="mode-row">
        <button
          v-for="m in MODES" :key="m"
          class="mode" :class="{ on: store.plan.mode === m }"
          @click="setMode(m)"
        >{{ m }}</button>
      </div>
      <input
        v-if="store.plan.mode === '自定义'"
        v-model="store.plan.text"
        class="txt"
        placeholder="自由意图，如：走湖边、少红绿灯、去两个古镇"
      />
    </div>

    <!-- 起终点/途经点 -->
    <div class="card">
      <div class="label">起终点（在地图页点选）</div>
      <div class="od">
        <div class="od-item"><i class="dot o"></i>{{ store.plan.origin?.name || "未选起点" }}</div>
        <div class="od-item"><i class="dot d"></i>{{ store.plan.destination?.name || "未选终点" }}</div>
      </div>
      <div v-if="store.plan.waypoints.length" class="wps">
        <div class="label">手动途经点</div>
        <div v-for="(w, i) in store.plan.waypoints" :key="i" class="wp">
          <span>{{ w.name }}</span>
          <button @click="removeWp(i)">✕</button>
        </div>
      </div>
      <router-link to="/map" class="btn ghost" style="margin-top:10px">去地图选点</router-link>
    </div>

    <div class="card">
      <button class="btn" :disabled="busy" @click="startPlan">
        {{ busy ? "规划中…" : "开始规划（约 1–2 分钟）" }}
      </button>
      <p v-if="busy" class="step">⏳ {{ step }}</p>
      <p class="hint">LLM 生成约需 1–2 分钟，可切走再回来，进度自动恢复。</p>
    </div>

    <!-- 结果 -->
    <div v-if="result?.plan" class="card result">
      <div class="label">规划结果</div>
      <p class="summary">{{ result.plan.summary }}</p>
      <div class="tags">
        <span v-if="result.mileage" class="tag">
          累计 {{ result.mileage.totalKm }}km（直线 {{ result.mileage.directKm }}km，上限 {{ result.mileage.maxKm }}km）
        </span>
        <span v-if="result.critique?.score != null" class="tag" :class="result.critique.score >= 8 ? 'ok' : 'warn'">
          评分 {{ result.critique.score }}/10
        </span>
        <span v-if="result.model" class="tag">{{ result.model }}</span>
        <span v-if="result.navWaypoints" class="tag">导航钉点 {{ result.navWaypoints.length }}</span>
        <span v-if="result.elapsedMs" class="tag">{{ Math.round(result.elapsedMs / 1000) }}s</span>
      </div>

      <div class="wp-list">
        <div class="wp-item"><i class="dot o"></i>{{ result.plan.origin?.name }}</div>
        <div v-for="(w, i) in result.plan.waypoints || []" :key="i" class="wp-item">
          <i class="dot w"></i>
          <div>
            <b>{{ w.name }}</b>
            <p v-if="w.reason" class="why">{{ w.reason }}</p>
          </div>
        </div>
        <div class="wp-item"><i class="dot d"></i>{{ result.plan.destination?.name }}</div>
      </div>

      <p v-if="result.plan.notes" class="notes">📌 {{ result.plan.notes }}</p>
      <p v-if="result.zoneHits?.length" class="zones">
        ⚠️ 禁行提醒：<span v-for="(h, i) in result.zoneHits" :key="i">{{ h.zone }}（{{ h.point }}）<span v-if="i < result.zoneHits.length - 1">、</span></span>
      </p>
      <p v-if="result.critique?.critique" class="notes">💬 审核：{{ result.critique.critique }}</p>

      <div class="actions">
        <router-link to="/map" class="btn ghost">查看地图轨迹</router-link>
        <button v-if="navSegments.length === 1" class="btn" @click="navAll">🧭 高德导航</button>
        <button
          v-for="(seg, i) in navSegments"
          v-else
          :key="i"
          class="btn"
          @click="navSegment(seg)"
        >🧭 第 {{ i + 1 }}/{{ navSegments.length }} 段导航</button>
      </div>
      <button class="btn ghost" style="margin-top:8px" @click="saveAsRoute">⭐ 存为收藏路线</button>
    </div>

    <button v-if="result" class="btn small" style="margin:0 auto 30px;display:flex" @click="reset">清空重规划</button>
  </div>
</template>

<style scoped>
.label { font-size: 13px; color: var(--c-text-2); margin-bottom: 8px; font-weight: 600; }
.mode-row { display: flex; gap: 8px; }
.mode {
  flex: 1; padding: 10px 0; border: 1px solid var(--c-border); border-radius: 10px;
  background: #fff; color: var(--c-text-2); font-weight: 600;
}
.mode.on { border-color: var(--c-primary); color: var(--c-primary); background: #eef3fb; }
.txt { width: 100%; margin-top: 10px; padding: 10px; border: 1px solid var(--c-border); border-radius: 8px; }
.od-item { display: flex; align-items: center; gap: 8px; padding: 5px 0; color: var(--c-text-2); }
.dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.dot.o { background: var(--c-ok); }
.dot.d { background: var(--c-danger); }
.dot.w { background: var(--c-primary); }
.wps { margin-top: 8px; }
.wp { display: flex; justify-content: space-between; color: var(--c-text-2); padding: 3px 0; }
.wp button { border: none; background: none; color: var(--c-text-3); }
.step { color: var(--c-primary); margin-top: 10px; font-size: 13px; }
.hint { color: var(--c-text-3); font-size: 12px; margin-top: 8px; }
.summary { font-weight: 600; margin-bottom: 8px; }
.tags { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 12px; }
.wp-list { border-left: 2px solid var(--c-border); margin-left: 5px; padding-left: 14px; }
.wp-item { display: flex; align-items: flex-start; gap: 8px; padding: 4px 0; position: relative; }
.wp-item .dot { margin-top: 5px; margin-left: -24px; }
.why { font-size: 12px; color: var(--c-text-3); }
.notes, .zones { font-size: 13px; color: var(--c-text-2); margin-top: 10px; line-height: 1.5; }
.zones { color: var(--c-warn); }
.actions { display: flex; gap: 10px; margin-top: 14px; }
</style>
