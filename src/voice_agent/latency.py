"""Đo latency từng lượt và tổng hợp từ transcript (bài nâng cao C).

Latency = từ lúc người dùng ngừng nói (đã trừ ``VAD_STOP_SECS``) đến lúc bot bắt đầu
phát tiếng. Số đo lấy từ ``UserBotLatencyObserver`` của Pipecat, ghi vào transcript
dưới dạng dòng ``role="latency"``. Phần tổng hợp thuần Python, không import Pipecat.
"""

from __future__ import annotations

import math
from collections.abc import Iterable
from pathlib import Path
from statistics import mean

from .transcript import TranscriptLogger, read_transcript

LATENCY_ROLE = "latency"


def record_latency(transcript: TranscriptLogger, breakdown) -> None:
    """Ghi một lượt đo. Bỏ qua câu chào (không bắt đầu từ lúc người dùng ngừng nói)."""
    if breakdown.user_turn_start_time is None or breakdown.total_secs <= 0:
        return
    stages: dict[str, float] = {}
    for part in breakdown.contributions:
        stages[part.key] = round(stages.get(part.key, 0.0) + part.duration_secs, 3)
    turn = breakdown.user_turn_secs
    transcript.write(
        LATENCY_ROLE,
        f"{breakdown.total_secs:.3f}s",
        latency_secs=round(breakdown.total_secs, 3),
        user_turn_secs=None if turn is None else round(turn, 3),
        stages=stages,
    )


def make_latency_observer(transcript: TranscriptLogger):
    """Observer gắn vào ``PipelineWorker`` để ghi latency mỗi lượt."""
    from pipecat.observers.user_bot_latency_observer import UserBotLatencyObserver

    observer = UserBotLatencyObserver()

    @observer.event_handler("on_latency_breakdown")
    async def on_latency_breakdown(_observer, breakdown):
        record_latency(transcript, breakdown)

    return observer


def percentile(values: list[float], q: float) -> float:
    """Phân vị theo nearest-rank (q trong (0, 100])."""
    ordered = sorted(values)
    return ordered[max(0, math.ceil(q / 100 * len(ordered)) - 1)]


def summarize(paths: Iterable[Path | str]) -> dict[str, object]:
    """Gộp các transcript: số lượt, trung bình, p90, trung bình từng chặng."""
    rows = [
        row
        for path in paths
        for row in read_transcript(Path(path))
        if row.get("role") == LATENCY_ROLE
    ]
    if not rows:
        return {"turns": 0}
    values = [row["latency_secs"] for row in rows]
    keys = sorted({key for row in rows for key in row.get("stages", {})})
    return {
        "turns": len(values),
        "mean": mean(values),
        "p90": percentile(values, 90),
        "min": min(values),
        "max": max(values),
        # Lượt không có chặng đó (vd: không gọi tool) tính là 0 để tổng các chặng khớp mean.
        "stages": {k: mean(row.get("stages", {}).get(k, 0.0) for row in rows) for k in keys},
    }
