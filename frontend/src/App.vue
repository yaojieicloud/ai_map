<script setup>
import { onMounted } from "vue";
import { useRoute } from "vue-router";
import { store, checkAuth } from "./store.js";
import { toastState } from "./utils/toast.js";

const route = useRoute();

onMounted(async () => {
  await checkAuth();
});
</script>

<template>
  <div class="app-shell">
    <main class="app-main">
      <router-view />
    </main>

    <nav v-if="store.authed && route.name !== 'login'" class="tabbar">
      <router-link to="/map">
        <span class="ico">🗺️</span>地图
      </router-link>
      <router-link to="/plan">
        <span class="ico">🧭</span>规划
      </router-link>
      <router-link to="/fav">
        <span class="ico">⭐</span>收藏
      </router-link>
      <router-link to="/me">
        <span class="ico">👤</span>我的
      </router-link>
    </nav>

    <!-- 全局操作反馈（收藏/保存/规划状态等） -->
    <transition name="toast-fade">
      <div v-show="toastState.visible" class="global-toast">{{ toastState.msg }}</div>
    </transition>
  </div>
</template>

<style>
.global-toast {
  position: fixed;
  left: 50%;
  top: 18%;
  transform: translateX(-50%);
  z-index: 9999;
  max-width: 82vw;
  padding: 10px 18px;
  background: rgba(17, 24, 39, 0.92);
  color: #fff;
  font-size: 14px;
  line-height: 1.4;
  border-radius: 10px;
  text-align: center;
  box-shadow: 0 8px 28px rgba(0, 0, 0, 0.32);
  pointer-events: none;
}
.toast-fade-enter-active,
.toast-fade-leave-active {
  transition: opacity 0.2s ease;
}
.toast-fade-enter-from,
.toast-fade-leave-to {
  opacity: 0;
}
</style>
