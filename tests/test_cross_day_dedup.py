import asyncio
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

from src.models import ContentItem, SourceType
from src.orchestrator import (
    HorizonOrchestrator,
    PublishedDigestItem,
    load_recent_published_digests,
    parse_published_digest,
)


SAMPLE = """---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
---

<a id="item-1"></a>
## [标题一 &amp; 副题](https://www.bbc.com/zhongwen/articles/x/simp#0) ⭐️ 8.0/10

summary body

<a id="item-2"></a>
## [第二个](https://example.com/a?utm_source=x) ⭐️ 6.0/10

summary body
"""


def _item(item_id: str, title: str, url: str) -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=SourceType.RSS,
        title=title,
        url=url,
        published_at=datetime(2026, 12, 29, tzinfo=timezone.utc),
        ai_score=8.0,
        ai_summary="summary",
        ai_tags=["tag"],
    )


def test_parse_published_digest_extracts_heading_title_and_url():
    items = parse_published_digest(SAMPLE, "2026-12-28")
    assert [(it.title, it.url) for it in items] == [
        ("标题一 & 副题", "https://www.bbc.com/zhongwen/articles/x/simp#0"),
        ("第二个", "https://example.com/a?utm_source=x"),
    ]
    assert all(it.date == "2026-12-28" for it in items)


def test_load_recent_published_digests_only_uses_the_lookback_window():
    tmp_path = Path(__file__).parent / "_tmp_cross_day_test"
    tmp_path.mkdir(exist_ok=True)
    try:
        for day in range(18, 30):
            d = f"2026-12-{day:02d}"
            (tmp_path / f"{d}-summary-zh.md").write_text(
                f"## [T{d}](https://example.com/{d}) ⭐️ 7.0/10\n", encoding="utf-8"
            )
        # ignored: another language and a different filename pattern
        (tmp_path / "2026-12-28-summary-en.md").write_text(
            "## [EN](https://example.com/en) ⭐️ 7.0/10\n", encoding="utf-8"
        )

        got = load_recent_published_digests(tmp_path, today="2026-12-29", lookback_days=7)

        # 2026-12-22 .. 2026-12-28 inclusive; today's own file and older files excluded.
        assert [it.date for it in got] == [f"2026-12-{d:02d}" for d in range(22, 29)]
        assert load_recent_published_digests(tmp_path / "missing", "2026-12-29") == []
    finally:
        shutil.rmtree(tmp_path, ignore_errors=True)


def test_history_url_filter_ignores_fragment_and_tracking_parameters():
    orchestrator = object.__new__(HorizonOrchestrator)
    items = [
        _item("a", "same story again", "https://www.bbc.com/zhongwen/articles/x/simp#3"),
        _item("b", "brand new", "https://example.com/other"),
    ]
    history = [
        PublishedDigestItem(
            "2026-12-28", "old", "https://www.bbc.com/zhongwen/articles/x/simp#0"
        )
    ]

    kept = orchestrator.filter_history_url_duplicates(items, history, log=False)

    assert [it.id for it in kept] == ["b"]


def test_merge_history_duplicates_drops_only_flagged_candidates(monkeypatch):
    calls = []

    class FakeAI:
        async def complete(self, system, user, **kwargs):
            calls.append((system, user))
            return json.dumps(
                {"duplicates": [{"candidate": 1, "published": [0], "reason": "同一事件"}]}
            )

    monkeypatch.setattr("src.orchestrator.create_ai_client", lambda cfg: FakeAI())
    orchestrator = object.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(ai=object())
    items = [
        _item("a", "今天的新事件", "https://example.com/a"),
        _item("b", "昨天已经发过的同事件", "https://example.com/b"),
        _item("c", "另一条新事件", "https://example.com/c"),
    ]
    history = [PublishedDigestItem("2026-12-28", "昨天发过的标题", "https://example.com/old")]

    kept = asyncio.run(orchestrator.merge_history_duplicates(items, history, log=False))

    assert [it.id for it in kept] == ["a", "c"]
    assert len(calls) == 1
    assert "昨天发过的标题" in calls[0][1] and "今天的新事件" in calls[0][1]


def test_merge_history_duplicates_is_a_noop_when_ai_output_is_unusable(monkeypatch):
    calls = []

    class BrokenAI:
        async def complete(self, system, user, **kwargs):
            calls.append(1)
            return "not json"

    monkeypatch.setattr("src.orchestrator.create_ai_client", lambda cfg: BrokenAI())
    orchestrator = object.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(ai=object())
    items = [_item("a", "标题", "https://example.com/a")]
    history = [PublishedDigestItem("2026-12-28", "旧标题", "https://example.com/old")]

    kept = asyncio.run(orchestrator.merge_history_duplicates(items, history, log=False))

    assert kept == items
    assert len(calls) == 2  # one retry, then the batch is left untouched
