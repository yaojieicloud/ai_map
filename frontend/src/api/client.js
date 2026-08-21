/* ---------- API 封装 ---------- */
const BASE = "";

async function request(path, options = {}) {
  const res = await fetch(BASE + path, {
    credentials: "include",
    headers: options.body ? { "Content-Type": "application/json" } : {},
    ...options,
    body: options.body ? JSON.stringify(options.body) : undefined,
  });
  if (res.status === 401) {
    const err = new Error("unauthorized");
    err.status = 401;
    throw err;
  }
  let data = null;
  try {
    data = await res.json();
  } catch {
    /* empty body */
  }
  if (!res.ok) {
    const err = new Error(data?.detail || `HTTP ${res.status}`);
    err.status = res.status;
    err.data = data;
    throw err;
  }
  return data;
}

export const api = {
  me: () => request("/api/me"),
  login: (token) => request("/api/login", { method: "POST", body: { token } }),
  logout: () => request("/api/logout", { method: "POST" }),
  config: () => request("/api/config"),

  spots: (params = {}) => {
    const qs = new URLSearchParams(
      Object.entries(params).filter(([, v]) => v !== "" && v != null)
    ).toString();
    return request("/api/spots" + (qs ? `?${qs}` : ""));
  },
  spot: (id) => request(`/api/spots/${id}`),
  stats: () => request("/api/spots/stats"),
  setFavorite: (id, favorited) =>
    request(`/api/spots/${id}/favorite`, { method: "PUT", body: { favorited } }),
  addVisit: (id, body) =>
    request(`/api/spots/${id}/visits`, { method: "POST", body }),
  deleteVisit: (vid) => request(`/api/visits/${vid}`, { method: "DELETE" }),

  zones: () => request("/api/zones"),
  suggest: (keywords, location, city) => {
    const qs = new URLSearchParams({ keywords });
    if (location) qs.set("location", location);
    if (city) qs.set("city", city);
    return request(`/api/places/suggest?${qs}`);
  },
  routes: () => request("/api/routes"),
  route: (id) => request(`/api/routes/${id}`),
  saveRoute: (body) => request("/api/routes", { method: "POST", body }),
  updateRoute: (id, body) => request(`/api/routes/${id}`, { method: "PUT", body }),
  deleteRoute: (id) => request(`/api/routes/${id}`, { method: "DELETE" }),

  createPlan: (body) => request("/api/plan", { method: "POST", body }),
  planJob: (id) => request(`/api/plan/${id}`),
  planLatest: () => request("/api/plan/latest"),
  planClear: () => request("/api/plan/latest", { method: "DELETE" }),
  driving: (origin, destination, waypoints, strategy) => {
    const qs = new URLSearchParams({ origin, destination });
    if (waypoints) qs.set("waypoints", waypoints);
    if (strategy != null) qs.set("strategy", strategy);
    return request(`/api/driving?${qs}`);
  },
};
