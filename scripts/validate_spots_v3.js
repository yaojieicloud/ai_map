const fs = require('fs');
const https = require('https');
const path = require('path');
// 高德 Web 服务 Key 从环境变量读取：AMAP_WEB_KEY=xxx node scripts/validate_spots_v3.js
// 数据源已从 index.html 迁移到 src/seed/spots.json，字段名 n→name, p→province
const KEY = process.env.AMAP_WEB_KEY || '';
if (!KEY) { console.error('缺少环境变量 AMAP_WEB_KEY'); process.exit(1); }
const SEED = path.join(__dirname, '..', 'src', 'seed', 'spots.json');
const SPOTS = JSON.parse(fs.readFileSync(SEED, 'utf8'));
const corr = require('./corrections.json');

function get(url){return new Promise((res,rej)=>{https.get(url,r=>{let d='';r.on('data',c=>d+=c);r.on('end',()=>{try{res(JSON.parse(d))}catch(e){rej(e)}})}).on('error',rej)})}
const enc=s=>encodeURIComponent(s);
function provOf(p){const n=p.pname||'';return n.includes('江苏')?'江苏':n.includes('浙江')?'浙江':n.includes('安徽')?'安徽':'';}
const POS=['风景名胜','湖泊','水系','河流','公园','自然地名','寺庙','古镇','文物','纪念','山','湿地','度假','生态','农家','茶园','竹海','岛'];

async function searchCity(keys,city){
  const url='https://restapi.amap.com/v3/place/text?key='+KEY+'&keywords='+enc(keys)+'&city='+enc(city)+'&offset=5&page=1';
  try{const j=await get(url); if(j.status==='1'&&j.pois) return j.pois;}catch(e){}
  return [];
}

(async()=>{
  const targets = corr.items.filter(x=>x.status==='province_mismatch');
  for(const t of targets){
    const s = SPOTS.find(x=>x.name===t.name);
    const parts=t.name.split('·'); const place=parts[parts.length-1]; const prefix=parts.length>1?parts[0]:'';
    let pois=[];
    if(prefix && prefix!=='太浦河') pois=await searchCity(place, prefix);
    if(!pois.length) pois=await searchCity(t.name.replace('·',''), prefix);
    // 在结果里优先选本省的
    let best = pois.find(p=>provOf(p)===s.province && p.type && POS.some(k=>p.type.includes(k)))
            || pois.find(p=>provOf(p)===s.province)
            || pois.find(p=>(p.cityname||'').includes(prefix)||(p.adname||'').includes(prefix));
    if(best){
      const ll=(best.location||'').split(','); const lng=+ll[0], lat=+ll[1];
      const suit = POS.some(k=>(best.type||'').includes(k))?'适合游玩':((best.type||'').includes('公司')||(best.type||'').includes('政府')?'疑似非游玩点':'中性/需人工确认');
      t.status='verified'; t.lat=+lat.toFixed(5); t.lng=+lng.toFixed(5);
      t.addr=best.address||''; t.amap_name=best.name; t.city=best.cityname||''; t.adname=best.adname||'';
      t.poi_type=best.type||''; t.suitability=suit;
      console.log('FIXED', t.name,'->',best.name,'('+best.cityname+best.adname+')');
    } else {
      t.status='keep_original'; t.note='城市检索无本省结果，保留原坐标，需人工确认';
      console.log('KEEP ', t.name,'(保留原坐标)');
    }
    await new Promise(r=>setTimeout(r,350));
  }
  const v=corr.items.filter(x=>x.status==='verified').length;
  const ko=corr.items.filter(x=>x.status==='keep_original').length;
  const nf=corr.items.filter(x=>x.status==='notfound').length;
  console.log('\n最终: 校验通过='+v+' 保留原坐标='+ko+' 未找到='+nf);
  fs.writeFileSync(path.join(__dirname, 'corrections.json'), JSON.stringify(corr,null,2));
})();
