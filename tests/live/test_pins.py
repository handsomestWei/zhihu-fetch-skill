"""Live smoke: profile pins → Markdown (same account as other live tests)."""

from __future__ import annotations

from pathlib import Path

from live.test_fetch import _write_items
from live_profile import LIVE_MAX_PINS, LIVE_PROFILE_URL
from zhihu_fetch.core.paths import get_workspace_dir
from zhihu_fetch.core.seen import canonical_url
from zhihu_fetch.fetch.collection import load_cookies, parse_people_slug, save_json
from zhihu_fetch.fetch.posts import fetch_member_pins


def test_live_user_pins_sample():
    workspace = Path(get_workspace_dir())
    articles_dir = workspace / "zhihu_articles_live_pins"
    images_dir = articles_dir / "images"
    articles_dir.mkdir(parents=True, exist_ok=True)
    images_dir.mkdir(parents=True, exist_ok=True)

    slug = parse_people_slug(LIVE_PROFILE_URL)
    assert slug
    cookie = load_cookies()
    print(f"workspace={workspace} cookie={'yes' if cookie else 'no'} max_pins={LIVE_MAX_PINS}")

    pins, empty_n, seen_n = fetch_member_pins(slug, LIVE_MAX_PINS, cookie, set())
    print(f"pins={len(pins)} skip_empty={empty_n} skip_seen={seen_n}")
    assert pins, "抽检账号没有公开想法"

    save_json(
        str(workspace / f"zhihu_pins_{slug}.json"),
        {
            "total": len(pins),
            "source": f"{LIVE_PROFILE_URL.rstrip('/')}/pins",
            "kind": "pins",
            "items": pins,
        },
    )
    assert all("/pin/" in (item.get("url") or "") for item in pins)
    assert all(
        canonical_url(item["url"]).startswith("https://www.zhihu.com/pin/") for item in pins
    )
    assert all(item.get("type") == "pin" for item in pins)

    written = _write_items(pins, articles_dir, images_dir)
    print(f"markdown: {len(written)} / items {len(pins)}")
    assert written, "想法列表已拿到，但正文都未能写成 Markdown"
    for path in written:
        text = path.read_text(encoding="utf-8")
        assert "url:" in text
        assert "/pin/" in text
