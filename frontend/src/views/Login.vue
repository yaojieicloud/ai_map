<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { api } from "../api/client.js";
import { store } from "../store.js";
import { toast } from "../utils/toast.js";

const router = useRouter();
const token = ref("");
const busy = ref(false);

async function doLogin() {
  if (!token.value.trim() || busy.value) return;
  busy.value = true;
  try {
    await api.login(token.value.trim());
    store.authed = true;
    router.replace("/map");
  } catch (e) {
    toast(e.status === 401 ? "口令无效" : "登录失败：" + e.message);
  } finally {
    busy.value = false;
  }
}
</script>

<template>
  <div class="login">
    <div class="login-box">
      <div class="logo">🏍️</div>
      <h1>ai_map</h1>
      <p class="sub">外牌摩托车骑行规划 · 避开禁行区</p>
      <input
        v-model="token"
        type="password"
        placeholder="访问口令"
        autocomplete="off"
        @keyup.enter="doLogin"
      />
      <button class="btn" :disabled="busy || !token.trim()" @click="doLogin">
        {{ busy ? "登录中…" : "进入" }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.login { height: 100%; display: flex; align-items: center; justify-content: center; background: linear-gradient(165deg, #1e4fd6, #2563eb 55%, #5b8def); }
.login-box { width: min(360px, 88vw); text-align: center; color: #fff; padding: 0 8px; }
.logo { font-size: 56px; }
h1 { font-size: 30px; margin-top: 10px; letter-spacing: 2px; font-weight: 700; }
.sub { opacity: .85; font-size: 13px; margin: 8px 0 32px; }
input {
  width: 100%; padding: 15px 18px; border: none; border-radius: var(--radius-sm);
  font-size: 16px; margin-bottom: 16px; outline: none; background: rgba(255,255,255,.96);
}
.btn { width: 100%; background: #fff; color: var(--c-primary-dark); padding: 15px; font-size: 16px; }
.btn:active { filter: brightness(.96); }
</style>
