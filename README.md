# 📊 アクティビスト・アナリスト追跡ダッシュボード

日本株のアクティビスト動向とアナリストレーティングを自動収集・可視化するWebダッシュボード

## 🌟 特徴

- ✅ **完全無料** - GitHub Pagesで永久無料ホスティング
- ✅ **自動更新** - 毎営業日朝7時に自動更新
- ✅ **Web閲覧** - どのデバイスからでもアクセス可能
- ✅ **EDINET連携** - 金融庁の公式データを自動取得
- ✅ **レスポンシブ** - スマホでも見やすいデザイン

## 🚀 セットアップ（15分で完成）

### 1. GitHubリポジトリを作成

```bash
# ローカルでプロジェクトを初期化
cd activist-tracker
git init
git add .
git commit -m "Initial commit"

# GitHubに新しいリポジトリを作成してプッシュ
git remote add origin https://github.com/YOUR_USERNAME/activist-tracker.git
git branch -M main
git push -u origin main
```

### 2. GitHub Pagesを有効化

1. GitHubのリポジトリページへ
2. `Settings` → `Pages`
3. Source: `Deploy from a branch`
4. Branch: `main` / Folder: `/docs`
5. `Save`

**5分後、あなたのダッシュボードが公開されます！**
→ `https://YOUR_USERNAME.github.io/activist-tracker/`

### 3. 初回データ取得（ローカルで実行）

```bash
# 依存関係をインストール
pip install -r requirements.txt

# データディレクトリ作成
mkdir -p data docs

# EDINETからデータ取得
python scripts/fetch_edinet.py

# HTMLダッシュボード生成
python scripts/generate_html.py

# GitHubにプッシュ
git add .
git commit -m "Initial data"
git push
```

### 4. 自動更新の確認

GitHub Actionsが有効になっていることを確認：
1. リポジトリの `Actions` タブ
2. "Update Activist Tracker" ワークフローを確認
3. 毎朝7時（JST）に自動実行される

手動で今すぐ実行したい場合：
1. `Actions` タブ
2. "Update Activist Tracker" をクリック
3. `Run workflow` → `Run workflow`

## 📝 アナリストレーティングの追加方法

### 方法1: 手動で追加（推奨）

```bash
# Pythonインタラクティブシェルで
python

>>> from scripts.fetch_ratings import ManualRatingInput
>>> manual = ManualRatingInput()
>>> manual.add_rating(
...     code='6814',           # 銘柄コード
...     analyst='野村證券',     # アナリスト名
...     rating='買い',          # レーティング
...     target_price=9500,     # 目標株価
...     date='2026-02-10'      # 発表日（省略可）
... )
>>> exit()

# GitHubにプッシュ
git add data/manual_ratings.json
git commit -m "Add rating"
git push
```

### 方法2: JSONファイルを直接編集

`data/manual_ratings.json` を編集：

```json
{
  "ratings": [
    {
      "code": "6814",
      "date": "2026-02-10",
      "analyst": "野村證券",
      "rating": "買い",
      "target_price": 9500,
      "added_at": "2026-02-10T10:30:00"
    }
  ]
}
```

## 📂 ディレクトリ構成

```
activist-tracker/
├── .github/
│   └── workflows/
│       └── update.yml          # 自動更新設定
├── scripts/
│   ├── fetch_edinet.py         # EDINET API連携
│   ├── fetch_ratings.py        # レーティング管理
│   └── generate_html.py        # HTML生成
├── data/
│   ├── activist_data.json      # アクティビストデータ
│   └── manual_ratings.json     # レーティングデータ
├── docs/
│   └── index.html              # 公開ダッシュボード
├── requirements.txt
└── README.md
```

## 🎨 カスタマイズ

### 更新時刻の変更

`.github/workflows/update.yml` の `cron` を変更：

```yaml
# 毎朝9時（JST）に変更する場合
- cron: '0 0 * * 0-4'  # UTC 0:00 = JST 9:00
```

### デザインの変更

`scripts/generate_html.py` の `<style>` セクションを編集

### データの保持期間

デフォルトは過去5営業日。変更する場合：

```python
# scripts/fetch_edinet.py の54行目
activists = fetcher.fetch_recent_activists(days=10)  # 10日に変更
```

## 🔧 トラブルシューティング

### GitHub Actionsが動かない

1. `Actions` タブで権限を確認
2. Settings → Actions → General
3. "Workflow permissions" を "Read and write permissions" に変更

### ダッシュボードが表示されない

1. `docs/index.html` が存在するか確認
2. GitHub Pages の設定を再確認
3. 5-10分待つ（反映に時間がかかる場合あり）

### データが取得できない

```bash
# ローカルで確認
python scripts/fetch_edinet.py

# エラーが出る場合、Pythonバージョンを確認
python --version  # 3.8以上が必要
```

## 🚀 今後の拡張アイデア

- [ ] 空売り残高の追跡
- [ ] 株価チャートの統合
- [ ] メール通知機能
- [ ] 銘柄別のフィルタリング
- [ ] アクティビストの勝率分析
- [ ] 目標株価と実績の比較

## 📄 ライセンス

MIT License - 自由に改変・利用可能

## ⚠️ 免責事項

- 本ツールは情報提供のみを目的としています
- 投資判断は自己責任でお願いします
- データの正確性は保証しません
- EDINET APIの利用規約を遵守してください

## 📞 サポート

質問・改善提案は Issue で受け付けています
