<script setup>
import { onMounted, onUnmounted, ref, computed } from "vue";
import { useRouter } from "vue-router";
import { api } from "../api/client.js";
import { store, setMode, clearPlan } from "../store.js";
import { openAmapNav, splitNav } from "../utils/nav.js";
import { toast } from "../utils/toast.js";
import PoiInput from "../components/PoiInput.vue";

const router = useRouter();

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

/* 点 📍 跳地图选点：记录要回填的字段，地图选完点会写回对应字段并跳回本页 */
function goPick(field) {
  store.plan.pickTarget = field; // "origin" | "destination" | "waypoint"
  router.push("/map");
}

function navSegmentsFor(p, navWps) {
  return splitNav(p.origin, p.destination, navWps || [], 16);
}

// 分段导航：途经点 >16 时切成多段（每段 ≤16，首尾衔接）。
// 优先用服务端沿真实路线加密后的钉点（防高德偏航），无则回退 LLM 途经点。
const navSegments = computed(() => {
  if (!result.value?.plan) return [];
  const p = result.value.plan;
  const navWps = result.value.navWaypoints || p.waypoints || [];
  return navSegmentsFor(p, navWps);
});

function navSegment(seg) {
  openAmapNav(seg.origin, seg.destination, seg.waypoints);
}

/* ---------- 收藏路线：命名弹窗 + 防重入 ---------- */
const showNameDlg = ref(false);
const routeName = ref("");
const saving = ref(false);

function askSave() {
  if (!result.value?.plan || saving.value) return;
  const p = result.value.plan;
  // 默认名 = 终点名 + "路线"（如：观潮胜地公园路线）
  routeName.value = `${p.destination?.name || p.summary || "未命名"}路线`;
  showNameDlg.value = true;
}

async function confirmSave() {
  if (saving.value) return; // 防重入：避免连点产生重复收藏
  const name = (routeName.value || "").trim();
  if (!name) {
    toast("请给路线取个名字");
    return;
  }
  const p = result.value.plan;
  saving.value = true;
  try {
    await api.saveRoute({
      name,
      origin: p.origin,
      destination: p.destination,
      waypoints: p.waypoints || [],
      navWaypoints: result.value.navWaypoints || [],
      mode: store.plan.mode,
    });
    showNameDlg.value = false;
    toast("已保存到收藏-路线");
  } catch (e) {
    toast("保存失败：" + e.message);
  } finally {
    saving.value = false;
  }
}

