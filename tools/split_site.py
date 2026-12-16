#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把「源/deepseek-原版.html」拆成带地址栏章节导航的单文件站点。
   用法：python tools/split_site.py
   只生成 index.html；章节内容仍以源文件为准，改内容改源文件后重跑。
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "源", "deepseek-原版.html")
OUT = os.path.join(ROOT, "index.html")

# 章节顺序与地址栏 hash（对应真实章号，缺的章不设地址）
CHAPTERS = [
    ("ch1", "第一章 计算机基础"),
    ("ch2", "第二·三章 企业与战略"),
    ("ch6", "第六章 数据库"),
    ("ch7", "第七章 数据挖掘"),
    ("ch8", "第八章 应用实例"),
    ("ch10", "第十章 决策"),
    ("ch11", "第十一章 MIS与系统"),
]

TAG = re.compile(r"<div\b|</div>")

EXTRA_CSS = """
.chapnav{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:13px;margin:0 0 6px}
.chapnav a{color:var(--blue);text-decoration:none;padding:4px 12px;border:1px solid var(--line);border-radius:999px;background:#fff;white-space:nowrap;cursor:pointer}
.chapnav a:hover{background:var(--blue-bg)}
.chapnav a.on{background:var(--blue);border-color:var(--blue);color:#fff}
.chapnav a.rand{border-style:dashed;color:var(--muted)}
.view{display:none}
.view.on{display:block}
.view .card:first-child{margin-top:4px}
.pager{display:flex;justify-content:space-between;gap:12px;margin:10px 0 30px;font-size:13px}
.pager a{color:var(--blue);text-decoration:none;border:1px solid var(--line);border-radius:10px;padding:8px 14px;background:#fff}
.pager a:hover{background:var(--blue-bg)}
.pager span{color:#b8c0cc;border:1px dashed var(--line);border-radius:10px;padding:8px 14px}
.footlink{text-align:center;font-size:13px;color:var(--muted);margin:10px 0 30px}
.footlink a{color:var(--blue);text-decoration:none;border-bottom:1px dashed var(--blue)}
"""

SCRIPT = """
var CHAPTERS = [%s];
(function(){
  var nav = document.getElementById('chapnav');
  var r = document.createElement('a');
  r.className = 'rand';
  r.textContent = '\U0001F3B2 随机一章';
  r.href = 'javascript:void(0)';
  r.addEventListener('click', function(){
    var cur = (location.hash || '').replace('#','');
    var pool = CHAPTERS.filter(function(c){ return c.id !== cur; });
    var pick = pool[Math.floor(Math.random() * pool.length)] || CHAPTERS[0];
    location.hash = pick.id;
  });
  nav.appendChild(r);
})();
function showView(id){
  document.querySelectorAll('.view').forEach(function(v){
    v.classList.toggle('on', v.id === 'view-' + id);
  });
  document.querySelectorAll('.chapnav a[data-view]').forEach(function(a){
    a.classList.toggle('on', a.getAttribute('data-view') === id);
  });
  buildPager(id);
}
function buildPager(id){
  var view = document.getElementById('view-' + id);
  if (!view) return;
  var old = view.querySelector('.pager');
  if (old) old.remove();
  var idx = CHAPTERS.map(function(c){ return c.id; }).indexOf(id);
  if (idx < 0) return;
  var prev = CHAPTERS[idx-1], next = CHAPTERS[idx+1];
  var box = document.createElement('div');
  box.className = 'pager';
  box.innerHTML = (prev ? '<a href="#'+prev.id+'">← '+prev.label+'</a>' : '<span>已是第一章</span>')
                + (next ? '<a href="#'+next.id+'">'+next.label+' →</a>' : '<span>后续章节待补</span>');
  view.appendChild(box);
}
function route(){
  var h = (location.hash || '').replace('#','');
  var ids = CHAPTERS.map(function(c){ return c.id; });
  if (ids.indexOf(h) < 0) h = ids[0];
  showView(h);
  window.scrollTo(0, 0);
}
document.addEventListener('DOMContentLoaded', route);
window.addEventListener('hashchange', route);
"""


def cards(html):
    out, start = [], 0
    while True:
        i = html.find('<div class="card">', start)
        if i < 0:
            return out
        depth = 0
        for m in TAG.finditer(html, i):
            depth += 1 if m.group(0) != "</div>" else -1
            if depth == 0:
                out.append(html[i:m.end()])
                start = m.end()
                break
        else:
            raise SystemExit("card 标签不配平")


def main():
    html = io.open(SRC, encoding="utf-8").read()
    css = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    header = re.search(r"<header>.*?</header>", html, re.S).group(0)
    cs = cards(html)
    if len(cs) != len(CHAPTERS):
        raise SystemExit("card 数 %d 与章节数 %d 不一致" % (len(cs), len(CHAPTERS)))

    nav = "\n".join('    <a data-view="%s">%s</a>' % (c[0], c[1]) for c in CHAPTERS)
    views = "\n\n".join(
        '  <div class="view" id="view-%s">\n%s\n  </div>' % (c[0], cs[i])
        for i, c in enumerate(CHAPTERS))
    arr = ",".join("{id:'%s', label:'%s'}" % (c[0], c[1]) for c in CHAPTERS)

    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Rainy · 管理信息系统</title>
<style>{css}{EXTRA_CSS}</style>
</head>
<body>
<div class="wrap">

{header}

  <nav class="chapnav" id="chapnav">
{nav}
  </nav>

{views}

  <p class="footlink"><a href="exams/模拟卷一.html">→ 模拟卷一（选择·判断·填空·简答·案例）</a> ｜ <a href="https://github.com/rainyland/management-information-systems" target="_blank" rel="noopener">源码仓库</a></p>

  <div class="footer">
    管理信息系统 · 复习速记 ｜ 地址栏 <code>#ch1</code> … <code>#ch11</code> 可直接切换
  </div>

</div>
<script>{SCRIPT % arr}</script>
</body>
</html>
"""
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(page)
    print("index.html", len(page), "| div", len(re.findall(r"<div\b", page)), len(re.findall(r"</div>", page)),
          "| views", len(re.findall(r'class="view"', page)))


if __name__ == "__main__":
    main()