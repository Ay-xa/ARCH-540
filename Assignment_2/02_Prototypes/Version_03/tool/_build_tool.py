# -*- coding: utf-8 -*-
"""Prototype 3 工具页（阶段 2：外壳 + 两条演示线）。

做什么：
  1. 外壳 index.html：取 ../ui_mock/index.html（界面样板）的初始化、入口选择、输入各页，
     把"工作区"换成真的演示画面（一个内嵌页面）。右上角切换中英文。
  2. 演示画面 demo_en.html / demo_zh.html：取 04_Presentation/Site_Demo/evolution_v4(.html|_zh.html) 的副本，
     只改四处：数据和图片的路径；按 ?line=A / ?line=B 只走一条线（A = 场地那 12 段，B = 展亭那一段）；
     ?start=段,句 从某一句接着播（切换语言时用）；把播放状态交给外壳（window.__evo）。

不改：ui_mock、evolution_v4 以及它上游的所有文件。它们变了以后重新运行这个脚本即可。
不做任何计算，不到 1 秒。
运行：C:/Users/Harri/miniconda3/python.exe -X utf8 _build_tool.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MOCK = os.path.join(HERE, '..', 'ui_mock', 'index.html')
DEMO = os.path.join(HERE, '..', '..', '..', '04_Presentation', 'Site_Demo')


def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


# ───────────── 演示画面的副本 ─────────────
LINE_JS = r"""const _lq = new URLSearchParams(location.search), _lb = CH.findIndex(x => x.t === 'c_b');
const LINE = _lq.get('line') === 'B' ? [_lb, CH.length - 1] : _lq.get('line') === 'A' ? [0, _lb - 1] : [0, CH.length - 1];   // 这一页只走哪几段
window.__evo = { CH, story, LINE, ended: false, go: (c, b) => { __evo.ended = false; storyGo(c, b); }, auto: v => { STORY.auto = v; const pb = document.querySelector('#nav [data-a=play]'); if (pb) pb.textContent = v ? T.ui_pause : T.ui_play; } };
{ const st = document.createElement('style'); st.textContent = CH.map((x, k) => k < LINE[0] || k > LINE[1] ? `#nav [data-k="${k}"]{display:none}` : '').join(''); document.head.appendChild(st); }
const storyNext = d => { let c = story.c, b = story.b + d; if (b >= CH[c].b.length) { if (c === LINE[1]) { __evo.ended = true; __evo.auto(false); return; } c++; b = 0; } else if (b < 0) { if (c === LINE[0]) return; c--; b = CH[c].b.length - 1; } __evo.ended = false; storyGo(c, b); };"""

MAN_JS = r"""
// ══ 阶段 3：自己操作（?mode=manual）══ 六步可以点、"下一步"按钮、采纳 / 不采纳、证据栏不清空
const MAN = { on: _lq.get('mode') === 'manual', key: '', declined: false, L: __ML__ };
const _mb = []; for (let c = LINE[0]; c <= LINE[1]; c++) CH[c].b.forEach((x, b) => _mb.push({ c, b, step: (x[3] || {}).step ?? CH[c].s, r: CH[c].r, ev: (x[3] || {}).ev || [] }));
const _mnext = document.createElement('button'); _mnext.id = 'mnext'; document.body.appendChild(_mnext); _mnext.addEventListener('click', () => storyNext(1));
{ const st = document.createElement('style'); st.textContent = '#chap{pointer-events:auto} #chap .s{cursor:pointer} #chap .s.na{opacity:.35;cursor:not-allowed} #chap .rd i{cursor:pointer;pointer-events:auto}'
  + ' #mnext{position:fixed;left:calc(50% + 300px);bottom:9px;z-index:6;font:600 12px var(--mono);letter-spacing:.06em;color:#0a0c26;background:#ff9fd6;border:1px solid #ff9fd6;padding:6px 14px;cursor:pointer;white-space:nowrap;box-shadow:0 0 14px rgba(255,159,214,.45)} #mnext.off{display:none}'
  + ' #adv .adopt [data-decline]{margin-left:6px;background:transparent;color:var(--ink);border:1px solid var(--line)} #adv .adopt .dn{display:block;margin-top:7px;color:var(--ink);line-height:1.45;white-space:normal} body.man #adv .adopt i.cur{display:none}'
  + ' #evb.keep{opacity:.72}'; document.head.appendChild(st); }
function manStep(step) { const r = CH[story.c].r, cand = _mb.filter(x => x.step === step); if (!cand.length) return;
  const cur = _mb.findIndex(x => x.c === story.c && x.b === story.b), t = cand.find(x => x.r === r) || cand.find(x => _mb.indexOf(x) > cur) || cand[cand.length - 1]; __evo.go(t.c, t.b); }
chapEl.addEventListener('click', e => { const sp = e.target.closest('.s'), rd = e.target.closest('.rd i');
  if (sp) { const st = STEPS.find(k => sp.classList.contains(k)); if (st) manStep(st); }
  else if (rd) { const n = [...rd.parentNode.querySelectorAll('i')].indexOf(rd) + 1, t = _mb.find(x => x.r === n); if (t) __evo.go(t.c, t.b); } });
