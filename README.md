# Webdiff

Browse a local Git repository in a split diff inspired by Neovim's `:DiffviewFileHistory`. Expand a commit in the history panel and select a file. The left pane shows the old version and the right pane shows the new one.

![Side-by-side diff of clock.go with an expanded review comment on lines 9-11 above the commit graph](docs/screenshots/history.png)

Both screenshots use a fictional repository called `lunar-clock`. In the example above, the green connector shows where the new block fits. The open Markdown comment on lines 9-11 lists regression cases for the cycle boundary.

## Getting started

Install Git and Python 3.9 or later. From the Webdiff directory, create a virtual environment and install the dependencies. Universal Ctags is optional and adds C++ function names to hunk headers.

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

The server stops after one hour without an HTTP request. A countdown beside the power button shows the remaining idle time. Requests from any tab reset the timer; watching the countdown does not. To allow two hours of inactivity:

```sh
.venv/bin/python webdiff /path/to/repo --timeout 7200
```

Use `--timeout 0` to keep it running until you stop it manually.

## Agent setup

Copy this block into your repository's `AGENTS.md` or `CLAUDE.md`. For a personal Codex default across repositories, use `~/.codex/AGENTS.md`. Adjust the executable path and LAN subnet for your installation.

```markdown
## Showing Git changes

- When I ask to see a diff, a commit, or what changed, open that comparison in Webdiff even if I do not mention Webdiff by name.
- Run `~/devel/webdiff/webdiff --agents` for the launch syntax and direct links. Reuse a matching instance or start one in a persistent session on the serving host's actual 10.43 address. Use port 0 to pick a free port and read the URL from the startup output.
- When I ask for inline review comments, write the findings to a JSON file and pass it with `--comments FILE`. Use `line` for a single line and add an inclusive `end_line` for a block. Use basic Markdown in the JSON `text` field for emphasis, inline code, lists, fenced code blocks, and links. Keep `title` plain text.
- For reviews of existing commits, resolve each revision to its full SHA and anchor each finding to that commit. Start Webdiff with `--commit SHA --comments FILE` and link to `?commit=FULL_SHA`. For a series in the same repository, launch exactly one Webdiff process with one port, one combined comments file, and repeated `--commit SHA` options. Return one base URL for the whole review; all commits are selectable in its history panel. Reserve `-- ...` and the `custom` key for explicitly requested aggregate comparisons.
- Webdiff stops after one hour without an HTTP request by default. Each request resets the timer. For another idle timeout, pass `--timeout SECONDS` before the Git diff separator. Use `--timeout 0` when I ask to keep the server running indefinitely.
- Verify that the direct URL opens the requested comparison, include the clickable link in your reply, and leave the server running for review.
```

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

## Inline review comments

Start Webdiff with `--comments FILE` to display an agent's review beside the code. The file is a UTF-8 JSON array. Use basic Markdown in the JSON `text` field for emphasis, inline code, lists, fenced code blocks, and links. Keep `title` plain text. Use `\n` for line breaks in JSON. For an existing commit, resolve its full SHA (replace `HEAD~1` with the revision to review):

```sh
git -C /path/to/repo rev-parse --verify 'HEAD~1^{commit}'
```

Replace the example hash below with that SHA and save the array as `review.json`:

```json
[
  {
    "commit": "0123456789abcdef0123456789abcdef01234567",
    "path": "clock.go",
    "side": "new",
    "line": 9,
    "end_line": 11,
    "title": "Cover the cycle boundary",
    "text": "**Regression cases** for `Describe`:\n\n- `Describe(-1)` should return `night 28: waning`.\n- `Describe(29)` should return `night 0: waxing`."
  }
]
```

```sh
.venv/bin/python webdiff /path/to/repo --commit HEAD~1 --comments review.json
```

Open the printed URL or share `/?commit=FULL_SHA`. Webdiff opens the first annotated file in the selected commit. For a multi-commit review, put all findings in the same array, keyed by their own commit SHAs. Launch once, for example `webdiff /path/to/repo --commit HEAD~2 --commit HEAD~1 --commit HEAD --comments review.json`, and share the single base URL. Use its repository-relative path and a 1-based source line number. Use `old` for the left pane or `new` for the right. The comparison key is `working`, `custom` for a startup diff, or a full commit hash. For custom patches use the path displayed in the viewer. Comments on folded context appear when you expand it. Comments are loaded at startup. For durable links, anchor them to a commit: edits to the working tree can move line numbers.

Use the speech-bubble toolbar button to show or hide all comments in the current file. Showing all also opens folded context containing a comment.

Annotated files show a comment count in the history panel. Click a highlighted line number to read its notes or click again to collapse them. Add an optional `"title"` string to state a short finding above the explanation.

For a block comment, set `line` to the first source line and `end_line` to the last, inclusive. For example, `"line": 12, "end_line": 16` covers five lines on the specified side. A gutter bar marks the range. Click the first line number to open the comment above the block. Omit `end_line` for single-line notes.
