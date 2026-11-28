# readme-like-counter

> 中文说明：[README.zh-CN.md](README.zh-CN.md)

Adds one to the badge at the top of your README on every push.

<!-- likes:badge -->
[![被 push 了 4 次](https://img.shields.io/badge/%E8%A2%AB%20push%20%E4%BA%86-4%20%E6%AC%A1-ff69b4)](https://github.com/Xendr1a/readme-like-counter)
<!-- /likes:badge -->

## Install

1. Fork this repository, or copy `count.txt`, `.github/workflows/likes.yml` and `tools/bump.py` into your own repo. The workflow runs `python3 tools/bump.py`, so the script is required; `tools/render.py` is only for the local ASCII view.
2. Open **Settings → Actions → General → Workflow permissions** and pick **Read and write permissions**, otherwise the workflow cannot commit the increment back.

Then push any commit and the counter goes up. Optional ASCII view, locally:

```console
$ python3 tools/render.py
♥ 0
[░░░░░░░░] 0 / 100
```

## How it works

One workflow and one text file, no server. `count.txt` holds the integer; on `on: push` the workflow reads it, adds one, writes it back, and regenerates the badge line at the top of README with `tools/bump.py` before committing and pushing.

`tools/bump.py` rewrites the badge between the `<!-- likes:badge -->` and `<!-- /likes:badge -->` markers in your README — keep both lines or the script exits with an error. The commit message carries `[skip likes]` and the job also checks the actor, so the workflow never triggers itself. A `concurrency` group serialises pushes on the same branch so no increment is lost. The badge is a static shields image with the number in the URL — no external API is queried.

## Uninstall

Delete `.github/workflows/likes.yml` and `count.txt`, then remove the badge line from README.

## Known limits

- The repository must allow Actions write access, or the workflow cannot push the increment.
- The badge number is static: only the workflow updates it, so editing `count.txt` does not refresh the badge by itself.
