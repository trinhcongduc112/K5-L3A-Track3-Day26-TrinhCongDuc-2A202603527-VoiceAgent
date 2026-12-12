from __future__ import annotations

import asyncio
import time
from types import SimpleNamespace

from voice_agent.cli import main
from voice_agent.latency import (
    make_latency_observer,
    percentile,
    record_latency,
    summarize,
)
from voice_agent.transcript import TranscriptLogger, read_transcript


def breakdown(total, *, start=100.0, turn=0.5):
    parts = [
        SimpleNamespace(key="llm_inference", duration_secs=total / 4),
        SimpleNamespace(key="llm_inference", duration_secs=total / 4),
        SimpleNamespace(key="speech_synthesis", duration_secs=total / 2),
    ]
    return SimpleNamespace(
        user_turn_start_time=start, total_secs=total, user_turn_secs=turn, contributions=parts
    )


def test_record_latency_merges_stages_and_skips_greeting(tmp_path):
    log = TranscriptLogger("s1", log_dir=tmp_path)
    record_latency(log, breakdown(1.0, start=None))
    record_latency(log, breakdown(2.0))
    rows = read_transcript(log.path)
    assert len(rows) == 1
    assert rows[0]["latency_secs"] == 2.0 and rows[0]["user_turn_secs"] == 0.5
    assert rows[0]["stages"] == {"llm_inference": 1.0, "speech_synthesis": 1.0}


def test_percentile_nearest_rank():
    assert percentile([float(i) for i in range(1, 11)], 90) == 9.0
    assert percentile([3.0], 90) == 3.0


def test_summarize_and_cli(tmp_path, capsys):
    log = TranscriptLogger("s2", log_dir=tmp_path)
    log.write("user", "xin chào")
    for value in (1.0, 2.0, 3.0):
        record_latency(log, breakdown(value))
    result = summarize([log.path])
    assert result["turns"] == 3 and result["mean"] == 2.0 and result["p90"] == 3.0
    assert sum(result["stages"].values()) == 2.0
    assert main(["latency", str(log.path)]) == 0
    assert "p90" in capsys.readouterr().out


def test_cli_latency_without_measurements(tmp_path, capsys):
    log = TranscriptLogger("s3", log_dir=tmp_path)
    log.write("user", "xin chào")
    assert main(["latency", str(log.path)]) == 1


async def test_observer_measures_from_real_silence(tmp_path):
    from pipecat.frames.frames import BotStartedSpeakingFrame, VADUserStoppedSpeakingFrame
    from pipecat.observers.base_observer import FramePushed
    from pipecat.processors.frame_processor import FrameDirection, FrameProcessor

    log = TranscriptLogger("s4", log_dir=tmp_path)
    observer = make_latency_observer(log)
    source, destination = FrameProcessor(), FrameProcessor()

    async def push(frame):
        await observer.on_push_frame(
            FramePushed(source, destination, frame, FrameDirection.DOWNSTREAM, 0)
        )

    await push(VADUserStoppedSpeakingFrame(stop_secs=0.2, timestamp=time.time()))
    await asyncio.sleep(0.05)
    await push(BotStartedSpeakingFrame())
    await asyncio.sleep(0.05)

    rows = read_transcript(log.path)
    assert len(rows) == 1
    assert 0.24 <= rows[0]["latency_secs"] < 1.0
