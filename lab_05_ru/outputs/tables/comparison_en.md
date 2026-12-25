| Модель / ревизия | WER | CER | Аудио, с | Инференс, с | RTF | Устройство / точность | Параметры декодирования | Статус |
|---|---:|---:|---:|---:|---:|---|---|---|
| large-v3-turbo / default | 0.0517 | 0.0222 | 6387.90 | 239.70 | 0.0375 | cuda / float16 | `{"beam_size": 5, "language": "en"}` | завершён |
| nvidia/nemotron-3.5-asr-streaming-0.6b / default | 0.1133 | 0.0632 | 6387.90 | 183.86 | 0.0288 | cuda / float32 | `{"mode": "offline", "target_lang": "en-US"}` | завершён |
| ai-sage/GigaAM-v4 / rnnt | 0.0839 | 0.0481 | 6387.90 | 112.16 | 0.0176 | cuda / float16 | `{"language": "en", "revision": "rnnt"}` | завершён |
