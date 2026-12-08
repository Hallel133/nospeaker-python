import platform

import pytest

from nospeaker_python import NoSpeaker, NoSpeakerNotFoundError


def test_requires_macos(monkeypatch):
    monkeypatch.setattr(platform, "system", lambda: "Linux")
    with pytest.raises(Exception, match="only on macOS"):
        NoSpeaker()


def test_missing_executable_on_macos(monkeypatch, tmp_path):
    monkeypatch.setattr(platform, "system", lambda: "Darwin")
    monkeypatch.setattr("shutil.which", lambda name: None)

    speaker = NoSpeaker(tmp_path / "missing")
    with pytest.raises(NoSpeakerNotFoundError):
        speaker.require_executable()
