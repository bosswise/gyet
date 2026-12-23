# 곁 (gyet.site)

대한민국 민방위 대피소 & 비상생존 포털.

## 1원칙: 오프라인 구동

이 사이트의 핵심은 오프라인에서도 구동되는 것이다.
온라인에서 한 번 열어 데이터를 받은 뒤에는 비행기 모드에서도
전국 대피소 검색·나침반·가족 계획·생존 계산기·재난 가이드가 동작해야 한다.

- 외부 CDN·웹폰트·지도 타일·QR 서버 요청 금지. 모든 자산은 자체 번들(`assets/`)로 둔다.
- 전국 대피소 데이터는 `data/shelters.json`으로 내장하고 서비스워커가 통째로 캐시한다.
- 온라인 기능은 데이터 갱신 같은 보조로만 둔다. 실시간 개방 여부는 보장하지 않는다.

## 데이터 갱신

새 `민방위대피시설.csv`를 받으면:

1. `scripts/build_shelters.py`의 `DATA_DATE`를 새 기준일로 바꾼다.
2. `python3 scripts/build_shelters.py` 실행 → `data/shelters.json` 재생성.
3. `index.html`의 데이터 기준일 표기와 `sw.js`의 `CACHE_VERSION`을 함께 올린다.

## 로컬 테스트

```bash
python3 -m http.server 8000
# http://localhost:8000 접속 후 개발자도구 Network에서 Offline 체크, 새로고침해 핵심 기능 확인
```
