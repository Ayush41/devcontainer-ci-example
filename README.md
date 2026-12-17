# devcontainer-ci-example

Run the same dev container on your machine and in CI, so "works on my machine" and "passes in CI" mean the same thing.

[![CI](https://github.com/Ayush41/devcontainer-ci-example/actions/workflows/ci.yml/badge.svg)](https://github.com/Ayush41/devcontainer-ci-example/actions/workflows/ci.yml)

A small Python project that demonstrates how to:

- define a development environment once, in a [dev container](https://containers.dev)
- build that container in GitHub Actions with the [`devcontainers/ci`](https://github.com/devcontainers/ci) action
- run lint and tests **inside** the container
- reuse a registry cache between runs, and publish the image to GitHub Container Registry only from `main`

The application code is intentionally tiny. The point of this repository is the pipeline.

## How it works

```
push / pull request
        |
        v
  GitHub Actions runner
        |  checkout
        |  (log in to ghcr.io on pushes to main)
        v
  devcontainers/ci action
        |  build .devcontainer/Dockerfile  (cache: previously pushed image)
        |  run:  ruff check .  &&  python -m pytest -q   <-- inside the container
        |  push image to ghcr.io            (main branch only)
        v
  pass / fail
```

A test (`test_runs_inside_the_dev_container`) fails if the tests run outside the container, so a green run shows they executed inside it.

## Repository layout

| Path | Purpose |
|---|---|
| `.devcontainer/` | Dev container definition (`devcontainer.json`, `Dockerfile`) |
| `.github/workflows/ci.yml` | Build the container, lint, test, and publish on `main` |
| `.github/dependabot.yml` | Weekly updates for actions, Python packages and the base image |
| `src/`, `tests/` | The example app and its tests |
| `requirements.txt` | Tools installed into the image (`pytest`, `ruff`) |

## Run it locally

### In VS Code
1. Install Docker and the [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) extension.
2. Open this folder and run **Dev Containers: Reopen in Container** from the Command Palette.
3. In the terminal inside the container:
   ```bash
   ruff check .
   python -m pytest -q
   ```

### With the dev container CLI (works in any CI)
```bash
npm install -g @devcontainers/cli
devcontainer up --workspace-folder .
devcontainer exec --workspace-folder . sh -c "ruff check . && python -m pytest -q"
```

Running `python -m pytest -q` outside the container makes `test_runs_inside_the_dev_container` fail. That is intended.

## The workflow

See [`.github/workflows/ci.yml`](.github/workflows/ci.yml). The key options of the `devcontainers/ci` step:

| Option | What it does here |
|---|---|
| `imageName` | Where the image is pushed (`ghcr.io/ayush41/devcontainer-ci-example`; registry paths must be lowercase) |
| `cacheFrom` | Reuses layers from the last pushed image |
| `push: filter` with `refFilterForPush` and `eventFilterForPush` | Pushes only on `push` events to `main`, never from pull requests |
| `runCmd` | The commands that run inside the container |

## Results

Fill these in from your own Actions history. Do not estimate.

| Measurement | Value |
|---|---|
| First run (nothing cached) | TODO: minutes and seconds, with a link to the run |
| Later run (cache used) | TODO: minutes and seconds, with a link to the run |
| Pull request where a test failed on purpose | TODO: link |

## Limitations
- Only GitHub Actions is tested. The same dev container can be used from other CI systems through the dev container CLI, but that is not tested here.
- The image is published to GitHub Container Registry. Make the package public if you want others to use the cache.

## License
MIT. See [LICENSE](LICENSE).
