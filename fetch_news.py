<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>小汤上岸台 · 政治理论</title>
<style>
  :root{
    --cream:#F8F4E6; --card:#FFFDF6; --ink:#3E3A33; --ink2:#6B6355;
    --line:#EDE4CE; --sky:#8FD3F4; --mint:#A8E6CF; --mint-deep:#5DC49B;
    --coral:#F29B94; --sun:#F7D794;
    --r-lg:26px; --r-md:18px; --r-sm:14px;
  }
  *{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
  html,body{margin:0;padding:0}
  body{
    font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
    background:
      radial-gradient(circle at 12% 8%, #FDEFD8 0%, transparent 42%),
      radial-gradient(circle at 88% 4%, #E6F6EE 0%, transparent 38%),
      var(--cream);
    color:var(--ink); min-height:100vh; letter-spacing:.01em;
  }
  .wrap{max-width:880px;margin:0 auto;padding:18px 16px 60px}

  .hero{
    background:linear-gradient(135deg,#FDF3D6,#FCE7C8);
    border-radius:var(--r-lg);padding:18px 20px;margin-bottom:14px;
    box-shadow:0 6px 20px rgba(190,160,90,.10);position:relative;overflow:hidden;
  }
  .hero h1{margin:0 0 4px;font-size:22px;letter-spacing:.02em}
  .hero p{margin:0;font-size:13px;color:var(--ink2);line-height:1.7}
  .hero .bunny{position:absolute;right:16px;top:14px;font-size:30px;opacity:.85}

  .tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}
  .tab{
    border:none;border-radius:999px;padding:9px 15px;font-size:14px;cursor:pointer;
    background:#FFFDF6;color:var(--ink2);border:1px solid var(--line);
    transition:.18s;
  }
  .tab.on{
    background:linear-gradient(135deg,#CFEAFB,#C7F0DF);
    color:#25585C;font-weight:600;border-color:transparent;
    box-shadow:0 3px 12px rgba(120,190,180,.22);
  }

  .status{
    display:flex;align-items:center;gap:8px;flex-wrap:wrap;
    font-size:12.5px;color:var(--ink2);margin:0 0 12px;padding:0 4px;
  }
  .dot{width:7px;height:7px;border-radius:50%;background:var(--mint-deep);flex:0 0 auto}
  .dot.warn{background:var(--coral)}
  .dot.load{background:var(--sun)}

  .card{
    background:var(--card);border-radius:var(--r-lg);padding:18px 18px 8px;
    box-shadow:0 4px 18px rgba(180,160,110,.09);margin-bottom:14px;
  }
  .card-h{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:10px}
  .card-h h2{margin:0;font-size:16px}

  .bar{height:9px;border-radius:999px;background:#F1EEE0;overflow:hidden;margin:8px 0 4px}
  .bar i{display:block;height:100%;width:0;border-radius:999px;
    background:linear-gradient(90deg,#B8E0F6,#A8E6CF);transition:width .35s ease}

  .quiz{
    padding:14px 4px;border-bottom:1px dashed var(--line);
  }
  .quiz:last-child{border-bottom:none}
  .q{font-size:15px;line-height:1.85;margin-bottom:9px}
  .q b{color:var(--coral)}
  .ansbox{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
  input.fill{
    flex:1 1 160px;min-width:120px;border:1px solid var(--line);background:#FFFEF9;
    border-radius:999px;padding:9px 14px;font-size:15px;color:var(--ink);outline:none;
  }
  input.fill:focus{border-color:#BFE4F2;box-shadow:0 0 0 3px rgba(143,211,244,.22)}
  input.fill.ok{border-color:var(--mint-deep);background:#F2FBF6}
  .btn{
    border:none;border-radius:999px;padding:8px 14px;font-size:13px;cursor:pointer;
    background:#F6F1E1;color:var(--ink2);border:1px solid var(--line);
  }
  .btn:active{transform:scale(.97)}
  .btn.sm{padding:6px 12px;font-size:12.5px}
  .btn.primary{background:linear-gradient(135deg,#CFEAFB,#C7F0DF);color:#25585C;border-color:transparent;font-weight:600}
  .meta{font-size:12px;color:#9A917F;margin-top:8px;display:flex;gap:10px;flex-wrap:wrap;align-items:center}
  .meta a{color:#4E9C8C;text-decoration:none}
  .tip{font-size:12.5px;color:var(--ink2);line-height:1.8;margin:0 0 6px}
  .pct{font-size:13px;color:var(--ink2)}
  .cfg{display:none;background:var(--card);border-radius:var(--r-md);padding:14px;margin-bottom:14px;border:1px dashed var(--line)}
  .cfg.show{display:block}
  .cfg input{width:100%;border:1px solid var(--line);border-radius:var(--r-sm);padding:10px 12px;font-size:14px;background:#FFFEF9}
  .cfg .row{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
  .toast{
    position:fixed;left:50%;bottom:36px;transform:translate(-50%,20px);
    background:#3E3A33;color:#FFFDF6;padding:10px 18px;border-radius:999px;font-size:13.5px;
    opacity:0;pointer-events:none;transition:.25s;z-index:99;max-width:86vw;text-align:center;
  }
  .toast.on{opacity:.94;transform:translate(-50%,0)}
  @media (max-width:520px){
    .wrap{padding:14px 12px 52px}
    .hero{padding:16px;border-radius:22px}
    .hero h1{font-size:19px}
    .hero .bunny{font-size:24px;right:12px;top:12px}
    .card{padding:16px 14px 6px;border-radius:22px}
    .q{font-size:14.5px}
    .btn{padding:8px 12px}
  }
</style>
</head>
<body>
<div class="wrap">

  <div class="hero">
    <span class="bunny">🐰</span>
    <h1>🧧 政治理论 · 每日时政</h1>
    <p id="heroSub">读题 → 填关键词 → 答对即打卡，共 10 条</p>
  </div>

  <div class="tabs">
    <button class="tab on" id="tabLocal">📚 内置题库</button>
    <button class="tab" id="tabOnline">📡 在线时政</button>
    <button class="tab" id="tabCfg">⚙️ 接口设置</button>
  </div>

  <div class="status" id="status"><span class="dot load"></span><span id="statusText">准备中…</span></div>

  <div class="cfg" id="cfgBox">
    <p class="tip">没抓到同步文件时，可填自建转发地址（Cloudflare Worker）。留空则只用同源 news.json + 内置题库。</p>
    <input id="proxyInput" placeholder="https://你的worker.workers.dev/?url=">
    <div class="row">
      <button class="btn primary sm" id="saveProxy">保存</button>
      <button class="btn sm" id="clearProxy">清空</button>
    </div>
  </div>

  <div class="card">
    <div class="card-h">
      <h2 id="listTitle">🔥 今日十条 · 时政</h2>
      <div style="display:flex;gap:8px;align-items:center">
        <span class="pct" id="pct">已答对 0/10</span>
        <button class="btn sm" id="reload">🔄 刷新</button>
      </div>
    </div>
    <div class="bar"><i id="barIn"></i></div>
    <p class="tip" id="tipLine">点 🔊 听一遍，再填关键词；10 条全对自动打卡，进度本机保存。</p>
    <div id="list"></div>
  </div>

</div>

<div class="toast" id="toast"></div>

<script>
(function(){
  'use strict';

  var KEY = 'xiaotang_politic_v1';
  var TODAY = (function(){
    var d = new Date();
    return d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0');
  })();

  /* ============ 内置兜底 10 条 ============ */
  var BUILTIN = [
    {q:'我国坚持以____为中心的发展思想。', a:'人民', s:'内置题库'},
    {q:'新发展理念是创新、协调、绿色、开放、____。', a:'共享', s:'内置题库'},
    {q:'高质量发展是全面建设社会主义现代化国家的____任务。', a:'首要', s:'内置题库'},
    {q:'中国式现代化，是中国共产党领导的____现代化。', a:'社会主义', s:'内置题库'},
    {q:'统筹发展和____，是我们党治国理政的一个重大原则。', a:'安全', s:'内置题库'},
    {q:'全面依法治国的总目标是建设中国特色社会主义法治体系、建设____。', a:'社会主义法治国家', s:'内置题库'},
    {q:'党的根本宗旨是____。', a:'全心全意为人民服务', s:'内置题库'},
    {q:'____是中国特色社会主义的本质要求。', a:'共同富裕', s:'内置题库'},
    {q:'全过程人民民主是社会主义民主政治的____属性。', a:'本质', s:'内置题库'},
    {q:'总体国家安全观以____为宗旨。', a:'人民安全', s:'内置题库'}
  ];

  /* ============ 状态 ============ */
  var store = load();
  var mode = 'local';
  var data = BUILTIN.slice();
  var sourceNote = '内置题库';

  function load(){
    try{
      var raw = JSON.parse(localStorage.getItem(KEY) || '{}');
      if(raw.date !== TODAY) raw = {date:TODAY, ans:{}, done:{}, proxy:raw.proxy || ''};
      raw.ans = raw.ans || {}; raw.done = raw.done || {}; raw.proxy = raw.proxy || '';
      return raw;
    }catch(e){ return {date:TODAY, ans:{}, done:{}, proxy:''}; }
  }
  function save(){
    try{ localStorage.setItem(KEY, JSON.stringify(store)); }catch(e){}
  }

  function $(id){ return document.getElementById(id); }
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function norm(s){ return String(s||'').replace(/[\s，。、；：""''（）()《》%％·,.;:!?！？]/g,'').toLowerCase(); }

  var toastTimer;
  function toast(msg){
    var t = $('toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(toastTimer); toastTimer = setTimeout(function(){ t.classList.remove('on'); }, 2200);
  }

  function setStatus(kind, text){
    var d = $('status').querySelector('.dot');
    d.className = 'dot' + (kind === 'warn' ? ' warn' : kind === 'load' ? ' load' : '');
    $('statusText').textContent = text;
  }

  /* ============ 加载：同源优先，兼容「新闻 / news」两种文件夹 ============ */
  var CANDIDATES = ['./新闻/news.json', './news/news.json', '新闻/news.json', 'news/news.json'];

  function withTimeout(p, ms){
    return Promise.race([p, new Promise(function(_, rej){ setTimeout(function(){ rej(new Error('timeout')); }, ms); })]);
  }

  function tryFetchJSON(url){
    return withTimeout(fetch(url, {cache:'no-store'}), 6000).then(function(r){
      if(!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function(j){
      if(!j) throw new Error('empty');
      return j;
    });
  }

  function normalize(raw){
    var list = Array.isArray(raw) ? raw : (raw.data || raw.items || raw.list || raw.news || []);
    if(!Array.isArray(list)) list = [];
    return list.filter(function(x){ return x && (x.q || x.title); }).slice(0, 10).map(function(x){
      var q = x.q || x.title || '';
      var a = x.a || x.ans || x.answer || '';
      if(!a && q.indexOf('____') >= 0) a = '';
      if(a && q.indexOf('____') < 0 && q.indexOf(a) >= 0){
        var i = q.indexOf(a);
        q = q.slice(0, i) + '____' + q.slice(i + a.length);
      }
      return {q:q, a:a, s:x.source || x.src || '在线'};
    }).filter(function(x){ return x.a; });
  }

  function sourceCandidates(){
    var out = CANDIDATES.slice();
    var p = (store.proxy || '').trim().replace(/[?&]?url=$/,'');
    if(p){
      var sep = p.indexOf('?') >= 0 ? '&' : '?';
      out.push(p + sep + 'url=' + encodeURIComponent('https://www.people.com.cn/rss/politics.xml'));
    }
    return out;
  }

  function loadOnline(){
    setStatus('load', '正在加载时政…');
    var urls = sourceCandidates();
    var i = 0;
    function next(){
      if(i >= urls.length){
        data = BUILTIN.slice();
        sourceNote = '内置题库（在线源未连上）';
        setStatus('warn', '⚠️ 在线源没连上，已切回内置题库，照常学');
        render(); return;
      }
      var u = urls[i++];
      return tryFetchJSON(u).then(function(raw){
        var list = normalize(raw);
        if(!list.length) throw new Error('no quiz');
        data = list;
        sourceNote = u.replace(/^\.\//,'');
        setStatus('ok', '✅ 已加载 ' + list.length + ' 条：' + sourceNote);
        render();
      }).catch(function(){ return next(); });
    }
    return next();
  }

  /* ============ 渲染 ============ */
  function render(){
    var box = $('list');
    box.innerHTML = '';

    data.forEach(function(item, idx){
      var id = 'q' + idx;
      var saved = store.ans[id] || '';
      var done = !!store.done[id];

      var el = document.createElement('div');
      el.className = 'quiz';
      el.innerHTML =
        '<div class="q">' + (idx+1) + '. ' + esc(item.q).replace(/____/g, '<b>____</b>') + '</div>' +
        '<div class="ansbox">' +
          '<input class="fill' + (done ? ' ok' : '') + '" id="in' + idx + '" data-i="' + idx + '" ' +
            'placeholder="填出挖空的词" value="' + esc(saved) + '" autocomplete="off" autocapitalize="off" spellcheck="false">' +
          '<button class="btn sm" data-show="' + idx + '">看答案</button>' +
          '<button class="btn sm' + (done ? ' primary' : '') + '" data-read="' + idx + '">' + (done ? '✅ 已答对' : '标为已读') + '</button>' +
          '<button class="btn sm" data-speak="' + idx + '" title="朗读">🔊</button>' +
        '</div>' +
        '<div class="meta">' +
          '<span>来源：' + esc(item.s || sourceNote) + '</span>' +
          (done ? '<span style="color:#4E9C8C">已加入今日进度</span>' : '') +
        '</div>';
      box.appendChild(el);
    });

    box.querySelectorAll('input.fill').forEach(function(inp){
      inp.addEventListener('input', function(){ onType(inp); });
      inp.addEventListener('change', function(){ onType(inp); });
    });
    box.querySelectorAll('[data-read]').forEach(function(b){
      b.addEventListener('click', function(){ toggleRead(Number(b.getAttribute('data-read'))); });
    });
    box.querySelectorAll('[data-show]').forEach(function(b){
      b.addEventListener('click', function(){
        var i = Number(b.getAttribute('data-show'));
        var inp = $('in' + i);
        if(inp){ inp.value = data[i].a; inp.classList.add('ok'); inp.dispatchEvent(new Event('input')); }
        toast('答案已填入：' + data[i].a);
      });
    });
    box.querySelectorAll('[data-speak]').forEach(function(b){
      b.addEventListener('click', function(){ speak(Number(b.getAttribute('data-speak'))); });
    });

    updateProgress();
  }

  function onType(inp){
    var i = Number(inp.getAttribute('data-i'));
    var item = data[i];
    if(!item) return;
    store.ans['q' + i] = inp.value;
    var ok = norm(item.a) && norm(inp.value).indexOf(norm(item.a)) >= 0;
    if(ok) store.done['q' + i] = 1; else delete store.done['q' + i];
    inp.classList.toggle('ok', !!ok);
    // 同步按钮文案，不整体重绘，避免输入跳动
    var btn = document.querySelector('[data-read="' + i + '"]');
    if(btn){
      btn.textContent = ok ? '✅ 已答对' : '标为已读';
      btn.classList.toggle('primary', !!ok);
    }
    save(); updateProgress();
  }

  function toggleRead(i){
    if(store.done['q' + i]) delete store.done['q' + i];
    else store.done['q' + i] = 1;
    save(); render();
  }

  function updateProgress(){
    var total = data.length || 10;
    var done = data.filter(function(_, i){ return store.done['q' + i]; }).length;
    $('pct').textContent = '已答对 ' + done + '/' + total;
    $('barIn').style.width = Math.round(done / total * 100) + '%';
    if(done >= total && total > 0){
      if(!store.finishedAt){
        store.finishedAt = Date.now(); save();
        toast('🎉 今日时政 ' + total + ' 条全部完成，打卡成功');
      }
    }
  }

  function speak(i){
    var item = data[i];
    if(!item) return;
    if(!('speechSynthesis' in window)){ toast('当前浏览器不支持朗读，换 Chrome / Safari 试试'); return; }
    try{
      speechSynthesis.cancel();
      var u = new SpeechSynthesisUtterance(item.q.replace(/____/g,'空') + '。答案：' + item.a);
      u.lang = 'zh-CN'; u.rate = .95;
      speechSynthesis.speak(u);
    }catch(e){ toast('朗读失败，可先看答案'); }
  }

  /* ============ 切换 & 事件 ============ */
  function setTab(which){
    mode = which;
    $('tabLocal').classList.toggle('on', which === 'local');
    $('tabOnline').classList.toggle('on', which === 'online');
    if(which === 'local'){
      data = BUILTIN.slice(); sourceNote = '内置题库';
      setStatus('ok', '✅ 内置题库 · 10 条，离线也能用');
      $('listTitle').textContent = '🔥 今日十条 · 时政';
      render();
    }else{
      $('listTitle').textContent = '📡 在线时政 · 每日同步';
      loadOnline();
    }
  }

  $('tabLocal').addEventListener('click', function(){ setTab('local'); });
  $('tabOnline').addEventListener('click', function(){ setTab('online'); });
  $('tabCfg').addEventListener('click', function(){ $('cfgBox').classList.toggle('show'); });
  $('reload').addEventListener('click', function(){
    if(mode === 'online') loadOnline(); else { data = BUILTIN.slice(); render(); toast('已刷新内置题库'); }
  });
  $('proxyInput').value = store.proxy || '';
  $('saveProxy').addEventListener('click', function(){
    store.proxy = $('proxyInput').value.trim(); save(); toast('已保存，下次加载在线时政生效');
  });
  $('clearProxy').addEventListener('click', function(){
    store.proxy = ''; $('proxyInput').value = ''; save(); toast('已清空，只用同源文件');
  });

  /* ============ 启动：先看今天有没有缓存的好数据 ============ */
  (function boot(){
    var cached = store.cache;
    if(cached && cached.date === TODAY && Array.isArray(cached.items) && cached.items.length){
      data = cached.items; sourceNote = '今日缓存';
      setStatus('ok', '✅ 今日已同步 · ' + data.length + ' 条（点📡可重新抓取）');
      render();
    }else{
      render();
      setStatus('warn', '先看内置题库；点「📡 在线时政」拉今天的同步文件');
    }
  })();

  /* 在线加载成功后写缓存，下次打开秒开 */
  var _render = render;
  render = function(){
    if(mode === 'online' && data !== BUILTIN && data.length){
      store.cache = {date: TODAY, items: data};
      save();
    }
    _render();
  };

})();
</script>
</body>
</html>
