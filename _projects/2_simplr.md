---
layout: page
title: simplr
description: A command-line tool that explains CMake build errors in plain English using a local LLM.
importance: 2
img: assets/img/simplr/card.png
category: "Tools"
---

_Jun 2026_ · [Code on GitHub](https://github.com/attheratefayez/simplr)

C++ build logs are long, and one mistake can produce pages of errors. simplr reads the log, finds the first error and explains how to fix it:

```bash
cmake --build build 2>&1 | simplr
```

- Skips template noise from system headers and lists other unrelated errors separately.
- Understands linker errors, and can explain warnings too.
- Can wrap the build itself, or rebuild whenever a source file changes.
- Runs on a local model through Ollama by default, with the Hugging Face API as an option, and caches explanations.
