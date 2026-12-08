"""Python wrapper for the macOS ``nospeaker`` executable."""

from __future__ import annotations

import os
from pathlib import Path
import platform
import shutil
import subprocess
from typing import Sequence


class NoSpeakerError(RuntimeError):
    """Base error raised by the wrapper."""


class NoSpeakerNotFoundError(NoSpeakerError):
    """Raised when no compatible nospeaker executable can be found."""


class NoSpeaker:
    """Run and configure the nospeaker native macOS executable."""

    DEFAULT_URL = (
        "https://github.com/os6/nospeaker/releases/latest/download/nospeaker.zip"
    )

    def __init__(
        self,
        executable: str | os.PathLike[str] | None = None,
    ) -> None:
        if platform.system() != "Darwin":
            raise NoSpeakerError("nospeaker is supported only on macOS")

        candidates: list[Path] = []
        if executable is not None:
            candidates.append(Path(executable).expanduser())

        found = shutil.which("nospeaker")
        if found:
            candidates.insert(0, Path(found))

        candidates.append(Path.home() / ".local" / "bin" / "nospeaker")

        self.executable = next(
            (path for path in candidates if path.is_file()),
            None,
        )

    def require_executable(self) -> Path:
        """Return the executable path or raise a helpful error."""
        if self.executable is None:
            raise NoSpeakerNotFoundError(
                "nospeaker executable not found. Install it or pass executable=..."
            )
        return self.executable

    def run(
        self,
        *arguments: str,
        timeout: float | None = None,
        stdin=None,
        capture_output: bool = False,
    ) -> subprocess.CompletedProcess:
        """Run nospeaker with the supplied command-line arguments."""
        executable = self.require_executable()

        if stdin is not None:
            input_data = None
        else:
            input_data = None

        try:
            return subprocess.run(
                [str(executable), *map(str, arguments)],
                stdin=stdin,
                input=input_data,
                timeout=timeout,
                check=True,
                text=True,
                capture_output=capture_output,
            )
        except subprocess.CalledProcessError as exc:
            raise NoSpeakerError(
                f"nospeaker exited with status {exc.returncode}: "
                f"{exc.stderr or exc.stdout or ''}"
            ) from exc
        except subprocess.TimeoutExpired as exc:
            raise NoSpeakerError("nospeaker execution timed out") from exc
        except PermissionError as exc:
            raise NoSpeakerError(
                f"cannot execute nospeaker at {executable}; check file permissions"
            ) from exc

    def say(
        self,
        text: str,
        *,
        voice: str | None = None,
        external: bool = False,
        timeout: float | None = None,
    ) -> subprocess.CompletedProcess:
        """Speak text through the Mac trackpad haptic motor."""
        args: list[str] = []
        if voice:
            args.extend(["--voice", voice])
        if external:
            args.append("--external")
        args.append(text)
        return self.run(*args, timeout=timeout)

    def sweep(
        self,
        *,
        external: bool = False,
        timeout: float | None = None,
    ) -> subprocess.CompletedProcess:
        """Play the built-in rising-frequency sweep."""
        args = ["--sweep"]
        if external:
            args.append("--external")
        return self.run(*args, timeout=timeout)