advEl.addEventListener('click', e => { if (e.target.closest('[data-decline]')) { MAN.declined = true; manUI(); } });
function manUI() { const key = story.c + ',' + story.b; if (key !== MAN.key) { MAN.key = key; MAN.declined = false; }
  const man = !STORY.auto; document.body.classList.toggle('man', man);
  for (const sp of chapEl.querySelectorAll('.s')) { const st = STEPS.find(k => sp.classList.contains(k)); const na = !_mb.some(x => x.step === st); sp.classList.toggle('na', na); sp.title = na ? MAN.L.na : MAN.L.jump; }
  const last = story.c === LINE[1] && story.b === CH[story.c].b.length - 1, liveEnd = last && !!((CH[story.c].b[story.b][3] || {}).pv || {}).live;
  const nx = story.b + 1 < CH[story.c].b.length ? null : CH[story.c + 1];
  _mnext.className = man && !story.adopt && !liveEnd ? '' : 'off'; _mnext.textContent = last ? MAN.L.end : nx ? MAN.L.next + ' · ' + T[nx.t] + ' →' : MAN.L.next + ' →';
  const ad = advEl.querySelector('.adopt'); if (ad && man) { if (!ad.querySelector('[data-decline]')) ad.querySelector('button').insertAdjacentHTML('afterend', `<button data-decline="1">${MAN.L.no}</button>`);
    let dn = ad.querySelector('.dn'); if (MAN.declined && !dn) ad.insertAdjacentHTML('beforeend', `<span class="dn">${MAN.L.declined}</span>`); else if (!MAN.declined && dn) dn.remove(); }
  if (man && !evbEl.innerHTML) { const cur = _mb.findIndex(x => x.c === story.c && x.b === story.b), r = CH[story.c].r; let E = [];   // 这一句没有新证据：留着这一轮最近一次的证据
    for (let i = cur; i >= 0 && _mb[i].r === r; i--) if (_mb[i].ev.length) { E = _mb[i].ev.slice(0, 3); break; }
    if (E.length) { evbEl.innerHTML = `<h3><span>${T.ui_evb}</span><span class="n">${E.length}</span></h3>` + E.map(k => { const e = EVD[k]; return `<div class="e" style="animation:none;opacity:1"><span class="id">${e.id}</span><span class="tx">${e.tx}</span><span class="bs">${e.bs}</span></div>`; }).join('') + `<div class="src">${MAN.L.kept}</div>`; evbEl.classList.add('keep'); } }
  else if (evbEl.querySelector('.e[style*="animation-delay"]')) evbEl.classList.remove('keep'); }
