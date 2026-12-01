---
type: Corpus Audit
title: 2026年12月1日 更新滞留の部分解消
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
---

基準HEAD: d4f1d0d2b12692d8f306062aa5903e39403c1fea。前回監査: [11月28日](status-delta-2026-11-28.md)。国内97件から102件（2026年71→76、過年度26件不変）へ。5件を一次資料に基づき追加、両索引・ルート・分析索引・既存横断分析を同時更新。

- [アララメッセージ — 最大約380社・81,329,467アドレス](../../incidents/2026/arara-message-supply-chain-breach.md) — 重複除外81,329,467メールアドレス（持ち出しのおそれを含む）、最大約713万通の不正送信。根拠: https://www.arara.com/news/info/20261029_arara 、https://www.arara.com/news/info/20261106_arara 、https://www.hitou.or.jp/static/security_incident_20261127
- [プレイド／KARTE — 連携資格情報・顧客データの波及](../../incidents/2026/plaid-karte-supply-chain-breach.md) — 連携認証情報754社、顧客データ570社等、キャッシュ最大409社。根拠: https://plaid.co.jp/news/20261120/ 、https://plaid.co.jp/notice/202611-faq/
- [楽天証券 — テスト環境の顧客情報漏えい](../../incidents/2026/rakuten-securities-test-environment-breach.md) — 個人情報約441万件、識別情報のみ約1,198万口座。根拠: https://www.rakuten-sec.co.jp/web/info/info20261117-02.html 、https://www.rakuten-sec.co.jp/web/info/info20261124-04.html
- [ZOZO — 開発・本番・検証環境の横断侵害](../../incidents/2026/zozo-cross-environment-breach.md) — 本番1人確認、開発最大約594万人・画像最大約45.6万人・WEAR最大2,020人可能性。根拠: https://corp.zozo.com/information/20261127-029115/
- [JERA — 428件の情報流出・電力供給影響なし](../../incidents/2026/jera-information-exfiltration.md) — 428件外部流出確認、発電所運転・電力供給影響なし。根拠: https://www.jera.co.jp/news/notice/20261129_2615 、https://www.jera.co.jp/news/notice/20261130_2616

既存97件の外部一次ソース再確認は未完了（全件未確認として扱い、確認日を変更しない）。京王電鉄続報、NHK文化センター、Cuenote FC、GoQSystem等は未処理。今回の5件を優先する部分回復であり網羅調査ではない。統計的傾向変化は確認不能。攻撃のAI利用を認定しない。構造確認はコミット前の変更ファイル・索引整合確認と、コミット後のCI確認を区別する。
