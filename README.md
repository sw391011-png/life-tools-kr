# life-tools-kr — 버리기도구

전국 시·군·구별 대형폐기물·폐가전·분리배출 방법을 공식 안내로 이어 주는 모바일 웹 도구입니다.
주소: https://sw391011-png.github.io/life-tools-kr/

## 배포

`.github/workflows/pages.yml`이 `directory-v2.zip`을 풀어 `_site`를 만들고,
`tools/seo_finalize.py`로 canonical과 `sitemap.xml`을 붙여 GitHub Pages에 올립니다.
사이트 내용을 바꾸려면 `directory-v2.zip`을 새로 만들어 올리면 됩니다.

예전 묶음(`site.zip`, `discard.zip`, `regions.zip`)은 배포에 쓰이지 않아 정리했습니다. 필요하면 git 기록에서 되살릴 수 있어요.
