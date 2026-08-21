/**
 * 高德导航深链（官方参数名，2026-08 修正）。
 *  - 手机走 amapuri://route/plan 深链，支持「起点 + 终点 + 途经点(≤16)」。
 *    途经点官方参数：vian(数量) / vialons / vialats / vianames，多个值用「|」分隔。
 *  - 出行方式用 t=0（驾车）而非 t=11（摩托车）：高德 App 摩托车模式途经点支持极少
 *    （实测仅约 2 个），传多钉点会被丢弃导致路线失控/走高速；驾车模式稳定支持 16 个。
 *    用户进入高德后可手动切摩托车模式（App 会按车辆信息重算）。
 *  - m=3（不走高速）：外牌摩旅全程不上高速（Android 生效；iOS 新版以用户本地偏好为准）。
 *  - 桌面浏览器高德 Web 版(uri.amap.com/navigation)只支持起点+终点。
 */
export function amapNavUrl(origin, destination, waypoints = []) {
  const isMobile = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
  const wps = (waypoints || [])
    .filter((w) => w && w.lng != null && w.lat != null)
    .slice(0, 16);

  if (isMobile) {
    const q = new URLSearchParams();
    q.set("sourceApplication", "moto-map");
    q.set("dev", "0");
    q.set("t", "0");  // 驾车（途经点支持稳定）；进 App 后可手动切摩托车
    q.set("m", "3");  // 不走高速
    if (origin) {
      q.set("slat", String(origin.lat));
      q.set("slon", String(origin.lng));
      q.set("sname", origin.name || "起点");
    }
    q.set("dlat", String(destination?.lat ?? ""));
    q.set("dlon", String(destination?.lng ?? ""));
    q.set("dname", destination?.name || "终点");
    if (wps.length) {
      q.set("vian", String(wps.length));
      q.set("vialons", wps.map((w) => Number(w.lng).toFixed(6)).join("|"));
      q.set("vialats", wps.map((w) => Number(w.lat).toFixed(6)).join("|"));
      q.set("vianames", wps.map((w) => w.name || "途经点").join("|"));
    }
    return "amapuri://route/plan/?" + q.toString();
  }

  // 桌面：uri.amap.com/navigation，仅支持起终点
  const from = origin
    ? `${Number(origin.lng).toFixed(6)},${Number(origin.lat).toFixed(6)},${encodeURIComponent(origin.name || "起点")}`
    : "";
  const to = destination
    ? `${Number(destination.lng).toFixed(6)},${Number(destination.lat).toFixed(6)},${encodeURIComponent(destination.name || "终点")}`
    : "";
  const q = new URLSearchParams({
    from,
    to,
    mode: "car",
    policy: "1",
    src: "moto-map",
    coordinate: "gaode",
    callnative: "0",
  });
  return "https://uri.amap.com/navigation?" + q.toString();
}

export function openAmapNav(origin, destination, waypoints = []) {
  window.location.href = amapNavUrl(origin, destination, waypoints);
}

/**
 * 把「起点→途经点(可 >16)→终点」切成多段，每段最多 maxWp 个途经点，
 * 段与段首尾衔接（上一段终点 = 下一段起点），用于高德深链（途经点 ≤16 上限）。
 * 返回 [{origin, destination, waypoints}]，单段时长度为 1。
 * 衔接处的加密钉点（只有坐标无名字）自动补名「途经点N」，否则高德显示不出名称。
 */
export function splitNav(origin, destination, waypoints = [], maxWp = 16) {
  const wps = (waypoints || []).map((w, i) =>
    w && !w.name ? { ...w, name: `途经点${i + 1}` } : w
  );
  if (wps.length <= maxWp) {
    return [{ origin, destination, waypoints: wps }];
  }
  const segs = [];
  for (let i = 0; i < wps.length; i += maxWp) {
    const chunk = wps.slice(i, i + maxWp);
    const segOrigin = i === 0 ? origin : wps[i - 1];
    const segDest = i + maxWp >= wps.length ? destination : wps[i + maxWp];
    segs.push({ origin: segOrigin, destination: segDest, waypoints: chunk });
  }
  return segs;
}
