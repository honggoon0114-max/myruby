"""청약홈 분양·무순위 공고 수집.

공공데이터포털 '한국부동산원_청약홈 분양정보 조회 서비스' API를 사용한다.
인증키는 환경변수 SERVICE_KEY로 받는다. (data.go.kr에서 무료 발급)
"""
import json
import os
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

BASE = "https://api.odcloud.kr/api/ApplyhomeInfoDetailSvc/v1"
ENDPOINTS = {
    "apt": "getAPTLttotPblancDetail",          # APT 분양
    "remndr": "getRemndrLttotPblancDetail",    # 무순위/잔여세대
}
DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "notices.json"


def fetch(kind: str, since: str, per_page: int = 100) -> list[dict]:
    key = os.environ.get("SERVICE_KEY")
    if not key:
        raise RuntimeError("SERVICE_KEY 환경변수가 없습니다. data.go.kr에서 무료 인증키를 발급받아 설정하세요.")
    params = {
        "serviceKey": key,
        "page": 1,
        "perPage": per_page,
        "cond[RCRIT_PBLANC_DE::GTE]": since,
    }
    url = f"{BASE}/{ENDPOINTS[kind]}?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        payload = json.loads(r.read().decode("utf-8"))
    return payload.get("data", [])


def normalize(kind: str, row: dict) -> dict:
    return {
        "kind": kind,
        "house_manage_no": row.get("HOUSE_MANAGE_NO"),
        "pblanc_no": row.get("PBLANC_NO"),
        "house_nm": row.get("HOUSE_NM"),
        "area": row.get("SUBSCRPT_AREA_CODE_NM"),
        "address": row.get("HSSPLY_ADRES"),
        "notice_date": row.get("RCRIT_PBLANC_DE"),
        "receipt_begin": row.get("RCEPT_BGNDE"),
        "receipt_end": row.get("RCEPT_ENDDE"),
        "winner_date": row.get("PRZWNER_PRESNATN_DE"),
        "supply_count": row.get("TOT_SUPLY_HSHLDCO"),
        "url": row.get("PBLANC_URL"),
        "raw": row,
    }


def collect(days: int = 14) -> list[dict]:
    since = (date.today() - timedelta(days=days)).isoformat()
    notices = []
    for kind in ENDPOINTS:
        for row in fetch(kind, since):
            notices.append(normalize(kind, row))
    # 접수 종료일이 지난 공고 제외, 중복 제거
    today = date.today().isoformat()
    seen, kept = set(), []
    for n in notices:
        key = (n["kind"], n["house_manage_no"], n["pblanc_no"])
        if key in seen:
            continue
        seen.add(key)
        if n["receipt_end"] and n["receipt_end"] < today:
            continue
        kept.append(n)
    kept.sort(key=lambda n: n["receipt_begin"] or "")
    DATA_PATH.write_text(json.dumps(kept, ensure_ascii=False, indent=2), encoding="utf-8")
    return kept


if __name__ == "__main__":
    result = collect()
    print(f"수집 {len(result)}건 -> {DATA_PATH}")
    for n in result:
        print(n["kind"], n["house_nm"], n["receipt_begin"], "~", n["receipt_end"])
