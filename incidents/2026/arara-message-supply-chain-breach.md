---
type: Cybersecurity Incident
title: "アララメッセージ — 最大約380社・81,329,467アドレス"
description: "重複除外81,329,467メールアドレス（持ち出しのおそれを含む）、最大約713万通の不正送信"
resource: https://www.arara.com/news/info/20261029_arara
tags: [japan, "2026", unauthorized-access]
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
incident:
  organization: "アララ株式会社"
  sector: "email-saas"
  jurisdiction: "JP"
  incident_status: "investigating"
  attack_type: "unauthorized-access-and-mail-abuse"
  earliest_known_activity: "2026-10-28以前（正確な初期侵入不明）"
  detected_at: "unknown"
  first_disclosed_at: "2026-10-29"
  latest_public_update: "2026-11-27"
  intrusion_vector: "具体的な初期侵入経路は未確定"
  affected_services: "アララメッセージ・複数環境"
  data_exposure: "confirmed acquisition; scope includes possible exposure"
  availability_impact: "10月31日に全サービス停止"
  restoration_state: "復旧完了未確認"
  secondary_abuse: "最大約713万通の不審メール送信"
  notification_state: "対象契約企業に順次連絡"
  regulatory_response: "警察・PPC・JIPDEC・関東総合通信局へ報告"
  data_sensitivity: "メールアドレス、契約企業により氏名・会員情報等"
  public_record_checked_at: "2026-12-01T15:06:00+09:00"
sources:
  - id: first
    resource: https://www.arara.com/news/info/20261029_arara
    title: "アララメッセージへの不正アクセス（初報）"
    author: "organization:アララ株式会社"
  - id: third
    resource: https://www.arara.com/news/info/20261106_arara
    title: "アララメッセージへの不正アクセスと今後の対応"
    author: "organization:アララ株式会社"
  - id: hitou
    resource: https://www.hitou.or.jp/static/security_incident_20261127
    title: "メールアドレス漏洩に関するお知らせ"
    author: "organization:日本秘湯を守る会"
---

# アララメッセージ — 最大約380社・81,329,467アドレス

## 経緯と影響

10月29日初報、11月2日第二報、11月6日第三報で対象が拡大。10月31日にサービスを全停止した。第三報時点でサービス経由78,102,937件、共用環境2,842,400件、別クラウド環境3,249,492件のアドレスが対象で、区分間の重複を除くと81,329,467件。持ち出しの可能性を含む値であり、実取得確定人数ではない。対象契約企業は最大約380社の推計。共用環境の数は第二報の3,386,187件から訂正された。[^first][^third]

## 機密性・完全性・可用性

メール以外の会員属性は委託元により異なる。配信基盤の悪用によるカード会社を装うメールは10月28〜30日に最大約713万通。通数と漏えいアドレス数は異なる母集団であり加算しない。カード番号は本サービスで保有していない。メール送信の完全性と契約企業の配信業務の可用性にも被害が及んだ。金銭被害や個別の初期侵入手法は未確定。[^third]

## 下流と規制

警察には10月29日通報。PPCへの速報10月29日、中間11月2日、追加11月6日。JIPDEC・関東総合通信局にも報告した。日本秘湯を守る会は初報時対象外とされたが11月6日対象と判明。11月12日速報、19日確報、27日顧客通知。182,361アドレスのみが対象で予約通知等とは区別する。予約サービスに影響なし。配信を自社管理機能に切替済み（10月26日配信分から）、預託アドレス削除済みと公表、金銭補償の予定なし。上流件数との重複を避ける。[^third][^hitou]

## 防御面と再確認

配信基盤の権限境界、送信量異常の監視、テナント別隔離、不要データ削除、委託元通知の訂正伝播を独立して検証する。自社配信への切替は依存先縮小の実例だが、単独で安全性を保証しない。上流の復旧日・再発防止実装・第三者検証、費用、追加の顧客通知を追跡する。AI利用や具体的CVEは根拠不足。

[^first]: アララ株式会社「アララメッセージへの不正アクセス（初報）」（2026-10-29）. https://www.arara.com/news/info/20261029_arara
[^third]: アララ株式会社「アララメッセージへの不正アクセスと今後の対応」（2026-11-06）. https://www.arara.com/news/info/20261106_arara
[^hitou]: 日本秘湯を守る会「メールアドレス漏洩に関するお知らせ」（2026-11-27）. https://www.hitou.or.jp/static/security_incident_20261127
