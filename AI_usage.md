# AI Usage Disclosure

## Tools used

- ChatGPT (GPT-6) — used throughout the development of this project.

## What AI was used for

ChatGPT was used as an interactive programming assistant to:
- Explain the problem and help design the duplicate file detection algorithms.
- Explain and assist with the implementation of the baseline and optimized solutions.
- Help identify and resolve implementation issues.
- Explain Docker configuration, non-root execution and resource limits.
- Assist with creating the benchmark dataset and measurement script.
- Help analyse performance measurements and calculate medians, speedup and memory usage.
- Communication with ChatGPT was conducted in Russian, while the project documentation and submitted deliverables were prepared in English.

## AI-assisted project files

The following files were developed with AI assistance:

- `src/baseline.py` — guidance on implementing pairwise file comparison.
- `src/optimized.py` — guidance on file-size grouping, SHA-256 hashing and content verification.
- `src/main.py` — assistance with the command-line interface.
- `benchmark/generate_dataset.py` — assistance with deterministic benchmark dataset generation.
- `benchmark/run_benchmark.sh` — assistance with automating repeated measurements.
- `Dockerfile` — assistance with container configuration, installing GNU time and configuring a non-root user.
- `README.md` — assistance with project documentation.

The code was implemented and adapted by the student with AI guidance.

## Key prompts

Examples of important prompts used during development:

1. "Help me understand how to implement a duplicate file search program using a baseline and an optimized algorithm."
2. "Explain how to optimize duplicate file detection using file-size grouping and SHA-256 hashing."
3. "Help me configure Docker and measure execution time and memory usage for both implementations."

## Student contribution and verification

I worked through the implementation step by step, wrote and adapted the code, and ran the tests myself. I verified that both implementations produced the same duplicate groups. I also built and ran the Docker image in WSL 2, checked non-root execution and resource limits, and performed seven measurements for each implementation.

All reported benchmark results were obtained by running the project on my own computer.

## ChatGPT conversation
The project-related ChatGPT conversations were collected in a dedicated project folder.
https://chatgpt.com/g/g-p-6b1bee9c51848191820148ef7f628ae0-os-project/project