__evo.manUI = manUI; { const a0 = __evo.auto; __evo.auto = v => { a0(v); manUI(); }; }
"""

ML = dict(
    en=dict(next='next', end='end of this demo', no="don't adopt", na='this demo has nothing at this step', jump='go to this step',
            declined='Not adopted: the space stays as it is. There is no pre-computed result for the path without this advice, so this round stops here. You can still adopt it, or go back to an earlier step.',
            kept='evidence shown earlier in this round'),
    zh=dict(next='下一步', end='这次演示到这里结束', no='不采纳', na='这次演示里没有这一步', jump='跳到这一步',
            declined='没有采纳：空间保持不变。已经算好的结果里没有“不采纳这条建议”之后的方案，所以这一轮停在这里。你仍然可以采纳，或者回到前面的步骤。',
            kept='这一轮前面出现过的证据'))

# ───────────── 阶段 4：入口 B 的"朝向"一步 ─────────────
# 数据原样读 01_Research/Pavilion_Check/data/pavilion_orient_search.json（2026-12-07 的朝向搜索：只算直射阳光的几何核对，
# 不是风或 PET 的模拟；按当时那一版展亭的空间划分算的）。这里不做任何计算，只把数字搬进页面。
ORI_SRC = os.path.join(HERE, '..', '..', '..', '01_Research', 'Pavilion_Check', 'data', 'pavilion_orient_search.json')
ORI_ZONES = ['Z_aerobics', 'Z_folkdance', 'Z_yoga', 'Z_read', 'Z_court']
ORI_L = dict(
    en=dict(say='<b>Orientation first, by sun alone.</b> Turn the pavilion: at this spot at most <b>{ub} %</b> of the 360 hours have direct sun. <b>{best}°</b> gives the most inside, but the orientations differ only a little.',
            h='Orientation · direct sun only', sub='share of the 360 winter midday hours with direct sun, roof closed', mean='inside, mean by area', now='{best}° · the placement used here (trial)',
            zone=dict(Z_aerobics='aerobics', Z_folkdance='folk dance', Z_yoga='yoga', Z_read='reading', Z_court='courtyard'),
            wall='wall on the upwind side', e='east wind', w='west wind', drag='drag the slider, or click a bar',
            note='Geometry check from 2026-12-07, not a wind or PET simulation. Computed for the spaces of the earlier v2 pavilion, not the v5 spaces. Glass taken as fully clear, trees not counted. The model turns for illustration only; wind lines and labels do not follow.'),
    zh=dict(say='<b>先看朝向，只看阳光。</b>把展亭转一圈：这个位置 360 个小时里最多 <b>{ub} %</b> 有直射阳光。转到 <b>{best}°</b> 时室内晒到的最多，但各个朝向差别不大。',
            h='朝向 · 只看直射阳光', sub='冬季中午 360 个小时里有直射阳光的比例，屋顶关着', mean='室内，按面积平均', now='{best}° · 这里采用的朝向（试放）',
            zone=dict(Z_aerobics='有氧', Z_folkdance='民间舞', Z_yoga='瑜伽', Z_read='阅读', Z_court='院子'),
            wall='上风一侧有墙', e='东风', w='西风', drag='拖动滑杆，或者点一个朝向的竖条',
            note='2026-12-07 的几何核对，不是风或 PET 的模拟。按较早的 v2 版展亭的空间划分算的，不是现在 v5 的空间。玻璃当作全透明，不计树。模型转动只是示意，风的线条和标注不会跟着转。'))

ORI_JS = r"""
// ══ 阶段 4：入口 B 先看朝向（只看阳光）══ 在展亭长出来之后插一句
const ORI = __ORI__;
{ const cb = CH.find(x => x.t === 'c_b'); cb.b.splice(1, 0, ['sim', 'p_orient', { hold: 7 }, { step: 'SIMULATE', pv: {}, orient: true }]); T.p_orient = ORI.L.say; }
"""

ORI_UI = r"""
// 朝向面板：十一个朝向各自的直射阳光比例；自己操作时可以拖，自动演示时自己转一遍
const _oel = document.createElement('div'); _oel.id = 'orient'; document.body.appendChild(_oel);
{ const st = document.createElement('style'); st.textContent = '#orient{position:fixed;left:16px;top:74px;width:400px;z-index:4;background:rgba(10,12,38,.88);border:1px solid var(--line);padding:12px 14px;font:11px var(--mono);color:var(--ink);opacity:0;pointer-events:none;transition:opacity .8s} #orient.on{opacity:1;pointer-events:auto}'
  + ' #orient h3{margin:0 0 2px;font-size:12px;color:#ffe066;letter-spacing:.08em;font-weight:600} #orient .sub{color:var(--dim);margin-bottom:8px;line-height:1.4}'
  + ' #orient .bars{display:flex;align-items:flex-end;gap:4px;height:92px;border-bottom:1px solid var(--line)} #orient .bars div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;cursor:pointer;height:100%} #orient .bars i{display:block;width:100%;background:rgba(255,224,102,.35)} #orient .bars div.sel i{background:#ffe066;box-shadow:0 0 10px rgba(255,224,102,.7)} #orient .bars div.best i{outline:1px solid #ff9fd6} #orient .bars span{font-size:9px;color:var(--dim);margin-bottom:2px} #orient .bars div.sel span{color:#fff}'
  + ' #orient .deg{display:flex;gap:4px;margin:3px 0 6px} #orient .deg span{flex:1;text-align:center;font-size:8.5px;color:var(--dim)} #orient .deg span.sel{color:#fff}'
  + ' #orient input{width:100%;accent-color:#ffe066} #orient .big{font-size:20px;color:#fff;font-weight:600;margin:6px 0 2px} #orient .big small{font-size:10.5px;color:var(--dim);font-weight:400;margin-left:8px} #orient .now{color:#ff9fd6}'
  + ' #orient table{width:100%;border-collapse:collapse;margin-top:6px} #orient td,#orient th{padding:2px 4px;text-align:right;border-top:1px solid var(--line);font-weight:400} #orient th{color:var(--dim);font-size:9.5px} #orient td:first-child,#orient th:first-child{text-align:left} #orient td.v{color:#ffe066}'
  + ' #orient .note{color:var(--dim);margin-top:8px;line-height:1.45;font-size:9.5px} #orient .hint{color:var(--dim);font-size:9.5px}'; document.head.appendChild(st); }
const OR = { i: ORI.sweep.findIndex(r => r.deg === ORI.best), on: false, cur: null };
function orDraw() { const S = ORI.sweep, L = ORI.L, mx = Math.max(...S.map(r => r.mean)), r = S[OR.i];
  _oel.innerHTML = `<h3>${L.h}</h3><div class="sub">${L.sub}</div><div class="bars">${S.map((q, k) => `<div data-k="${k}" class="${k === OR.i ? 'sel' : ''} ${q.deg === ORI.best ? 'best' : ''}"><span>${q.mean.toFixed(1)}</span><i style="height:${(q.mean / mx * 70).toFixed(0)}px"></i></div>`).join('')}</div>`
    + `<div class="deg">${S.map((q, k) => `<span class="${k === OR.i ? 'sel' : ''}">${q.deg}°</span>`).join('')}</div><input type="range" min="0" max="${S.length - 1}" step="1" value="${OR.i}" aria-label="${L.h}"><div class="hint">${L.drag}</div>`
    + `<div class="big">${r.deg}°<small>${L.mean} ${r.mean.toFixed(1)} %</small></div>${r.deg === ORI.best ? `<div class="now">${L.now}</div>` : ''}`
    + `<table><tr><th></th>${ORI.zones.map(z => `<th>${L.zone[z]}</th>`).join('')}</tr><tr><td>%</td>${ORI.zones.map(z => `<td class="v">${r.z[z][0].toFixed(1)}</td>`).join('')}</tr>`
    + `<tr><td>${L.wall} · ${L.e}</td>${ORI.zones.map(z => `<td>${r.z[z][1]} %</td>`).join('')}</tr><tr><td>${L.wall} · ${L.w}</td>${ORI.zones.map(z => `<td>${r.z[z][2]} %</td>`).join('')}</tr></table><div class="note">${L.note}</div>`; }
