/**
 * 高德导航深链（与 Node 版 amapNavUrl 等价）。
 * 手机走 amapuri:// scheme，用 vian/vialons/vialats/vianames 携带途经点（≤16）；
 * PC 退回 uri.amap.com Web 方案（仅支持起终点）。
 */
export function amapNavUrl(origin, destination, waypoints = []) {
  const isMobile = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
  const fmt = (p) => p.lng.toFixed(6) + "," + p.lat.toFixed(6);

  if (!isMobile) {
    const q = new URLSearchParams({
      sname: origin?.name || "起点",
      slat: origin?.lat ?? "",
      slon: origin?.lng ?? "",
      dname: destination?.name || "终点",
      dlat: destination?.lat ?? "",
      dlon: destination?.lng ?? "",
      t: "0", // 驾车
      m: "3", // 导航模式
    });
    return "https://uri.amap.com/navigation?" + q.toString();
  }

  const wps = (waypoints || []).slice(0, 16);
  const q = new URLSearchParams();
  q.set("dlat", destination?.lat ?? "");
  q.set("dlon", destination?.lng ?? "");
  q.set("dname", destination?.name || "终点");
  q.set("dev", "0");
  q.set("t", "0");
  if (origin) {
    q.set("slat", origin.lat);
    q.set("slon", origin.lng);
    q.set("sname", origin.name || "起点");
  }
  if (wps.length) {
    q.set("vian", String(wps.length));
    q.set("vialons", wps.map((w) => w.lng.toFixed(6)).join("|"));
    q.set("vialats", wps.map((w) => w.lat.toFixed(6)).join("|"));
    q.set("vianames", wps.map((w) => w.name || "途经点").join("|"));
  }
  return "amapuri://route/plan/?" + q.toString();
}

export function openAmapNav(origin, destination, waypoints = []) {
  window.location.href = amapNavUrl(origin, destination, waypoints);
}

/**
 * 把「起点→途经点(可 >16)→终点」切成多段，每段最多 maxWp 个途经点，
 * 段与段首尾衔接（上一段终点 = 下一段起点），用于高德深链（vian ≤16 上限）。
 * 返回 [{origin, destination, waypoints}]，单段时长度为 1。
 */
export function splitNav(origin, destination, waypoints = [], maxWp = 16) {
  const wps = waypoints || [];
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
