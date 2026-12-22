# animated-infographic-video

文章を入力に、図解のアニメーション動画（MP4＋GIF）を作るスキル。
手順・品質基準・デザインの型は [SKILL.md](SKILL.md) を参照。

## 使い方

1. 作業ディレクトリを作り、`assets/template.html` を `index.html` としてコピーして、`config` と `cards` を差し替える
2. 作業ディレクトリで `npm install puppeteer-core`（`render.mjs` は作業ディレクトリの `node_modules` から読み込む）
3. 作業ディレクトリで、まず `--preview` で崩れを確かめてから本レンダリングする（標準: 12秒・30fps・1080×1350）

```sh
node <skill-dir>/scripts/render.mjs --preview index.html out 12 30
node <skill-dir>/scripts/render.mjs index.html out 12 30
```

4. 中盤フレームと尺を確認する

```sh
ffmpeg -ss 3 -i out.mp4 -frames:v 1 frame.jpg
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 out.mp4
```

サイズは `WIDTH`/`HEIGHT`（偶数ピクセル）、Dark テーマは `THEME=dark` で変える。テンプレートはカード数と画面比率に合わせて列数と行高を自動で調整する。

前提: Node.js、Chromium（`CHROME_PATH`、なければ Playwright キャッシュまたはシステム導入の Chrome/Chromium）、ffmpeg、Noto Sans CJK JP。
