#!/usr/bin/env python3
"""민방위대피시설.csv -> data/shelters.json (오프라인 내장용)
사용중 시설만 추리고, 좌표 없는 시설도 검색에서 빠지지 않게 함께 담는다.
"""
import csv, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "민방위대피시설.csv"
OUT = ROOT / "data" / "shelters.json"
DATA_DATE = "2026-11-01"  # 사이트 표기 기준일. 새 CSV를 받으면 함께 갱신할 것.

def num(v, cast=float):
    try:
        return cast(str(v).replace(",", "").strip())
    except Exception:
        return None

def main():
    text = SRC.read_bytes().decode("cp949")
    rows = list(csv.DictReader(text.splitlines()))
    shelters, missing_coord = [], 0
    for r in rows:
        if r["운영상태"] != "사용중":
            continue
        lat, lng = num(r["위도(EPSG4326)"]), num(r["경도(EPSG4326)"])
        if not (lat and lng and 33 < lat < 39.5 and 124 < lng < 132):
            lat = lng = None
            missing_coord += 1
        road = (r["도로명전체주소"] or "").strip()
        jibun = (r["소재지전체주소"] or "").strip()
        sido = (road or jibun).split()[0] if (road or jibun) else ""
        shelters.append([
            r["관리번호"], r["시설명"].strip(), road, jibun, sido,
            r["시설구분"].strip(), r["시설위치(지상/지하)"].strip(),
            num(r["시설면적(㎡)"], float) or 0, num(r["최대수용인원"], int) or 0,
            round(lat, 6) if lat else None, round(lng, 6) if lng else None,
        ])
    payload = {
        "meta": {
            "dataDate": DATA_DATE,
            "source": "행정안전부 공공데이터 민방위대피시설",
            "activeTotal": len(shelters),
            "withCoords": len(shelters) - missing_coord,
            "missingCoords": missing_coord,
            "fields": ["id","name","roadAddr","jibunAddr","sido","type","floor","area","capacity","lat","lng"],
        },
        "shelters": shelters,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{OUT}: {len(shelters)} shelters, {missing_coord} without coords, {OUT.stat().st_size/1e6:.2f} MB")

if __name__ == "__main__":
    sys.exit(main())
