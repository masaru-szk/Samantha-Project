# 第1号：デジタル神経系 — 最初の ROS 2 通信

**[English Version](README.md)** · **Release**：[`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01)

> *Build Your Own Samantha — 今出で生まれ、世界で育つサマンサ。*

---

## 1．第1号の目的

AI・カメラ・マイク・創作支援ツールをつなぐ前に、まず必要なのは「独立したプログラム同士が安全に文字をやり取りできる**デジタル神経系**」です。

第1号では、以下の3ステップで自分のパソコン上に最初の神経系を作ります。

1. 実行環境の診断（`env_check.py`）
2. 多言語 UTF-8 通信・連続送受信・異常系停止の自動検証（`selftest_utf8.py`）
3. 2つの端末を使った任意の文字列のリアルタイム送受信（`talker_cli.py` と `listener_cli.py`）

### 第1号で「不要なもの」
- GUI ライブラリ（PyQt6 など）
- カメラ・マイク・専用スイッチなどの外部機器
- 有料 AI サービスや API キー
- OS の恒久的な環境変数変更

---

## 2．収録ファイル一覧

| ファイル | 役割 | 依存ライブラリ |
|---|---|---|
| [`env_check.py`](env_check.py) | Python・UTF-8入出力・`LOCALHOST`設定・ASCIIログパス・`rclpy`ノード生成/破棄を診断 | Python標準ライブラリ＋`rclpy`＋`std_msgs` |
| [`talker_cli.py`](talker_cli.py) | 任意のUTF-8文字列を `/samantha/text` へ送信（対話モード／`--message`単発送信） | Python標準ライブラリ＋`rclpy`＋`std_msgs` |
| [`listener_cli.py`](listener_cli.py) | `/samantha/text` を受信・表示（`--show-hex`／`--jsonl`出力対応） | Python標準ライブラリ＋`rclpy`＋`std_msgs` |
| [`selftest_utf8.py`](selftest_utf8.py) | 日本語・伊予弁・英語・韓国語・中国語・フランス語・全角空白（`U+3000`）・記号・絵文字・25件連続送受信・異常終了処理・残存プロセス0を別プロセス通信で自動検証 | Python標準ライブラリ＋`rclpy`＋`std_msgs` |
| [`run_windows_pixi.ps1`](run_windows_pixi.ps1) | Windows Pixi 環境用の汎用起動ヘルパー（子プロセス限定で環境変数設定、パス固定なし） | PowerShell＋Pixi ROS 2 |

---

## 3．クイックスタート

ROS 2 の導入手順は [`docs/SETUP_ROS2.md`](../../docs/SETUP_ROS2.md) を参照してください。

### ステップ1：環境診断
**Windows 11（Pixi ROS 2・実証済み環境）：**
```powershell
$env:ROS2_PIXI_DIR = "C:\ros2\lyrical"
$env:PIXI_EXE = "C:\ros2\tools\pixi.exe"
.\run_windows_pixi.ps1 -Script env_check.py
```

**Ubuntu Linux（標準 ROS 2・開発元では未検証）：**
```bash
source /opt/ros/<distro>/setup.bash
export ROS_DOMAIN_ID=42 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST ROS_STATIC_PEERS=""
python3 -B env_check.py
```

末尾に `Overall  : READY` と表示されれば準備完了です。

### ステップ2：自動検証テストの実行
```powershell
.\run_windows_pixi.ps1 -Script selftest_utf8.py
```
別プロセスで送信ノード・受信ノードを立ち上げ、多言語12件のUTF-8バイト完全一致、25件連続送受信、異常系（不正トピック拒否・非LOCALHOST遮断・未接続タイムアウト・受信強制終了・CLI往復）と残存プロセス0を自動検証します。

末尾に `Overall Self-Test: PASS` と表示されれば成功です。

### ステップ3：2つの端末で自由に文字を送ってみよう
**端末1（受信側）：**
```powershell
.\run_windows_pixi.ps1 -Script listener_cli.py -ScriptArgs "--show-hex"
```

**端末2（送信側）：**
```powershell
.\run_windows_pixi.ps1 -Script talker_cli.py -ScriptArgs "--show-hex"
```

日本語（`ありがとう`、`おるけ？`）、英語（`Born in Imazu`）、韓国語（`안녕하세요`）、全角空白（`今出　愛媛`）など好きな文字を入力して Enter を押すと、端末1へリアルタイムに届きます。終了するときは `/quit` または `Ctrl+C` で安全に停止できます。

---

## 4．安全設計と実証報告

- `talker_cli.py` / `listener_cli.py` は既定で `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`（かつ `ROS_STATIC_PEERS` 空）でないと安全停止します。
- 免責事項・既知の不具合は [`SAFETY.md`](../../SAFETY.md)、Windows mini PC での実測結果は [`docs/EXPERIMENT_REPORT_01.md`](../../docs/EXPERIMENT_REPORT_01.md) をご覧ください。

---

## 5．次回予告 — 第2号「ローカルAI比較研究」

第2号では、既存の **Ollama** 環境を活用し、**Liquid AI** の日本語特化モデル候補や軽量オープンモデルを比較研究する予定です。応答速度、メモリ消費、日本語・方言理解、断片的な意思の復元能力を同一条件で測定し、未実証の性能を断定せず正直に公開します。詳細は [`docs/ROADMAP.md`](../../docs/ROADMAP.md) をご覧ください。
