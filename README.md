# AI VTuber System (`lainllm.py`)

## 概要
このプロジェクトは、音声入力・会話生成・音声出力を連動させた個人制作の AI VTuber システムです。  
ユーザーの発話をマイクから録音し、音声認識によってテキスト化した後、LLM がキャラクターとして応答を生成します。  
生成したテキストは TTS によって音声化され、さらに RVC によってキャラクターボイスへ変換されます。  
拡張構成として、VTube Studio と連携して Live2D モデルの動作やモーション再生も行います。

---

## 主な機能
- マイク音声の録音
- 音声認識（STT）
- LLM による会話生成
- TTS による音声合成
- RVC によるボイス変換
- （拡張）VTube Studio との連携(LLMとの連携はまだ)
- （拡張）モーション再生・キャラクター動作制御（A S D Z Cのキーで動きがあります）

---

## システム構成
以下の流れで動作します。

1. ユーザーの音声を録音
2. 音声認識で文字起こし
3. LLM に会話文を生成させる
4. TTS で音声ファイルを作成
5. RVC でキャラクターの声に変換
6. 音声を再生
7. （必要に応じて）VTube Studio に動作を送る

---

## 使用技術
- Python
- Groq API
- 音声認識（STT）
- TTS（音声合成）
- RVC（Retrieval-based Voice Conversion）
- Live2D Cubism
- VTube Studio

---

## 必要環境

### ソフトウェア
以下のソフトウェアが必要です。

- Python 3.10 以上
- VTube Studio（動作制御を行う場合）
- Applio（TTS / RVC 実行環境）
- RVC 学習済みモデル（`.pth` と `.index`）
- （任意）Live2D Cubism Editor（モーション制作時）

---

## Python ライブラリのインストール

以下をインストールしてください。

```bash
pip install -r requirements.txt
``
## 外部環境について
本プロジェクトでは TTS / RVC の実行に Applio を利用しています。  
Applio 本体は各自でインストールしてください。

また、RVC に必要な学習済みモデル (`.pth`) とインデックスファイル (`.index`) はリポジトリには含めておらず、別途配布します。  
受け取ったファイルを Applio の指定ディレクトリに配置した上でご利用ください。
``