# インフルエンザ受診アプリ

質問に答えると、合計点からインフルエンザの可能性を判定して結果を表示するアプリです。

## 特徴
- 質問と選択肢（1〜3）を表示して番号で回答
- 質問内容や選択肢をデータベースから取得して表示
- 全質問に回答後、回答内容をSQLiteに保存
- 合計点からインフルエンザの可能性を判定して結果を表示



## 使用技術
- Python
- SQLite
- uv



## 起動方法

### 1. 必要なライブラリをインストール
```bash
pip install -r requirements.txt
```

### 2. データベースを初期化
```bash
uv run init_db.py
```

### 3. アプリを起動
```bash
uv run main.py
```



## ディレクトリ構成
```
.
├─ check_db.py
├─ db.py
├─ init_db.py
├─ logic.py
├─ main.py
├─ README.md
└─ requirements.txt
```
