"""Метаданные тестового разбиения FLEURS и явная загрузка набора данных."""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from typing import Any

FLEURS_CONFIGS = {"en": "en_us", "ru": "ru_ru"}


@dataclass(frozen=True)
class AudioItem:
    item_id: str
    reference: str
    audio: Any
    audio_seconds: float
    sample_rate: int = 16000


def _stream_fleurs_test(language: str, revision: str | None = None):
    if language not in FLEURS_CONFIGS:
        raise ValueError("язык должен быть 'en' или 'ru'")
    try:
        from datasets import Audio, load_dataset
    except ImportError as exc:
        raise RuntimeError("Установите зависимости из requirements.txt, чтобы скачать FLEURS.") from exc
    kwargs = {"split": "test", "streaming": True}
    if revision:
        kwargs["revision"] = revision
    return load_dataset("google/fleurs", FLEURS_CONFIGS[language], **kwargs).cast_column("audio", Audio(decode=False))


class _TestRows(list):
    """Список записей с общим для трёх запусков отпечатком тестовых данных."""


def load_fleurs_test(language: str, revision: str | None = None):
    if revision is not None:
        return _stream_fleurs_test(language, revision)
    if language not in FLEURS_CONFIGS:
        raise ValueError("язык должен быть 'en' или 'ru'")
    folder = Path("outputs") / "fleurs" / FLEURS_CONFIGS[language]
    index = folder / "index.json"
    if not index.exists():
        folder.mkdir(parents=True, exist_ok=True)
        rows = []
        for i, row in enumerate(_stream_fleurs_test(language)):
            audio = row["audio"]
            data = audio["bytes"] if audio.get("bytes") is not None else Path(audio["path"]).read_bytes()
            name = f"{i}.audio"
            (folder / name).write_bytes(data)
            rows.append({"id": row.get("id", row.get("path", i)), "transcription": row["transcription"],
                         "file": name, "sha256": sha256(data).hexdigest()})
        if not rows:
            raise ValueError("FLEURS test не содержит записей.")
        # Индекс появляется только после получения всего test.
        temp = index.with_suffix(".tmp")
        temp.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        temp.replace(index)
    content = index.read_bytes()
    result = _TestRows()
    for row in json.loads(content):
        path = folder / row["file"]
        audio = {"path": str(path), "sha256": row["sha256"]}
        result.append({"id": row["id"], "transcription": row["transcription"], "audio": audio})
    result._fingerprint = sha256(content).hexdigest()
    return result


def decode_audio(audio: dict[str, Any]) -> tuple[Any, int]:
    """Декодирует запись FLEURS через SoundFile вместо TorchCodec."""
    try:
        import soundfile as sf
    except ImportError as exc:
        raise RuntimeError("Установите soundfile для декодирования аудио FLEURS.") from exc
    source = BytesIO(audio["bytes"]) if audio.get("bytes") is not None else audio["path"]
    if "sha256" in audio:
        data = Path(audio["path"]).read_bytes()
        if sha256(data).hexdigest() != audio["sha256"]:
            raise ValueError(f"Файл кэша повреждён: {audio['path']}")
        source = BytesIO(data)
    samples, sample_rate = sf.read(source, dtype="float32")
    return samples, sample_rate
