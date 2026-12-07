import argparse
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timezone
from typing import Dict, Optional

try:
    import requests
except ImportError:  # pragma: no cover
    requests = None

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(SCRIPT_DIR, "results")
PREV_SHIELDS_PATH = os.path.join(RESULTS_DIR, "prev_shieldsio.json")
DEFAULT_SCHOLAR_ID = "x8cAD_EAAAAJ"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}


def load_previous_citations() -> int:
    if not os.path.exists(PREV_SHIELDS_PATH):
        return 0
    try:
        with open(PREV_SHIELDS_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return int(str(data.get("message", "0")).replace(",", "").strip())
    except Exception:
        return 0


def http_get(url: str, timeout: int = 25) -> str:
    if requests is not None:
        resp = requests.get(url, headers=HEADERS, timeout=timeout)
        if resp.status_code != 200:
            raise RuntimeError(f"HTTP {resp.status_code}")
        return resp.text

    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        status = getattr(resp, "status", 200)
        if status != 200:
            raise RuntimeError(f"HTTP {status}")
        return resp.read().decode("utf-8", errors="ignore")


def parse_scholar_profile(page_html: str, scholar_id: str) -> Dict[str, object]:
    lowered = page_html.lower()
    if (
        "unusual traffic" in lowered
        or "g-recaptcha" in lowered
        or "gs_captcha_ccl" in lowered
        or "please show you're not a robot" in lowered
    ):
        raise RuntimeError("Blocked by Google Scholar anti-bot / CAPTCHA")

    cells = re.findall(r'class="gsc_rsb_std"[^>]*>\s*([0-9,]+)\s*<', page_html)
    if len(cells) < 6:
        raise RuntimeError(f"Unexpected profile HTML: found {len(cells)} stat cells")

    nums = [int(c.replace(",", "")) for c in cells[:6]]
    citedby, citedby5y, hindex, hindex5y, i10index, i10index5y = nums
    if citedby <= 0:
        raise RuntimeError(f"Invalid citation count parsed: {citedby}")

    name_match = re.search(r'id="gsc_prf_in"[^>]*>(.*?)</div>', page_html, re.S)
    if name_match:
        raw_name = re.sub(r"<[^>]+>", "", name_match.group(1))
        name = html.unescape(raw_name).strip()
    else:
        name = "Yunqing Liu"

    return {
        "name": name,
        "scholar_id": scholar_id,
        "citedby": citedby,
        "citedby5y": citedby5y,
        "hindex": hindex,
        "hindex5y": hindex5y,
        "i10index": i10index,
        "i10index5y": i10index5y,
        "source": "google_scholar_profile_html",
    }


def fetch_scholar_stats(scholar_id: str, retries: int = 2) -> Optional[Dict[str, object]]:
    url = f"https://scholar.google.com/citations?user={scholar_id}&hl=en"
    for attempt in range(1, retries + 1):
        try:
            print(f"Fetching Google Scholar profile (attempt {attempt}/{retries}): {scholar_id}")
            page_html = http_get(url)
            return parse_scholar_profile(page_html, scholar_id)
        except Exception as exc:
            print(f"Attempt {attempt} failed: {exc}", file=sys.stderr)
            if attempt < retries:
                time.sleep(3)
    return None


def save_results(author: Dict[str, object]) -> None:
    os.makedirs(RESULTS_DIR, exist_ok=True)
    author["updated"] = datetime.now(timezone.utc).isoformat()

    with open(os.path.join(RESULTS_DIR, "gs_data.json"), "w", encoding="utf-8") as f:
        json.dump(author, f, ensure_ascii=False, indent=2)

    shieldio_data = {
        "schemaVersion": 1,
        "label": "citations",
        "message": f"{author['citedby']}",
    }
    with open(os.path.join(RESULTS_DIR, "gs_data_shieldsio.json"), "w", encoding="utf-8") as f:
        json.dump(shieldio_data, f, ensure_ascii=False)


def push_stats_branch() -> None:
    repo_root = os.path.dirname(SCRIPT_DIR)
    remote_url = subprocess.check_output(
        ["git", "remote", "get-url", "origin"], cwd=repo_root, text=True
    ).strip()

    if os.path.exists(PREV_SHIELDS_PATH):
        os.remove(PREV_SHIELDS_PATH)

    git_dir = os.path.join(RESULTS_DIR, ".git")
    if os.path.exists(git_dir):
        subprocess.run(["rm", "-rf", git_dir], check=True)

    cmds = [
        ["git", "init"],
        ["git", "add", "gs_data.json", "gs_data_shieldsio.json"],
        ["git", "commit", "-m", "Updated Citation Data"],
        ["git", "push", remote_url, "HEAD:google-scholar-stats", "--force"],
    ]
    for cmd in cmds:
        subprocess.run(cmd, cwd=RESULTS_DIR, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch Google Scholar citation stats.")
    parser.add_argument(
        "--scholar-id",
        default=os.environ.get("GOOGLE_SCHOLAR_ID", "").strip() or DEFAULT_SCHOLAR_ID,
        help="Google Scholar user ID",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Write results even if citation count has not changed",
    )
    parser.add_argument(
        "--push",
        action="store_true",
        help="Push generated JSON directly to origin/google-scholar-stats (for local manual sync)",
    )
    args = parser.parse_args()

    prev_citations = load_previous_citations()
    author = fetch_scholar_stats(args.scholar_id)

    if not author:
        print("Could not fetch fresh Google Scholar data; preserving existing stats.")
        return 0

    new_citations = int(author["citedby"])
    if prev_citations > 0 and new_citations < prev_citations and not args.force:
        print(
            f"Parsed citations ({new_citations}) < previous ({prev_citations}); keeping previous data."
        )
        return 0

    if prev_citations > 0 and new_citations == prev_citations and not args.force:
        print(f"Citations unchanged ({new_citations}); skipping update.")
        return 0

    print(
        f"Fetched citations: {new_citations} "
        f"(h-index: {author['hindex']}, i10-index: {author['i10index']})"
    )
    save_results(author)

    if args.push:
        push_stats_branch()
        print("Pushed updated stats to origin/google-scholar-stats.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
