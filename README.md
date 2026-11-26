# Webdiff

Browse a local Git repository in a split diff inspired by Neovim's `:DiffviewFileHistory`. Expand a commit in the history panel and select a file. The left pane shows the old version and the right pane shows the new one.

![Side-by-side diff of clock.go above the commit graph](docs/screenshots/history.png)

Both screenshots use a fictional repository called `lunar-clock`. In the example above, the green connector shows where the new block fits. The darker highlights identify the digit that changed in the phase boundary.

## Getting started

Install Git and Python 3.9 or later. From the Webdiff directory, create a virtual environment and install Pygments. Universal Ctags is optional and adds C++ function names to hunk headers.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python webdiff /path/to/repo
```

Open `http://127.0.0.1:8080`. If you omit the repository path, Webdiff uses the current directory. To connect from a phone, bind to the server's LAN address. For example, on a machine with the address `192.168.1.20`, run:

```sh
.venv/bin/python webdiff /path/to/repo --listen 192.168.1.20:8080
```

Run `webdiff --help` for CLI examples or `webdiff --agents` for the agent launch and linking guide. The power button at the far right stops the running instance.

## Reading a diff

- Expand **Uncommitted changes** to see changes relative to `HEAD`, including untracked files that Git does not ignore. Select a file to open its diff.
- Click **ⓘ** beside a commit hash to read its full message. Press `L` to open the selected commit's message and `Esc` to close it.
- Use the arrows at the right edge of a hunk header to reveal unchanged lines above or below the hunk. Click again to collapse them.
- Drag the divider to resize the history panel. The toolbar buttons toggle Git tags and line wrapping.

![Uncommitted station.json changes on a narrow screen](docs/screenshots/working-mobile.png)

## Choosing a comparison

Limit history to a file or directory using a path relative to the repository root:

```sh
.venv/bin/python webdiff /path/to/repo --path clock.go
```

Pass arguments to `git diff` after the first `--`. A second `--` separates Git revisions or options from paths. For example, inspect staged changes to Go files:

```sh
.venv/bin/python webdiff /path/to/repo -- --cached -- '*.go'
```

Review what a branch changed since its common ancestor with main:

```sh
.venv/bin/python webdiff /path/to/repo -- main...feature/calendar
```

Webdiff runs the custom comparison at startup. Patches appear side by side. Other output formats, such as `--stat`, appear as text.
