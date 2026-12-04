import json
import os
import sys
from datetime import datetime, timezone

import requests
from scholarly import ProxyGenerator, scholarly

RESULTS_DIR = "results"
PREV_SHIELDS_PATH = os.path.join(RESULTS_DIR, "prev_shieldsio.json")


def load_previous_citations() -> int:
    if not os.path.exists(PREV_SHIELDS_PATH):
        return 0
    try:
        with open(PREV_SHIELDS_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return int(str(data.get("message", "0")).replace(",", "").strip())
    except Exception:
        return 0


def fetch_from_google_scholar(scholar_id: str, use_proxy: bool = False) -> dict:
    if use_proxy:
        pg = ProxyGenerator()
        pg.FreeProxies()
        scholarly.use_proxy(pg)
    author = scholarly.search_author_id(scholar_id)
    scholarly.fill(author, sections=["basics", "indices", "counts", "publications"])
    return author


def fetch_from_openalex(orcid_id: str) -> dict | None:
    if not orcid_id:
        return None
    url = f"https://api.openalex.org/authors/https://orcid.org/{orcid_id}"
    resp = requests.get(url, timeout=20, headers={"User-Agent": "AcademicHomepageCrawler/1.0"})
    if resp.status_code != 200:
        return None
    data = resp.json()
    cited_by = int(data.get("cited_by_count", 0))
    if cited_by <= 0:
        return None
    return {
        "name": data.get("display_name", "Yunqing Liu"),
        "citedby": cited_by,
        "source": "openalex",
        "hindex": data.get("summary_stats", {}).get("h_index"),
        "i10index": data.get("summary_stats", {}).get("i10_index"),
    }


def save_results(author: dict) -> None:
    os.makedirs(RESULTS_DIR, exist_ok=True)
    author["updated"] = datetime.now(timezone.utc).isoformat()
    if isinstance(author.get("publications"), list):
        author["publications"] = {
            v.get("author_pub_id", str(idx)): v
            for idx, v in enumerate(author["publications"])
        }

    with open(os.path.join(RESULTS_DIR, "gs_data.json"), "w", encoding="utf-8") as f:
        json.dump(author, f, ensure_ascii=False, indent=2)

    shieldio_data = {
        "schemaVersion": 1,
        "label": "citations",
        "message": f"{author['citedby']}",
    }
    with open(os.path.join(RESULTS_DIR, "gs_data_shieldsio.json"), "w", encoding="utf-8") as f:
        json.dump(shieldio_data, f, ensure_ascii=False)


def main() -> int:
    scholar_id = os.environ.get("GOOGLE_SCHOLAR_ID", "").strip()
    orcid_id = os.environ.get("ORCID_ID", "").strip()
    prev_citations = load_previous_citations()

    author = None
    if scholar_id:
        for use_proxy in (False, True):
            try:
                mode = "proxy" if use_proxy else "direct"
                print(f"Fetching Google Scholar ({mode}) for ID: {scholar_id}")
                author = fetch_from_google_scholar(scholar_id, use_proxy=use_proxy)
                if author and int(author.get("citedby", 0)) > 0:
                    author["source"] = f"google_scholar_{mode}"
                    break
            except Exception as exc:
                print(f"Google Scholar fetch ({mode}) failed: {exc}", file=sys.stderr)
                author = None

    if not author and orcid_id:
        try:
            print(f"Falling back to OpenAlex for ORCID: {orcid_id}")
            oa_author = fetch_from_openalex(orcid_id)
            if oa_author and oa_author["citedby"] >= prev_citations:
                author = oa_author
            elif oa_author:
                print(
                    f"OpenAlex count ({oa_author['citedby']}) < previous Google Scholar count ({prev_citations}); keeping previous data."
                )
        except Exception as exc:
            print(f"OpenAlex fallback failed: {exc}", file=sys.stderr)

    if not author or int(author.get("citedby", 0)) <= 0:
        print("Could not fetch fresh citation data; preserving existing stats.")
        return 0

    print(f"Fetched citations: {author['citedby']} (source: {author.get('source')})")
    save_results(author)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
