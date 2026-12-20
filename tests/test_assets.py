"""The model is downloaded once and the unlock sound ships with the package"""

from pathlib import Path

from gesture_unlock import assets


def test_unlock_sound_is_packaged():
    assert Path(assets.UNLOCK_SOUND).is_file()


def test_model_is_downloaded_only_once(monkeypatch, tmp_path):
    calls = []

    def fake_download(url, path):
        calls.append(url)
        Path(path).touch()

    monkeypatch.setattr(assets, "MODEL_FILE", tmp_path / "model.task")
    monkeypatch.setattr(assets.urllib.request, "urlretrieve", fake_download)
    assets.model_path()
    assets.model_path()
    assert len(calls) == 1