async function reset() {
  clearInterval(pollTimer);
  busy.value = false;
  result.value = null;
  step.value = "";
  store.lastResult = null; // 同步清掉地图页画的路线
  clearPlan();
  // 同时清掉后端最近一次任务，否则刷新后 restore() 会把它恢复回来
  try {
    await api.planClear();
  } catch {
    /* 忽略 */
  }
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

    <!-- 起终点/途经点：文本框输入 + 高德联想 + 📍 地图选点 -->
    <div class="card">
      <div class="label">起点</div>
      <PoiInput
        :model="store.plan.origin"
        placeholder="输入起点，如：西岑 / 上海青浦"
        @update:model="(v) => (store.plan.origin = v)"
        @pick="goPick('origin')"
      />
      <div class="label" style="margin-top:12px">终点</div>
      <PoiInput
        :model="store.plan.destination"
        placeholder="输入终点，如：杭州西湖 / 观潮胜地公园"
        @update:model="(v) => (store.plan.destination = v)"
        @pick="goPick('destination')"
      />
      <div v-if="store.plan.waypoints.length" class="wps">
        <div class="label">手动途经点</div>
        <div v-for="(w, i) in store.plan.waypoints" :key="i" class="wp">
          <span>{{ w.name }}</span>
          <button @click="removeWp(i)">✕</button>
        </div>
      </div>
      <button class="btn ghost" style="margin-top:10px" @click="goPick('waypoint')">📍 去地图加途经点</button>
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
        <button
          v-for="(seg, i) in navSegments"
          :key="i"
          class="btn"
          @click="navSegment(seg)"
        >🧭 {{ navSegments.length === 1 ? "高德导航" : `第 ${i + 1}/${navSegments.length} 段导航` }}</button>
      </div>
      <p v-if="navSegments.length > 1" class="nav-hint">
        本路线已加密 {{ (result.navWaypoints || result.plan.waypoints || []).length }} 个钉点，
        分 {{ navSegments.length }} 段（每段 ≤16 个途经点）。手机高德依次点击各段即可连续导航。
      </p>
      <button class="btn ghost" style="margin-top:8px" :disabled="saving" @click="askSave">
        {{ saving ? "保存中…" : "⭐ 存为收藏路线" }}
      </button>
    </div>

    <!-- 收藏命名弹窗 -->
    <div v-if="showNameDlg" class="modal-mask" @click.self="showNameDlg = false">
      <div class="modal">
        <div class="modal-title">给路线取个名字</div>
        <input v-model="routeName" class="txt" maxlength="40" placeholder="如：周末环太湖摩旅" @keyup.enter="confirmSave" />
        <div class="modal-actions">
          <button class="btn ghost" :disabled="saving" @click="showNameDlg = false">取消</button>
          <button class="btn" :disabled="saving" @click="confirmSave">{{ saving ? "保存中…" : "保存" }}</button>
        </div>
      </div>
    </div>

    <button v-if="result" class="btn small" style="margin:0 auto 30px;display:flex" @click="reset">清空重规划</button>
  </div>
</template>

<style scoped>
.modal-mask {
  position: fixed; inset: 0; z-index: 1000;
  background: rgba(23, 24, 28, 0.45);
  display: flex; align-items: center; justify-content: center;
}
.modal {
  width: 84%; max-width: 340px; background: #fff; border-radius: 20px;
  padding: 22px 20px; box-shadow: 0 16px 48px rgba(23, 24, 28, 0.25);
}
.modal-title { font-size: 16px; font-weight: 700; margin-bottom: 14px; }
.modal .txt { margin-top: 0; }
.modal-actions { display: flex; gap: 10px; margin-top: 18px; }
.modal-actions .btn { flex: 1; }
.nav-hint { font-size: 12px; color: var(--c-text-3); margin-top: 10px; line-height: 1.6; }
.label { font-size: 13px; color: var(--c-text-2); margin-bottom: 10px; font-weight: 600; letter-spacing: .5px; }
.mode-row { display: flex; gap: 10px; }
.mode {
  flex: 1; padding: 12px 0; border: 1px solid var(--c-border); border-radius: var(--radius-sm);
  background: var(--c-card); color: var(--c-text-2); font-weight: 600; font-size: 14px;
  transition: all .15s ease;
}
.mode.on { border-color: var(--c-primary); color: var(--c-primary); background: var(--c-primary-soft); }
.txt { width: 100%; margin-top: 12px; padding: 12px; border: 1px solid var(--c-border); border-radius: var(--radius-sm); background: var(--c-bg); outline: none; }
.txt:focus { border-color: var(--c-primary); background: #fff; }
.od-item { display: flex; align-items: center; gap: 8px; padding: 6px 0; color: var(--c-text-2); }
.dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.dot.o { background: var(--c-ok); }
.dot.d { background: var(--c-danger); }
.dot.w { background: var(--c-primary); }
.wps { margin-top: 10px; }
.wp { display: flex; justify-content: space-between; align-items: center; color: var(--c-text-2); padding: 6px 10px; background: var(--c-bg); border-radius: var(--radius-sm); margin-top: 6px; }
.wp button { border: none; background: none; color: var(--c-text-3); font-size: 14px; padding: 2px 6px; }
.step { color: var(--c-primary); margin-top: 12px; font-size: 13px; }
.hint { color: var(--c-text-3); font-size: 12px; margin-top: 10px; line-height: 1.6; }
.summary { font-weight: 600; font-size: 15px; margin-bottom: 12px; line-height: 1.5; }
.tags { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }
.wp-list { border-left: 2px solid var(--c-border); margin-left: 5px; padding-left: 14px; }
.wp-item { display: flex; align-items: flex-start; gap: 8px; padding: 5px 0; position: relative; }
.wp-item .dot { margin-top: 5px; margin-left: -24px; }
.why { font-size: 12px; color: var(--c-text-3); margin-top: 2px; }
.notes, .zones { font-size: 13px; color: var(--c-text-2); margin-top: 12px; line-height: 1.6; }
.zones { color: var(--c-warn); }
.actions { display: flex; gap: 10px; margin-top: 16px; flex-wrap: wrap; }
.actions .btn { flex: 1; min-width: 110px; width: auto; }
</style>
