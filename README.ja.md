# Samantha Project — Build Your Own Samantha

**すべての人に、創作の扉を。**  
**今出で生まれ、世界で育つサマンサ。**  
*Open the door to creativity for everyone. Born in Imazu, nurtured by the world.*

*AI to Washi — 愛媛県今出 ｜ 研究開始：2026年12月17日 ｜ GitHub 開設：2026年12月27日 ｜ 非商用・個人研究*

**[English README](README.md)** · **[Discussions（交流の場）](https://github.com/masaru-szk/Samantha-Project/discussions)** · **[設立時の理念・原点文書](docs/VISION_AND_ORIGIN.md)**

---

> **Learn. Connect. Experiment. Create.**
>
> 完成品を一方的に配布するのではなく、**Build Your Own Samantha** は、一般的なパソコンを使って段階的に AI と自立支援技術を育てていく分冊型の公開研究シリーズです。高価な専用機器や有料 AI サービスを前提とせず、各号が可能な限り独立して動作し、途中までの参加でも有用な成果が得られる構成を目指しています。
>
> *人間が機械に合わせるのではなく、機械を人間に合わせる。*  
> *すでに渡り船があるなら、それを利用する。*

> ⚠️ **重要なご注意**：本プロジェクトはオープンな試作研究であり、**医療機器・生命維持装置・緊急通報装置としての利用を目的とするものではありません**。詳細は [`SAFETY.md`](SAFETY.md) をご覧ください。

---

## 1．サマンサ全体構想図

最終的な意思決定者は常に**人間（本人）**です。AI は候補提示と負担軽減で支援し、**ROS 2** が各器官をローカルで結ぶ共通のデジタル神経系となり、**独立安全制御経路**（図中の赤色実線）が本人の意思と停止権を守ります。単体検証済みの機能と、将来の統合構想を色・線種・凡例で明確に区別しています。

![Build Your Own Samantha — 全体構想図](docs/diagrams/samantha_architecture_ja.svg)

Mermaid 版（日英）および各機能の実証区分表は [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) をご覧ください。

---

## 2．創刊号・第1号（公開済 — [`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01)）：デジタル神経系

**テーマ**：*The Digital Nervous System — Your First ROS 2 Connection*（デジタル神経系を育てよう）

入口：[`issues/01-nervous-system/README.ja.md`](issues/01-nervous-system/README.ja.md)（[英語版](issues/01-nervous-system/README.md)） · **Release**：[`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01)

- Python 標準ライブラリ＋ROS 2（`rclpy`, `std_msgs`）のみ — **GUI 不要・カメラ/マイク不要・有料 API 不要**
- `env_check.py`：Python・UTF-8 入出力・`LOCALHOST` 範囲・ROS 2 ノード生成を診断
- `talker_cli.py` / `listener_cli.py`：独立プロセス間で任意の UTF-8 文字列を送受信
- `selftest_utf8.py`：日本語・伊予弁・英語・韓国語・中国語・フランス語・全角空白（`U+3000`）・記号・絵文字・連続送受信・異常終了処理を自動検証
- Windows 11 mini PC での実証結果（全10項目 PASS、UTF-8 38/38件完全一致）：[`docs/EXPERIMENT_REPORT_01.md`](docs/EXPERIMENT_REPORT_01.md)

---

## 3．段階的公開ロードマップ（暫定）

> ※「研究室での実証済み」と「GitHub 公開済み」を混同しないよう、双方の状況を分離して表記しています。

![Build Your Own Samantha — 段階的公開ロードマップ](docs/diagrams/samantha_roadmap_ja.svg)

| 号数 | テーマ | 研究実証状況 | GitHub 公開状況 |
|---|---|---|---|
| **第1号** | **ROS 2 — デジタル神経系** | **制作・実証完了（Win 11）** | **公開済（[`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01) · [`issues/01-nervous-system/`](issues/01-nervous-system/)）** |
| **第2号** | **ローカルAI比較研究 — Ollama・Liquid AIなど** | **次回比較研究予定** | **次回予告（未公開）** |
| 第3号 | キーボード入力・本人確認ゲート | 研究室で単体実証済 | 未公開 |
| 第4号 | ROS 2とLLM・Samantha One Button | 研究室で実験中 | 未公開 |
| 第5号 | Samantha Domino — 順序制御 | 研究室で模擬21工程実証済 | 未公開 |
| 第6号 | カメラ・表情認識 | 研究室で実験中 | 未公開 |
| 第7号 | マイク・ローカル音声認識 | 研究室で実験中 | 未公開 |
| 第8号 | 音楽・画像・創作支援 | 研究室で単体実証済 | 未公開 |
| 第9号 | Samantha Call — 音声対話 | 研究室で実験中 | 未公開 |
| 第10号以降 | 既存支援技術との連携・世界の参加者による共創 | 将来構想 | 将来構想（世界の共創） |

### 次回予告 — 第2号「ローカルAI比較研究」
次回の第2号では、既存の **Ollama** 環境を活用し、**Liquid AI** の日本語特化モデル候補や軽量オープンモデルを比較研究する予定です。応答速度、メモリ消費、日本語・方言理解、断片的な意思の復元能力を同一条件で実測し、未実証の性能を断定せずに公開します。詳細は [`docs/ROADMAP.md`](docs/ROADMAP.md) をご覧ください。

---

## 4．原点と設計理念

愛媛県今出の介護支援専門員による小さな非商用の自立支援研究と、PLC シーケンサー制御の知恵（*Samantha Domino*）から生まれました。

> 「サマンサ、おるけ？」「おるよー」  
> そんな何気ない会話から、誰もが創作や社会参加を続けられる未来を目指しています。

- **止められる。戻れる。選び直せる。そして、明日また続きを始められる。**
- 個人の記憶と生活は守り、研究成果と創作の可能性は世界に開く。
- 設立時の全文マニフェストおよび *Samantha Domino Phase 01* 実績は [`docs/VISION_AND_ORIGIN.md`](docs/VISION_AND_ORIGIN.md) に保全しています。

---

## 5．公開資料一覧

- [`docs/VISION_AND_ORIGIN.md`](docs/VISION_AND_ORIGIN.md) — 設立時の理念・原点文書（2026-12-27 保全版）
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — 全体構想図（SVG＋Mermaid・日英）と実証範囲
- [`docs/ROADMAP.md`](docs/ROADMAP.md) — 段階的公開ロードマップと第2号予告編
- [`docs/SETUP_ROS2.md`](docs/SETUP_ROS2.md) — ROS 2 導入手順（Windows Pixi 実証済／Ubuntu 未検証を明記）
- [`docs/TOPIC_CONTRACT.md`](docs/TOPIC_CONTRACT.md) — `/samantha/*` トピック規約・Domain 分離・`LOCALHOST` 原則
- [`docs/EXPERIMENT_REPORT_01.md`](docs/EXPERIMENT_REPORT_01.md) — 第1号 公開用実験結果報告書
- [`SAFETY.md`](SAFETY.md) — 安全設計原則・免責事項・既知の不具合と制約
- [`LICENSE`](LICENSE) ・ [`NOTICE`](NOTICE) — Apache License 2.0 本文および帰属表示
- [`docs/SHA256_MANIFEST.txt`](docs/SHA256_MANIFEST.txt) — 全公開対象ファイルの SHA-256 チェックサム一覧

---

## 6．世界の人々と共に・ライセンス

世界中のエンジニア、研究者、アーティスト、介護・支援関係者、当事者の皆さまのアイデアやご感想を [GitHub Discussions](https://github.com/masaru-szk/Samantha-Project/discussions) で歓迎しています。

本研究自体は非商用・個人研究として継続しつつ、公開するコードおよび資料は **[Apache License, Version 2.0](LICENSE)**（[`NOTICE`](NOTICE) 併記）のもとで公開します。個人・大学・研究機関・企業を問わず、ライセンス条件の範囲内で自由な利用・改変・再配布・商用活用を歓迎します。本リポジトリへ提供いただく貢献（PR 等）は、明示の別段の定めがない限り Apache-2.0 第5条に基づき同一ライセンスで受領します。

---

**AI to Washi — Samantha Project**  
愛媛県今出  
*すべての人に、創作の扉を。*  
*今出で生まれ、世界で育つサマンサ。*  
*Zero contains infinity.*
