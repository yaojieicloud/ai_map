<script setup>
import { onMounted, ref } from "vue";
import { useRouter } from "vue-router";
import { api } from "../api/client.js";
import { store } from "../store.js";
import { toast } from "../utils/toast.js";

const router = useRouter();
const stats = ref(null);

onMounted(async () => {
  try {
    stats.value = await api.stats();
  } catch (e) {
    toast("加载统计失败：" + e.message);
  }
});

async function logout() {
  if (!confirm("确定退出登录？")) return;
  try { await api.logout(); } catch { /* ignore */ }
  store.authed = false;
  router.replace("/login");
}
</script>

<template>
  <div class="page">
    <div class="page-head">我的</div>

    <div class="card">
      <div class="stat-grid">
        <div class="stat"><b>{{ stats?.total ?? "-" }}</b><span>去处总数</span></div>
        <div class="stat"><b>{{ stats?.favorited ?? "-" }}</b><span>已收藏</span></div>
        <div class="stat"><b>{{ stats?.visitedSpots ?? "-" }}</b><span>去过</span></div>
        <div class="stat"><b>{{ stats?.visitCount ?? "-" }}</b><span>打卡次数</span></div>
        <div class="stat wide"><b>{{ (stats?.totalKm ?? 0).toFixed(0) }} km</b><span>累计骑行里程</span></div>
      </div>
    </div>

    <div class="card">
      <div class="label">关于</div>
      <p class="desc">
        ai_map 是外牌摩托车骑行规划工具：基于 108 个核验去处与真实禁摩/限行区边界，
        用 LLM 生成避开高速、高架与禁行区的路线，支持时间优先 / 风景优先 / 自定义三种模式。
      </p>
    </div>

    <div class="card">
      <button class="btn danger" @click="logout">退出登录</button>
    </div>
  </div>
</template>

<style scoped>
.label { font-size: 13px; color: var(--c-text-2); margin-bottom: 10px; font-weight: 600; letter-spacing: .5px; }
.desc { font-size: 14px; color: var(--c-text-2); line-height: 1.7; }
.stat-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; }
.stat {
  text-align: center; background: var(--c-bg); border-radius: var(--radius-sm);
  padding: 18px 8px;
}
.stat.wide { grid-column: 1 / -1; background: var(--c-primary-soft); }
.stat.wide b { color: var(--c-primary); }
.stat b { display: block; font-size: 26px; font-weight: 700; color: var(--c-text); letter-spacing: .5px; }
.stat span { display: block; margin-top: 4px; font-size: 12px; color: var(--c-text-3); }
</style>
