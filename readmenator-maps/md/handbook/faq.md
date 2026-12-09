# FAQ

## Does it use an LLM?

No. Parsing is AST + regex and every analysis is deterministic graph work.
Optional local prose via Ollama is off by default.

## Which languages are supported?

C, C++, Python, Go, Rust, JavaScript, TypeScript, Java, C#, Shell, PHP, Dart,
GDScript, Nim, Assembly, Ruby, Swift, Kotlin, Scala, Lua, and Elixir. Unknown
extensions are ignored, not guessed.

## Why are my docs stale?

`readmenator . fresh` explains it: the source fingerprint no longer matches.
Run `readmenator . --rebuild` or `update`.

## Why does the video not render?

It needs PIL and ffmpeg. Without them the pipeline logs a warning and skips
the video; nothing else fails.

## Why is a map truncated?

Maps default to a readable node budget. Use `diagrams --full` or set
`DIAGRAM_FULL_MODE` to include every file with a grown canvas.

## Is my code sent anywhere?

No. See [Privacy](privacy.md).

## Can I customize the look?

Yes. Branding, accents, viewer defaults, map budgets, and injected messages
are in `readmenator.toml`; every map also has a Config button to tweak them
live and copy the TOML back.

## How do I deploy the site?

See [Deploying Pages](deploy-pages.md). Short version:
`readmenator . pages && readmenator . pages-gh --enable --watch`.

## Why AGPL?

ReadMenator is free software: use it, study it, change it, share it. The
AGPL keeps improvements available to everyone who runs the software, which
is the point of doing the engineering in the open.
