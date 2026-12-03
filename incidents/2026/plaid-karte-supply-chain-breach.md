---
type: Cybersecurity Incident
title: "プレイド／KARTE — 連携資格情報・顧客データの波及"
description: "連携認証情報754社、顧客データ570社等、キャッシュ最大409社"
resource: https://plaid.co.jp/news/20261120/
tags: [japan, "2026", unauthorized-access]
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
incident:
  organization: "株式会社プレイド"
  sector: "analytics-saas"
  jurisdiction: "JP"
  incident_status: "investigating"
  attack_type: "unauthorized-access-and-credential-theft"
  earliest_known_activity: "2026-11-13 未明"
  detected_at: "2026-11-13"
  first_disclosed_at: "2026-11-13"
  latest_public_update: "2026-11-20"
  intrusion_vector: "公開データ取得経路の内部処理の脆弱性から取得した認証情報で管理画面に侵入"
  affected_services: "KARTE"
  data_exposure: "confirmed; cache possible"
  availability_impact: "11月13日から全サービス停止"
  restoration_state: "2027年1月中旬段階再開目標"
  secondary_abuse: "下流での認証情報悪用実績は未確定"
  notification_state: "対象企業への連絡、11月24日から詳細提供予定"
  regulatory_response: "詳細未確認"
  data_sensitivity: "連携秘密情報、行動・顧客データ、連絡先"
  public_record_checked_at: "2026-12-01T15:06:00+09:00"
sources:
  - id: primary
    resource: https://plaid.co.jp/news/20261120/
    title: "調査結果とサービス再開の見通し"
    author: "organization:株式会社プレイド"
  - id: faq
    resource: https://plaid.co.jp/notice/202611-faq/
    title: "KARTE利用者向け案内"
    author: "organization:株式会社プレイド"
---

# プレイド／KARTE — 連携資格情報・顧客データの波及

## 経緯・原因

11月13日未明、公開データ取得経路の処理上の脆弱性が悪用され、取得された認証情報によって管理画面にも不正アクセスが生じた。同日全サービス停止、資格情報無効化と通信遮断。19日までに対象範囲の社内調査を終え、20日に公表した。特定CVEや攻撃者、AI利用は不明。[^primary][^faq]

## 影響の単位と証拠状態

| 区分 | 対象 | 状態 |
| --- | --- | --- |
| 連携顧客データ | 570社 | 漏えい確認 |
| 行動解析情報 | 487社 | 漏えい確認 |
| キャッシュ | 最大409社 | possible |
| 外部サービス連携資格情報 | 754社 | 漏えい確認 |
| KARTE等利用メール | 79,249件 | 漏えい確認 |
| 営業・支援連絡先 | 45,816件 | 漏えい確認 |

企業区分に重複があり合計を企業総数にしない。キャッシュは当時の内容を復元できず個別の読出記録も残っていないため、当時存在し得たデータを対象とする。認証情報の流出は下流への侵入確定を意味しない。[^primary]

## 復旧・保持・財務

終了契約に紐づく情報も運用管理の不備で残存していたと会社が認めた。検証のため当該データを保全し、検証後削除・通知予定。影響企業に詳細を11月24日から順次提供予定。全停止からの段階再開は2027年1月中旬を目標に、設計見直しと第三者検証を予定。11月および停止期間の利用料金は請求しない。費用総額・再開実績・通知完了・規制報告の詳細は未確認。[^primary]

## 防御面と再確認

外部連携鍵の失効を顧客側でも確認できる仕組み、公開経路と管理面の隔離、キャッシュの監査粒度、終了契約の削除証跡を検証する。下流個別発表を上流と重複計上せず、資格情報の取得と悪用の有無を分離する。サービス停止は封じ込めの手段であり、業務復旧や独立検証の完了ではない。

[^primary]: 株式会社プレイド「調査結果とサービス再開の見通し」（2026-11-20）. https://plaid.co.jp/news/20261120/
[^faq]: 株式会社プレイド「KARTE利用者向け案内」（公表日未確認）. https://plaid.co.jp/notice/202611-faq/