function orTurn(deg) { let P = null, d = null; try { P = PS.fr && PS.fr.contentWindow.__pv; d = PS.fr.contentDocument; } catch (e) {} if (!P || !P.pav) return;   // 模型绕自己的中心转（只是示意）
  const a = -(deg - ORI.best) * Math.PI / 180, p = V(PV.pc[0], PV.pc[1], 0), q = p.clone().applyAxisAngle(new THREE.Vector3(0, 1, 0), a); P.pav.rotation.y = a; P.pav.position.set(p.x - q.x, 0, p.z - q.z);
  if (!d.getElementById('evor')) { const st = d.createElement('style'); st.id = 'evor'; st.textContent = 'body.evor #tags,body.evor #leaders{opacity:0!important}'; d.head.appendChild(st); } d.body.classList.toggle('evor', deg !== ORI.best); }
function orSet(i) { OR.i = Math.max(0, Math.min(ORI.sweep.length - 1, i)); orDraw(); }
_oel.addEventListener('input', e => { if (e.target.type === 'range') { __evo.auto(false); orSet(+e.target.value); const el = _oel.querySelector('input'); if (el) el.focus(); } });
_oel.addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (b) { __evo.auto(false); orSet(+b.dataset.k); } });
setInterval(() => { const on = !!((CH[story.c].b[story.b][3] || {}).orient); if (on !== OR.on) { OR.on = on; _oel.className = on ? 'on' : ''; OR.i = ORI.sweep.findIndex(r => r.deg === ORI.best); if (on) orDraw(); }
  if (on && STORY.auto) { const n = ORI.sweep.length, k = story.t < 1.5 ? OR.i : story.t < 1.5 + n * 0.55 ? Math.min(n - 1, Math.floor((story.t - 1.5) / 0.55)) : ORI.sweep.findIndex(r => r.deg === ORI.best); if (k !== OR.i) orSet(k); }
  const want = on ? ORI.sweep[OR.i].deg : ORI.best; if (OR.cur === null) OR.cur = ORI.best; if (Math.abs(OR.cur - want) > 0.05 || on) { OR.cur += (want - OR.cur) * 0.25; if (Math.abs(OR.cur - want) < 0.05) OR.cur = want; orTurn(OR.cur); } }, 60);
