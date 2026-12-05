# Acme Cloud Suite v3.2 Backend (Demo)

Acme Japan 株式会社のエンタープライズ向け業務自動化プラットフォーム `Acme Cloud Suite v3.2` のバックエンドリポジトリです（汎用デモ用架空プロジェクト）。

## 主要モジュール
- `config/limits.py`: API 制限値・DB接続プール上限・リトライポリシー定義
- `services/batch_sync.py`: 顧客データ夜間・年末バッチ同期ワーカー
- `services/workflow_engine.py`: コアAIワークフロー実行エンジン
- `services/audit_export.py`: 監査ログ CSV エクスポート（同期）
- `services/async_export.py`: 大規模顧客向け非同期チャンク出力
- `services/sso_auth.py`: エンタープライズ SSO（SAML 2.0）認証モジュール
