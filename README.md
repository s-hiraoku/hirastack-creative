# hirastack-creative

動画づくりのスキル集です。開発用のスキル集 [hirastack](https://github.com/s-hiraoku/hirastack) から、開発と関係のない動画のスキルを分けて置いています。

## スキル

- **[animated-infographic-video](skills/animated-infographic-video/SKILL.md)**: 文章・要約・比較・手順をカード図解のアニメーション（MP4 と GIF）にする。カード数・画面比率（4:5 / 16:9 / 9:16 / 1:1）・Light/Dark テーマに対応し、HTML/CSS/SVG を決定論的にレンダリングするので文字が崩れない。
- **[character-mv-video](skills/character-mv-video/SKILL.md)**: キャラクターや被写体のリファレンス画像を基準に、外見の一貫性を保ったマルチカット AI 動画（MV・ショート動画等）の設計・プロンプト作成・生成を行う。
- **[ai-video-frame-fix](skills/ai-video-frame-fix/SKILL.md)**: 生成済み AI 動画の局所的な破綻フレーム（顔・手指・衣装・ロゴ・文字等）だけを、複数コマをグリッドにまとめて画像生成で描き直し、元の動画へ差し戻す仕上げスキル。

## 導入

```bash
claude plugin marketplace add s-hiraoku/hirastack-creative
claude plugin install hirastack-creative@hirastack-creative
```

公式以外の marketplace は自動更新がオフで始まります。一度だけ `/plugin` の **Marketplaces** タブで `hirastack-creative` を選び、**Enable auto-update** を選んでください。手動なら `claude plugin marketplace update hirastack-creative` のあと `claude plugin update hirastack-creative@hirastack-creative` です。

## 前提

| スキル | 必須 | 場合により必要 |
| --- | --- | --- |
| animated-infographic-video | Node.js、`puppeteer-core`（作業ディレクトリに入れる）、Chromium（`CHROME_PATH`、なければ Playwright キャッシュまたはシステム導入の Chrome/Chromium）、ffmpeg | なし |
| character-mv-video | なし（プロンプト設計のみなら外部ツール不要） | 画像生成・動画生成ツール（R2V/I2V）、フレーム検証用の ffmpeg |
| ai-video-frame-fix | Python 3.11 以上、Pillow、`ffmpeg` / `ffprobe` | 画像生成・編集ツール（無ければグリッド画像を書き出して利用者側で描き直す半自動フロー） |

## スキルの検証

CI は Ubuntu で次を確かめます。モデルは呼びません。

- `hirastack skills --root . --evals evals`（commit を固定した hirastack の検査）: 全スキルの frontmatter・相対リンク・plugin.json の列挙・openai.yaml の呼び出し方針と、各スキルの eval ケースの形式
- `scripts/check_manifest.py`: plugin.json が skills/ の全フォルダを挙げ、marketplace.json がこのプラグインだけを載せる
- 同梱スクリプトの構文（`render.mjs`、`frame_fix.py`）

振る舞いの eval（`claude plugin eval`）は CI では回さず、必要なときに手元で実行します。

| スキル | ケース | 確かめること |
| --- | --- | --- |
| animated-infographic-video | infographic-page-is-deterministic | 短い文章から図解ページを書き、`window.render(t)` で時刻ごとに決定論的に描き、外部リソースに依存せず、入力にない主張を足さない |
| animated-infographic-video | list-to-card-animation | 渡したリストを内容ごとに形式を変えたカード図解にし、滑らかな遷移と30fpsで描き、中間フレームで被りを確認する |
| character-mv-video | multicut-prompt-preserves-subject | 指定した尺・比率・テーマ・音声に合わせて、主人公の特徴とモブ分離・秒数付きカット割りを含む貼り付け可能なプロンプトを書き、プレースホルダを残さない |
| character-mv-video | maid-cafe-mv-from-reference | 置いたリファレンス画像（全身＋顔）とメイド喫茶の作例を参考に3秒カットで構成し、特徴を保ってフレームを確認する |
| ai-video-frame-fix | analyze-before-generating | いきなり全編を再生成せず、STEP 1 の解析とブラー区別・正常フレームのリファレンス利用・1 枚部分テスト・fps と音声維持を含む 3 段階計画を書く |
| ai-video-frame-fix | fix-melted-frames-only | 先に解析して破綻区間を特定し、グリッドで一括描き直して差し戻し、修正数と修正率を報告する |

## リリース

plugin は `version` が変わったときだけ再インストールされます。利用者に届けたい変更をマージしたら、`.claude-plugin/plugin.json` の `version` を上げてください。

## 出どころ

3つのスキルは hirastack の PR #23（animated-infographic-video）、#24（character-mv-video）、#25（ai-video-frame-fix）の最新版から移しました。旧版にしかなかったテーマ別の作例（`skills/character-mv-video/examples/`）、animated-infographic-video の README、eval 3件は hirastack の #26 から移しました。作例3つは X の投稿を参考にしていたため、構成だけを残して本文を書き直しました（参考元は各ファイルに記載）。
