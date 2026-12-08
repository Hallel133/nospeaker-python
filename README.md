# nospeaker-python

Python wrapper for [os6/nospeaker](https://github.com/os6/nospeaker): turn a compatible Mac trackpad's haptic motor into a small robotic speaker.

> This project wraps the native macOS executable. It does not replace or reimplement Apple's private trackpad APIs.

## Requirements

- macOS 12 or newer
- A Force Touch trackpad
- Python 3.9+
- The native `nospeaker` executable

## Quick install

Install the native executable:

```sh
curl -fsSL https://raw.githubusercontent.com/os6/nospeaker/main/play.sh | sh
```

Then install this package from GitHub:

```sh
python3 -m pip install git+https://github.com/Hallel133/nospeaker-python.git
```

## CLI usage

```sh
nospeaker-python "hello there"
nospeaker-python --voice Daniel "hello"
nospeaker-python --sweep
nospeaker-python --external "hello"

# Read text from stdin
printf 'hello from python' | nospeaker-python
```

## Python usage

```python
from nospeaker_python import NoSpeaker

speaker = NoSpeaker()

speaker.say("hello there")
speaker.say("hello", voice="Daniel")
speaker.sweep()
```

You can explicitly provide a native executable:

```python
speaker = NoSpeaker("/path/to/nospeaker")
print(speaker.run("--plain", "hello"))
```

## Development

```sh
git clone https://github.com/Hallel133/nospeaker-python
cd nospeaker-python
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e .
pytest
```

## Safety and compatibility

- Use it only on a suitable Mac trackpad and follow the native project's safety guidance.
- `os6/nospeaker` uses macOS private APIs, so macOS updates may break it.
- The native executable is independently maintained and carries its own MIT license.

## License

MIT
