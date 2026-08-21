import { reactive } from "vue";
import { api } from "./api/client.js";

/** 全局响应式状态：登录态、高德配置、规划上下文（地图/规划两个 Tab 共享）。 */
export const store = reactive({
  authed: null, // null = 未判定
  amapConfig: null,
  plan: {
    mode: localStorage.getItem("planMode") || "时间优先",
    origin: null,
    destination: null,
    waypoints: [], // [{name, lng, lat}]
    text: "",
    pickTarget: null, // 从规划页点 📍 进地图时，记录要回填的字段：origin/destination/waypoint
  },
  lastResult: null, // 最近一次规划结果（供地图页画线）
});

export function setMode(m) {
  store.plan.mode = m;
  localStorage.setItem("planMode", m);
}

export function clearPlan() {
  store.plan.origin = null;
  store.plan.destination = null;
  store.plan.waypoints = [];
  store.plan.text = "";
  store.plan.pickTarget = null;
}

export async function ensureAmapConfig() {
  if (!store.amapConfig) {
    store.amapConfig = await api.config();
  }
  return store.amapConfig;
}

export async function checkAuth() {
  try {
    store.authed = (await api.me()).authed;
  } catch {
    store.authed = false;
  }
  return store.authed;
}