"""


def ori_data(lang):
    import json
    d = json.load(open(ORI_SRC, encoding='utf-8'))
    L = dict(ORI_L[lang]); best = d['best_rotation_deg']
    L['say'] = L['say'].format(ub=round(d['upper_bound_pct']), best=best); L['now'] = L['now'].format(best=best)
    sweep = [dict(deg=r['rotation_deg'], mean=r['inside_mean_pct'],
                  z={z: [r['zones'][z]['sun_hours_pct_of_360'], r['zones'][z]['wall_upwind_pct_东风'], r['zones'][z]['wall_upwind_pct_西风']] for z in ORI_ZONES}) for r in d['rotation_sweep']]
    return json.dumps(dict(best=best, zones=ORI_ZONES, sweep=sweep, L=L), ensure_ascii=False)


def build_demo(src, out, lang):
    s = open(os.path.join(DEMO, src), encoding='utf-8').read()
    # 路径：副本放在 Version_03/tool/ 下
    s = rep(s, "fetch('../../02_Prototypes/Version_03/data/recount/emery_demo.json", "fetch('../data/recount/emery_demo.json")
    s = rep(s, "fetch('../Neon_Prototype/data/emery.json", "fetch('../../../04_Presentation/Neon_Prototype/data/emery.json")
    s = rep(s, "fetch('../Neon_Prototype/data/emery_people_day.json", "fetch('../../../04_Presentation/Neon_Prototype/data/emery_people_day.json")
    s = s.replace("../Neon_Pavilion/preview_pavilion_v5_closed.png", "../../../04_Presentation/Neon_Pavilion/preview_pavilion_v5_closed.png")
    s = rep(s, "'evolution_v4_pavilion.html?model=v5", "'../../../04_Presentation/Site_Demo/evolution_v4_pavilion.html?model=v5")
    # 只走一条线
    old = "const storyNext = d => { let c = story.c, b = story.b + d; if (b >= CH[c].b.length) { if (c === CH.length - 1) return goNext(); c++; b = 0; } else if (b < 0) { c = (c - 1 + CH.length) % CH.length; b = CH[c].b.length - 1; } storyGo(c, b); };"
    import json
    s = rep(s, old, ORI_JS.replace('__ORI__', ori_data(lang)) + LINE_JS + MAN_JS.replace('__ML__', json.dumps(ML[lang], ensure_ascii=False)) + ORI_UI)
    s = rep(s, "editGo(c, b); pvGo(c, b); kwGo(c, b);\n  document.body.classList.toggle('entryB', !!ch.own);", "editGo(c, b); pvGo(c, b); kwGo(c, b); queueMicrotask(() => window.__evo && __evo.manUI && __evo.manUI());\n  document.body.classList.toggle('entryB', !!ch.own);")
    s = rep(s, "el.classList.toggle('go', r < 3.4); if (r < 1.3 && !story.adopted) doAdopt();", "el.classList.toggle('go', STORY.auto && r < 3.4); if (STORY.auto && r < 1.3 && !story.adopted) doAdopt();")
    old = "STORY.auto = !still; storyGo(0, 0);"
    assert s.index(LINE_JS[:40]) < s.index(old)
    assert s.index('const CH = [') < s.index('const ORI = ') and s.index('PS = {') < s.index('const ORI = ')
    s = rep(s, old, "STORY.auto = !still && !MAN.on; storyGo(LINE[0], 0);\n{ const q0 = new URLSearchParams(location.search); if (q0.has('start')) { const [c, b] = q0.get('start').split(',').map(Number); if (c >= LINE[0] && c <= LINE[1]) storyGo(c, b || 0); } }")
    open(os.path.join(HERE, out), 'w', encoding='utf-8', newline='\n').write(s)
    print('已写', out, len(s))


# ───────────── 外壳 ─────────────
SHELL_CSS = """
/* 阶段 2：工作区是真的演示画面 */
#demo{position:fixed;left:0;right:0;top:44px;bottom:26px;width:100%;height:calc(100% - 70px);border:0;display:none;z-index:5;background:var(--bg)}
#demo.on{display:block}
#wsbar{position:fixed;right:0;bottom:0;height:26px;padding:0 12px;box-shadow:-16px 0 12px var(--bg);z-index:6;display:none;gap:6px;align-items:center;background:var(--bg)}
#wsbar button{font-size:10.5px;padding:1px 9px}
#wsend .go{background:var(--enc);color:#0a0c26;border-color:var(--enc)}
#wsbar.on{display:flex}
#wsend{position:fixed;left:50%;top:96px;transform:translateX(-50%);z-index:7;display:none;background:rgba(10,12,38,.94);border:1px solid var(--enc);padding:16px 20px;max-width:560px;text-align:center;box-shadow:0 0 22px rgba(255,159,214,.25)}
#wsend.on{display:block}
#wsnote{position:fixed;left:16px;bottom:38px;z-index:7;display:none;max-width:430px;background:rgba(10,12,38,.94);border:1px solid var(--line);padding:11px 13px;line-height:1.5;color:var(--ink)}
#wsnote.on{display:block}
#wsnote b{color:#fff}
#wsnote button{margin-top:8px;font-size:10.5px;padding:1px 9px}
#wsend h3{margin:0 0 6px;font-size:14px;color:#fff;font-weight:600}
#wsend p{margin:0 0 12px;color:var(--dim)}
#wsend .row{display:flex;gap:8px;justify-content:center;flex-wrap:wrap}
"""

SHELL_JS = r"""
/* ============ 阶段 2：工作区 = 演示画面 ============ */
var DEMO={key:"",el:null};
function demoWin(){try{return DEMO.el&&DEMO.el.contentWindow&&DEMO.el.contentWindow.__evo?DEMO.el.contentWindow:null}catch(e){return null}}
function demoSync(){
  var f=document.getElementById("demo"),bar=document.getElementById("wsbar"),end=document.getElementById("wsend");
  DEMO.el=f;
  if(S.screen!=="w"||!S.entry){f.className="";bar.className="";end.className="";document.getElementById("wsnote").className="";DEMO.noteKey="";if(DEMO.key){var w0=demoWin();if(w0)w0.__evo.auto(false)}return}
  var key=S.entry+"|"+S.lang;
  if(key!==DEMO.key){
    var start="",w=demoWin();
    if(w&&DEMO.key.charAt(0)===S.entry){start="&start="+w.__evo.story.c+","+w.__evo.story.b}   /* 只换语言：从同一句接着播 */
    DEMO.key=key;f.src="demo_"+S.lang+".html?line="+S.entry+"&mode="+(S.auto?"auto":"manual")+start;
  }else{var w1=demoWin();if(w1&&!w1.__evo.ended&&DEMO.paused&&S.auto){w1.__evo.auto(true)}}
  DEMO.paused=false;f.className="on";bar.className="on";demoNote();
  bar.innerHTML='<span class="seg"><button aria-pressed="'+!S.auto+'" onclick="demoMode(false)">'+T("operate it yourself","自己操作")+'</button><button aria-pressed="'+!!S.auto+'" onclick="demoMode(true)">'+T("auto demo","自动演示")+'</button></span>'+'<button onclick="demoAgain()">'+T("restart this demo","从头再看")+'</button>'+
    '<button onclick="go(\'s1\')">'+T("change entry","换一个入口")+'</button>';
  end.innerHTML='<h3>'+T("Entry A demo ends here","入口 A 的演示到这里")+'</h3><p>'+T("From here the designer takes over. Entry B starts from a building that already has a form.","从这里开始由设计师接手。入口 B 从一座已经有形式的建筑出发。")+'</p>'+
    '<div class="row"><button class="go" onclick="act(\'entry\',\'B\')">'+T("Go to Entry B →","去入口 B →")+'</button><button onclick="demoAgain()">'+T("watch again","再看一遍")+'</button><button onclick="go(\'s1\')">'+T("back to entries","回到入口选择")+'</button></div>';
}
function demoNote(){var n=document.getElementById("wsnote"),B=S.entry==="B",k=S.entry+"|"+S.lang+"|"+JSON.stringify(S.sel)+S.custom.length;
  if(S.screen!=="w"){n.className="";return}if(DEMO.noteKey===k)return;DEMO.noteKey=k;
  var used=B?["yoga","aero","mkt","sit"]:["sit","mkt","yoga","aero"],nm=function(a){return a.en?T(a.en,a.zh):esc(a.name)};
  var inDemo=ACT.filter(function(a){return used.indexOf(a.id)>=0}),sel=ACT.filter(function(a){return S.sel[a.id]});
  var off=inDemo.filter(function(a){return !S.sel[a.id]}),extra=sel.filter(function(a){return used.indexOf(a.id)<0}).concat(S.custom.filter(function(c){return S.sel[c.id]}));
  n.innerHTML='<b>'+T("Demo Mode · what this demo shows","演示模式 · 这次演示的内容")+'</b><br>'+inDemo.map(nm).join(" · ")+
    (off.length?'<br>'+T("You left out: ","你没有选的：")+off.map(nm).join(" · ")+T(". They still appear: the demo is a fixed, pre-computed case.","。它们仍然会出现：演示是一个固定的、算好的案例。"):"")+
    (extra.length?'<br>'+T("You also chose: ","你另外选的：")+extra.map(nm).join(" · ")+(B&&extra.every(function(a){return a.resB})?T(". Their hours are computed and show in the pavilion table at the last step, but the AI advice in this demo did not read them.","。它们的小时数算过，在最后一步的展亭表格里能看到；但这次演示里 AI 的建议没有读它们。"):T(". They are not in this demo. Bringing them in needs Full Mode.","。这次演示里没有它们；把它们放进来需要完整功能模式。")):"")+
    '<br><button onclick="document.getElementById(\'wsnote\').className=\'\'">'+T("got it","知道了")+'</button>';n.className="on"}
