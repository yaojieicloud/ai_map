import { createRouter, createWebHashHistory } from "vue-router";
import { store, checkAuth } from "./store.js";

const routes = [
  { path: "/", redirect: "/map" },
  { path: "/login", name: "login", component: () => import("./views/Login.vue") },
  { path: "/map", name: "map", component: () => import("./views/MapView.vue") },
  { path: "/plan", name: "plan", component: () => import("./views/PlanView.vue") },
  { path: "/fav", name: "fav", component: () => import("./views/FavView.vue") },
  { path: "/me", name: "me", component: () => import("./views/MeView.vue") },
];

export const router = createRouter({
  history: createWebHashHistory(),
  routes,
});

router.beforeEach(async (to) => {
  if (to.name === "login") return true;
  if (store.authed === null) await checkAuth();
  if (!store.authed) return { name: "login" };
  return true;
});
