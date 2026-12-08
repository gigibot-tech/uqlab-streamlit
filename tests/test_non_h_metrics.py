"""non_h_* metric registry + graceful ImportError path."""

from __future__ import annotations

from uqlab.summarization.metrics import (
    METRICS,
    bert_score_available,
    non_h_breakdown,
    non_h_metric_keys,
)


def test_non_h_metrics_registered() -> None:
    keys = non_h_metric_keys()
    assert keys == [
        "non_h_coverage",
        "non_h_faithfulness",
        "non_h_f_score",
    ]
    assert {m.key for m in METRICS if m.group == "non_h"} == set(keys)


def test_non_h_breakdown_without_bert_score(monkeypatch) -> None:
    """When bert_score is missing, breakdown returns NaN + install hint."""
    import builtins

    real_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "bert_score" or name.startswith("bert_score."):
            raise ImportError("blocked for test")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    assert bert_score_available() is False
    parts = non_h_breakdown("kurz summary text", "langer artikel text", "non_h_coverage")
    assert parts["score"] != parts["score"]  # NaN
    assert "bert-score" in (parts.get("formula") or "").lower() or parts.get("error")
