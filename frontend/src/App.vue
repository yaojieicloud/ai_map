<script setup>
import { onMounted } from "vue";
import { useRoute } from "vue-router";
import { store, checkAuth } from "./store.js";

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
  </div>
</template>
