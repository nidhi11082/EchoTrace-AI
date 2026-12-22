import pytest
from streamlit.testing.v1 import AppTest

from utils.config import AUDIO, ROOT_DIR
from utils.environment import dataset_folders, model_status, package_versions

PAGES = [
    "dashboard", "audio_analysis", "segment_detection", "feature_explorer",
    "model_performance", "reports", "about",
]


def test_audio_config_is_consistent():
    assert AUDIO.min_duration_s < AUDIO.max_duration_s
    assert 0 < AUDIO.hop_s < AUDIO.window_s  # windows must overlap
    assert AUDIO.hop_length < AUDIO.n_fft


def test_upload_limit_matches_streamlit_config():
    text = (ROOT_DIR / ".streamlit" / "config.toml").read_text(encoding="utf-8")
    assert f"maxUploadSize = {AUDIO.max_file_mb}" in text


def test_missing_package_is_reported():
    assert package_versions(["no-such-package-xyz"]) == {"no-such-package-xyz": None}


def test_model_status_reflects_files(tmp_path):
    present = tmp_path / "a.pt"
    present.write_bytes(b"x")
    status = model_status({"a": present, "b": tmp_path / "b.pt"})
    assert status == {"a": True, "b": False}


def test_dataset_folders(tmp_path):
    (tmp_path / "LA").mkdir()
    (tmp_path / "note.txt").write_text("x")
    assert dataset_folders(tmp_path) == ["LA"]
    assert dataset_folders(tmp_path / "missing") == []


def test_app_starts():
    app = AppTest.from_file(str(ROOT_DIR / "app.py"), default_timeout=30).run()
    assert not app.exception


@pytest.mark.parametrize("page", PAGES)
def test_page_renders(page):
    app = AppTest.from_file(str(ROOT_DIR / "app.py"), default_timeout=30).run()
    app.switch_page(f"pages/{page}.py").run()
    assert not app.exception
