# readme-like-counter

README 点赞计数器，每次 push 自动 +1。

<!-- likes:badge -->
[![被 push 了 1 次](https://img.shields.io/badge/%E8%A2%AB%20push%20%E4%BA%86-1%20%E6%AC%A1-ff69b4)](https://github.com/Xendr1a/readme-like-counter)
<!-- /likes:badge -->

数字是静态的：每次 push，workflow 把 `count.txt` +1 并重新生成上面这行 badge。

## 装法

1. **Fork** 这个仓库（或直接把 `count.txt` 和 `.github/workflows/likes.yml` 复制进你自己的仓库）。
2. 打开 **Settings → Actions → General → Workflow permissions**，选 **Read and write permissions**——否则 workflow 没法把 +1 提交回来。
3. （可选）改 `tools/bump.py` 顶部的 `LABEL` / `COLOR` 换文案或颜色。badge 是 shields 静态式，URL 里不含 owner/repo，fork 后无需替换；badge 的点击链接按 `GITHUB_REPOSITORY` 自动指向你的仓库。

之后往仓库 push 任意一次提交，计数就会 +1。

## 用法

没有可执行的命令——push 即点赞。想本地看数字：

```console
$ python3 tools/render.py
♥ 0
[░░░░░░░░] 0 / 100
```

里程碑：100 → 🎉，1000 → 🚀（仅本地 `tools/render.py`，不进 CI）。

## 卸载

删掉 `count.txt` 和 `.github/workflows/likes.yml`，计数就停；不想显示就删 README 顶部的 badge 区块（`<!-- likes:badge -->` 到 `<!-- /likes:badge -->` 之间的那行）。

## 行为边界

- 全部逻辑是一个 workflow + 一个 txt，没有服务端，不依赖任何外部接口的实时查询。
- workflow 提交信息带 `[skip likes]`，加上 `if:` 里的 actor 判断，杜绝自我循环；`concurrency` 分组让同一分支的并发 push 串行执行，避免丢更新。
- badge 是 shields 静态徽章，数字 N 写死在 URL 里（中文经 URL 编码）。
- 想用 shields 动态式（`/github/...`）才需要替换 URL 里的 owner/repo。

## License

MIT，见 [LICENSE](LICENSE)。

> English: [README.md](README.md)