function demoMode(a){S.auto=a;var w=demoWin();if(w)w.__evo.auto(a);render()}
function demoAgain(){var w=demoWin();if(w){w.__evo.go(w.__evo.LINE[0],0);w.__evo.auto(!!S.auto)}document.getElementById("wsend").className=""}
setInterval(function(){var w=demoWin(),end=document.getElementById("wsend");if(!end)return;
  if(S.screen==="w"&&w&&w.__evo.ended&&S.entry==="A")end.className="on";else end.className=""},400);
"""

# ───────────── 阶段 5：输入页用真的数据 ─────────────
# 活动库、每个活动在展亭各空间里合适的小时：原样读 data/recount/pavilion_v5_pet.json（12 个活动）。
# 展亭里认出来的空间和构件：原样读 01_Research/Pavilion_Check/v2_emery/canadian_pavilion_v5.json。
# 这里不做计算。活动的中文名是 Claude 译的（待用户确认）。
PV_PET = os.path.join(HERE, '..', 'data', 'recount', 'pavilion_v5_pet.json')
PV_MODEL = os.path.join(HERE, '..', '..', '..', '01_Research', 'Pavilion_Check', 'v2_emery', 'canadian_pavilion_v5.json')
ACT_ID = dict(sit_read='sit', taichi='mkt', pingpong='yoga', aerobics='aero')      # 沿用样板里这四个的 id
ACT_EMERY = {'sit_read', 'taichi', 'pingpong', 'aerobics'}                        # 在 Emery Barnes Park 有结果的四个
ACT_ZH = dict(sit_read='坐着阅读', sit_talk='坐着聊天', stand_talk='站着聊天', stall='站着做轻活（摊位）', walk_slow='慢走', taichi='逛市集 / 站着做手工',
              walk_mod='中速走', pingpong='力量瑜伽', aerobics='低强度有氧操', folk_dance='民间舞', badminton='羽毛球（休闲）', basketball='篮球（比赛）')
SP3 = ['R03-R04', 'R05-R06', 'R07-R08']


def shell_data():
    import json
    d = json.load(open(PV_PET, encoding='utf-8')); m = json.load(open(PV_MODEL, encoding='utf-8'))
    acts = []
    for k, a in d['activities'].items():
        rk = a['range_kind']; kind = 'lit' if rk.startswith('literature') else 'asm' if rk.startswith('assumed') else 'usr'
        fit = {sp: [a['spaces'][sp]['all_hours']['open_air']['fit_pct'], a['spaces'][sp]['all_hours']['closed_closed']['fit_pct']] for sp in SP3}
        acts.append(dict(id=ACT_ID.get(k, k), en=a['label'], zh=ACT_ZH[k], met='%.1f' % a['met'], clo='%.2f' % a['clo'], pet='%d–%d' % tuple(a['range']), rk=kind,
                         resA=k in ACT_EMERY, resB=True, unc=k == 'sit_read', fit=fit))
    zl = {tuple(z['roof_panels']): z for z in m['program_zones'] if 'roof_panels' in z}
    def zone(sp):
        z = zl[tuple(sp.split('-'))]; return [z['label_en'], z['label_zh']]
    spaces = [dict(id=sp, n=zone(sp)) for sp in SP3]
    rec = [dict(id='z%d' % i, g=['Space', '空间'], n=[z['label_en'], z['label_zh']], s='q' if 'not computed' in z.get('type', '') else 'ok') for i, z in enumerate(m['program_zones'])]
    nb, nf, nr = len(m['enclosures']['fixed_brick_walls']), len(m['enclosures']['editable_facades']), len(m['roof_system']['panels'])
    mv, ow = m['movable_roof']['panels'], m['openable_walls']['walls']
    fmode = [f['mode'] for f in m['enclosures']['editable_facades']]; fm = (fmode.count('glass'), fmode.count('wood_glass'), fmode.count('open'))
    assert sum(fm) == nf
    rec += [dict(id='wl', g=['Walls', '墙'], n=['Brick walls · %d' % nb, '砖墙 · %d 面' % nb], s='ok'),
            dict(id='fc', g=['Walls', '墙'], n=['Facades · %d glass · %d timber and glass · %d left open' % fm, '立面 · 玻璃 %d 面 · 木板加玻璃 %d 面 · 敞开不设墙 %d 处' % fm], s='ok'),
            dict(id='rf', g=['Roofs', '屋顶'], n=['Roof panels · %d · movable: %s' % (nr, ', '.join(mv)), '屋顶片 · %d 片 · 可动的：%s' % (nr, '、'.join(mv))], s='ok'),
            dict(id='op', g=['Openings', '开口'], n=['Openable outer glass · %s' % ', '.join(ow), '可开的外墙玻璃 · %s' % '、'.join(ow)], s='ok')]
    return json.dumps(acts, ensure_ascii=False), json.dumps(spaces, ensure_ascii=False), json.dumps(rec, ensure_ascii=False), d['hours']['total']


def patch_inputs(s):
    import re
    acts, spaces, rec, hrs = shell_data()
    i = s.index('var ACT=['); j = s.index('var STEPS=[')
    s = s[:i] + 'var ACT=' + acts + ';\nvar RK={lit:["range: literature","范围：文献"],usr:["range: set by the designer","范围：设计师估算"],asm:["range: assumed","范围：假定"]};\n' + s[j:]
    i = s.index('var REC=['); j = s.index('/* ============ 动作 ============ */')
    s = s[:i] + 'var REC=' + rec + ';\nvar SPACES=' + spaces + ';\n\n' + s[j:]
    # 活动库：按入口决定哪些"有结果"；其余是真的活动，但标"需要完整功能模式"
    s = rep(s, "  var lib=ACT.map(function(a){var on=!!S.sel[a.id];\n",
            "  var lib=ACT.map(function(a){var on=!!S.sel[a.id];\n    if(!(isB?a.resB:a.resA))return '<div class=\"act need\"><i class=\"box\" style=\"border-style:dashed\"></i><span class=\"nm\">'+T(a.en,a.zh)+'</span>'+needFull()+'<span class=\"sub\">'+a.met+' met · '+a.clo+' clo · PET '+a.pet+' °C <span class=\"tag\">'+T(RK[a.rk][0],RK[a.rk][1])+'</span></span></div>';\n")
    s = rep(s, "'<span class=\"sub\">'+a.met+' met · PET <b>'+a.pet+' °C</b>'+", "'<span class=\"sub\">'+a.met+' met · '+a.clo+' clo · PET <b>'+a.pet+' °C</b> <span class=\"tag\">'+T(RK[a.rk][0],RK[a.rk][1])+'</span>'+")
    a0 = s.index("   [1,2,3].map(function(){return '<div class=\"act need\">"); a1 = s.index("   S.custom.map(function(c){var on=!!S.sel[c.id];")
    s = s[:a0] + s[a1:]
    s = rep(s, "var chosen=ACT.filter(function(a){return S.sel[a.id]}),", "var chosen=ACT.filter(function(a){return S.sel[a.id]&&(isB?a.resB:a.resA)}),")
    # 入口 B：活动放在哪个空间 → 直接读已算好的结果
    old = "SPACES.map(function(s){return '<option'+(v===s?\" selected\":\"\")+'>'+s+'</option>'}).join(\"\")+'</select></div>'"
    new = ("SPACES.map(function(s){return '<option value=\"'+s.id+'\"'+(v===s.id?\" selected\":\"\")+'>'+T(s.n[0],s.n[1])+'</option>'}).join(\"\")+'</select></div>'+"
           "(a.fit?(function(){var k=v,best=null;if(!k){SPACES.forEach(function(s){if(!best||a.fit[s.id][1]>a.fit[best][1])best=s.id});k=best}"
           "return '<p class=\"hint\" style=\"margin:-2px 0 9px\">'+(v?\"\":T(\"highest in the data: \",\"数据里最高的：\")+k.replace(\"-\",\"–\")+\" · \")+T(\"suitable hours \",\"合适的小时 \")+'<b style=\"color:var(--sun,#ffe066)\">'+a.fit[k][1].toFixed(0)+' %</b>'+T(\" (roof and glass closed) · open air at the same spot \",\"（屋顶关、玻璃关）· 同一位置露天 \")+a.fit[k][0].toFixed(0)+' %</p>'})():'<p class=\"hint\" style=\"margin:-2px 0 9px\">'+T(\"no result: needs Full Mode\",\"没有结果：需要完整功能模式\")+'</p>')")
    s = rep(s, old, new)
    s = rep(s, 'T("Tie an activity to a space, or leave it for the tool to find the best match.","可以把活动固定在某个空间，也可以留给工具去找最合适的。")',
            'T("Tie an activity to a space, or leave it open. Figures: share of the %d winter midday hours, 2D estimate near walls (direction and upper bound only). \\"Highest in the data\\" is a plain look-up per activity, not AI advice.","可以把活动固定在某个空间，也可以不填。数字：冬季中午 %d 个小时里的比例，墙附近是二维估算（只能读方向和上限）。“数据里最高的”只是按活动查表，不是 AI 的建议。")' % (hrs, hrs))
    # B1：认出来的东西来自展亭的模型文件
    s = rep(s, 'T("Rows are generic examples.","这些行是通用的示例。")', 'T("Read from the pavilion model file (v5). Spaces marked \\"please check\\" are not computed.","读自展亭的模型文件（v5）。标“请确认”的空间没有算。")')
    # 预览图：入口 B 用 Rhino 里 v5 模型的截图（2026-12-14 重新截，不带标签，屋顶和玻璃是关着的状态，存在 tool/pavilion_v5_rhino_preview.png）；入口 A 用工具自己画的场地（演示第一幕的截图，存在 tool/site_preview_emery.jpg）
    s = rep(s, '<div class="ph" style="height:230px">\'+T("Pavilion · placeholder","展亭 · 占位")+\'</div>',
            '<div style="height:300px;border:1px solid var(--line);background:#8d958a url(pavilion_v5_rhino_preview.png) center/cover"></div><p class="hint" style="margin-top:6px">\'+T("Preview of the Rhino model (pavilion v5, in the park).","Rhino 模型的预览（展亭 v5，放在公园里）。")+\'</p>')
    s = rep(s, '<div class="ph" style="height:230px">\'+T("site view · placeholder","场地视图 · 占位")+\'</div>',
            '<div style="height:230px;border:1px solid var(--line);background:#0a0c26 url(site_preview_emery.jpg) center/cover"></div><p class="hint" style="margin:6px 0 8px">\'+T("Emery Barnes Park as the tool draws it: the park, its trees, the streets and the buildings around it.","工具画出来的 Emery Barnes Park：公园、树、街道和周围的建筑。")+\'</p>')
    s = rep(s, 'T("please check: indoor or semi-outdoor?","请确认：室内还是半室外？")', 'T("please check: assumed conditioned, not computed","请确认：假定有空调供暖，没有算")')
    return s


def entry_art(s):
    """入口选择页两张卡片的图样：读 tool/entry_a.svg、entry_b.svg（2026-12-14 重画），整段换掉样板里的简图。"""
    import re
    for key, fn in (('svgA', 'entry_a.svg'), ('svgB', 'entry_b.svg')):
        p = os.path.join(HERE, fn)
        if not os.path.exists(p):
            print('没有', fn, '，沿用样板里的简图'); continue
        svg = re.sub(r'\s*\n\s*', ' ', open(p, encoding='utf-8').read().strip())
        assert "'" not in svg and '\\' not in svg and svg.startswith('<svg') and svg.endswith('</svg>'), fn
        m = re.search(r"  var %s='<svg.*?</svg>';" % key, s)
        assert m, key
        s = s[:m.start()] + "  var %s='%s';" % (key, svg) + s[m.end():]
    return s


def build_shell():
    s = open(MOCK, encoding='utf-8').read()
    s = patch_inputs(s)
    s = rep(s, "<title>Just Enough — Prototype 3 · UI mock</title>", "<title>Just Enough — Prototype 3</title>")
    i = s.index("  只是给设计师看和提意见用的样板"); j = s.index("  依据：", i)
    s = s[:i] + "  Demo Mode：结果是事先算好的，页面里不做计算；Full Mode 还没有做（见 ../FULL_MODE_HANDOFF.md）。\n" + s[j:]
    s = rep(s, "Just Enough — Prototype 3 · 界面外壳的静态样板（UI mock）· 2026-12-14", "Just Enough — Prototype 3 · 由 _build_tool.py 生成（外壳来自 ui_mock，演示来自 evolution_v4）· 2026-12-14")
    s = rep(s, 'T("How to install and connect a CFD program: guide to come.","怎样安装和连接 CFD 软件：说明以后补上。")',
            'T("Full Mode is not built yet. What it needs and where to start: ","完整功能模式还没有做。它需要什么、从哪里开始：")+\'<a href="../FULL_MODE_HANDOFF.md" target="_blank" style="color:inherit;text-decoration:underline">FULL_MODE_HANDOFF.md</a>\'')
    s = rep(s, "</style>", SHELL_CSS + ".entry svg{height:150px}\n.entry{min-height:360px}\n</style>")
    s = entry_art(s)      # 图样里自带 <style>，所以放在所有改 </style> 的步骤之后
    s = rep(s, '<div id="app"></div>', '<div id="app"></div>\n<iframe id="demo" title="demo"></iframe>\n<div id="wsbar"></div>\n<div id="wsend"></div>\n<div id="wsnote"></div>')
    # 工作区不再画样板，换成空白（演示画面盖在上面）
    s = rep(s, 'S.screen==="b2"?program(true):ws();', 'S.screen==="b2"?program(true):"";')
    s = rep(s, 'if(keepFocus){var el=document.getElementById(keepFocus);if(el)el.focus()}\n}', 'if(keepFocus){var el=document.getElementById(keepFocus);if(el)el.focus()}\n  demoSync();\n}')
    # 离开工作区时暂停演示，回来时接着播
    s = rep(s, 'function go(s){stopPlay();S.screen=s;', 'function go(s){stopPlay();if(S.screen==="w"&&s!=="w")DEMO.paused=true;S.screen=s;')
    s = rep(s, "/* ============ S0 ============ */", SHELL_JS + "\n/* ============ S0 ============ */")
    s = rep(s, 'T("UI mock · figures are placeholders","界面样板 · 数字是占位")', 'T("Prototype 3","Prototype 3")')
    s = rep(s, 'T("Just Enough — Prototype 3 · UI mock","Just Enough — Prototype 3 · 界面样板")', 'T("Just Enough — Prototype 3","Just Enough — Prototype 3")')
    open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8', newline='\n').write(s)
    print('已写 index.html', len(s))


if __name__ == '__main__':
    build_demo('evolution_v4.html', 'demo_en.html', 'en')
    build_demo('evolution_v4_zh.html', 'demo_zh.html', 'zh')
    build_shell()
