---
type: Corpus Audit
title: 2026年12月1日 既存事案の一次資料再確認（第1バッチ）
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
---

基準HEAD: 6f32d49b9bcf2d346a86fa9613f607ad8c6c39f0。前回の[追加回復](backlog-recovery-part2-2026-12-01.md)に続く。国内104件のまま。旧97件のうち京王電鉄に加えて今回は以下5件の新たな一次公表を確認し反映。旧事案の残91件は再確認完遂していない。

- [idc-frontier-cloud-ransomware.md](../../incidents/2026/idc-frontier-cloud-ransomware.md): OSS脆弱性、最大71社不正照会・最大4件PW改変、206顧客バックアップ取得可能。https://www.idcf.jp/news/topics/20261027001
- [gmo-onamae-desktopcloud-transaction-breach.md](../../incidents/2026/gmo-onamae-desktopcloud-transaction-breach.md): 26,739環境影響可能性、取引不正操作報告、情報公開・補償方針。https://www.onamae.com/news/article/11620 、https://www.onamae.com/news/article/11677/
- [studio-multitenant-credentials-form-breach.md](../../incidents/2026/studio-multitenant-credentials-form-breach.md): クラウド・暗号鍵／フォーム／API認証情報、連名報告受付終了。https://studio.design/ja/whats-new/security-update-202610
- [h2o-retailing-hankyu-multisite-account-breach.md](../../incidents/2026/h2o-retailing-hankyu-multisite-account-breach.md): H2O ID約126万件、予約フォーム6,243件確定・EC等漏えい未確認。https://www.hankyu-dept.co.jp/takarazuka/info/detail/__icsFiles/afieldfile/2026/10/30/takara2026103004.pdf 、https://www.hankyu-dept.co.jp/ooi/info/detail/__icsFiles/afieldfile/2026/11/13/os.pdf 、https://reserve.hankyu-hanshin-dept.co.jp/maintenance
- [sourcenext-membership-api-exfiltration.md](../../incidents/2026/sourcenext-membership-api-exfiltration.md): 会員API最大22,519,960件、11月26日一部機能再開・終了。https://www.sourcenext.com/support/i/2026/1015_1/
- Studio連名報告: https://studio.design/ja/whats-new/unauthorized-access-2026-10-form （11月19日追記確認）。

未完了（確認日据置）：タイムズカーの10月16日第4報は直接取得したが10月23日第5報は403のため全体の照合を保留（https://www.park24.co.jp/news/2026/10/20261023-1.html）。カーセンサーは再開の報道を確認したが一次続報を直接取得できず保留。残る旧事案は優先度順に次回以降確認。既存全件を確認したとはしない。今回の実質差分は個別記録と索引・分析へ反映。自動実行はThyrqelに依存せず、GitHub APIの固定HEAD・非force更新とCIで検証する。
