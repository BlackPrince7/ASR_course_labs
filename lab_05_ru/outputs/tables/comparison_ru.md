| Модель / ревизия | WER | CER | Аудио, с | Инференс, с | RTF | Устройство / точность | Параметры декодирования | Статус |
|---|---:|---:|---:|---:|---:|---|---|---|
| large-v3-turbo / default | 0.0533 | 0.0147 | 8993.82 | 346.05 | 0.0385 | cuda / float16 | `{"beam_size": 5, "language": "ru"}` | завершён |
| nvidia/nemotron-3.5-asr-streaming-0.6b / default | 0.1378 | 0.0562 | 8993.82 | 240.09 | 0.0267 | cuda / float32 | `{"mode": "offline", "target_lang": "ru-RU"}` | завершён |
| ai-sage/GigaAM-v4 / rnnt | 0.0803 | 0.0441 | 8993.82 | 181.97 | 0.0202 | cuda / float16 | `{"language": "ru", "revision": "rnnt"}` | завершён |
