---
type: Cybersecurity Incident
title: "GoQSystem — 1,694社・4,984,595注文の漏えい"
description: "1,694社、4,984,595注文、4,367,390人分"
resource: https://goq.co.jp/security-incident.html
tags: [japan, "2026", saas, supply-chain]
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
incident:
  organization: "株式会社GoQSystem"
  sector: "ecommerce-saas"
  jurisdiction: "JP"
  incident_status: "recovering"
  attack_type: "unauthorized-access"
  earliest_known_activity: "2026-11-10"
  detected_at: "unknown"
  first_disclosed_at: "2026-11-12"
  latest_public_update: "2026-11-16"
  intrusion_vector: "お問い合わせフォームの脆弱性"
  affected_services: "EC受注管理GoQSystem"
  data_exposure: "confirmed"
  availability_impact: "11月11日一時停止、接続元限定再開"
  restoration_state: "限定再開、管理画面IP制限継続"
  secondary_abuse: "11月12日時点で未確認"
  regulatory_response: "11月13日PPC速報、連名報告受付"
  notification_state: "下流通知進行、全対象完了は未確認"
  public_record_checked_at: "2026-12-01T15:06:00+09:00"
sources:
  - id: first
    resource: https://goq.co.jp/security-incident.html
    title: "不正アクセス第一報"
    author: "organization:株式会社GoQSystem"
  - id: second
    resource: https://goq.co.jp/security-incident-2.html
    title: "対象規模及び今後の対応"
    author: "organization:株式会社GoQSystem"
  - id: third
    resource: https://goq.co.jp/security-incident-3.html
    title: "PPC連名報告第三報"
    author: "organization:株式会社GoQSystem"
  - id: correction
    resource: https://goq.co.jp/security-incident-3-correction.html
    title: "連名報告対象の訂正"
    author: "organization:株式会社GoQSystem"
---

# GoQSystem — 1,694社・4,984,595注文の漏えい

## 経緯

11月10〜11日不正アクセスが発生。11日10:36経路遮断、10:55サービス一時停止、緊急対策後接続元を限定して再開。12日初報で委託注文データの外部持ち出しを確認。13日第二報でお問い合わせフォームの脆弱性悪用を原因とし、当該フォームは削除済みと報告した。店舗側の設定・操作に起因しない。初期侵入の詳細や特定CVEは未確定。[^first][^second]

## 影響と単位

1,694社、4,984,595注文、本人4,367,390名。対象注文は侵害期間より前のものも含む。注文者・配送先の氏名、住所、電話、メール、商品等が対象、カード情報は非保持のため対象外。会社、注文、人の単位を分離し、ECモール・委託元からの発表を重複計上しない。初報では新たな侵入・悪用未確認。具体的な金銭被害、財務損失、補償は不明。[^first][^second]

## 規制・下流対応

11月13日にPPC速報を提出。16日第三報で、希望する委託元の報告を取りまとめる連名報告が可能と説明した。同日の訂正により、当初の1,000件以上との条件を撤回し、1件以上確認された全アカウントを対象とした。受付は法人ではなく契約アカウント単位で、回答期限は11月26日正午とされた。共同報告が実際に提出されたか、全店舗・本人通知が完了したかは未確認。[^third][^correction]

## 復旧と防御

管理画面IP制限の継続と注文データの個別提供を公表。限定再開を全面復旧としない。公開入力機能と受注DBの権限分離、委託先に保存する履歴の最小化、下流注文者と配送先への通知、共同報告対象の訂正伝播を検証する。再発防止の実装、独立検証、規制確報、ECモールへの対応を追跡する。攻撃者・AI利用は公表資料から認定しない。[^second][^third]

[^first]: 株式会社GoQSystem「不正アクセス第一報」（2026-11-12）. https://goq.co.jp/security-incident.html
[^second]: 株式会社GoQSystem「対象規模及び今後の対応」（2026-11-13）. https://goq.co.jp/security-incident-2.html
[^third]: 株式会社GoQSystem「PPC連名報告第三報」（2026-11-16）. https://goq.co.jp/security-incident-3.html
[^correction]: 株式会社GoQSystem「連名報告対象の訂正」（2026-11-16）. https://goq.co.jp/security-incident-3-correction.html
