#!/usr/bin/env python3
"""배포 직전 _site 정리: 페이지마다 canonical 추가 + sitemap.xml 생성.

    python3 tools/seo_finalize.py _site https://sw391011-png.github.io/life-tools-kr/

- canonical이 이미 있는 페이지는 건드리지 않는다.
- noindex 페이지는 canonical·사이트맵에서 뺀다.
- sitemap.xml 은 _site 루트에 생성 (robots.txt는 도메인 루트 저장소에서 이 사이트맵을 가리킨다).
"""
import datetime
import re
import sys
from pathlib import Path


def page_url(base, rel):
    rel = rel.as_posix()
    if rel == "index.html":
        return base
    if rel.endswith("/index.html"):
        return base + rel[: -len("index.html")]
    return base + rel


def main():
    site, base = Path(sys.argv[1]), sys.argv[2]
    if not base.endswith("/"):
        base += "/"
    today = datetime.date.today().isoformat()
    urls, added = [], 0
    for f in sorted(site.rglob("*.html")):
        rel = f.relative_to(site)
        if rel.name == "404.html" or any(p.startswith(".") for p in rel.parts):
            continue
        html = f.read_text(encoding="utf-8")
        if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', html, re.I):
            continue
        url = page_url(base, rel)
        if not re.search(r'<link[^>]+rel=["\']canonical["\']', html, re.I):
            new, n = re.subn(r"</head>", f'<link rel="canonical" href="{url}">\n</head>', html, count=1, flags=re.I)
            if n:
                f.write_text(new, encoding="utf-8")
                added += 1
        urls.append(url)
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (site / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{body}\n</urlset>\n", encoding="utf-8")
    print(f"canonical 추가 {added}개 · sitemap URL {len(urls)}개")


if __name__ == "__main__":
    main()
