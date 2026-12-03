---
type: Cybersecurity Incident
title: "ユミルリンク／Cuenote FC — 延べ47,864,147件の外部取得"
description: "49システム、延べ47,864,147件、セッション悪用"
resource: https://www.cuenote.jp/information/news/unauthorizedaccess.html
tags: [japan, "2026", saas, supply-chain]
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
incident:
  organization: "ユミルリンク株式会社"
  sector: "email-saas"
  jurisdiction: "JP"
  incident_status: "recovering"
  attack_type: "unauthorized-access-and-session-abuse"
  earliest_known_activity: "unknown"
  detected_at: "2026-10-16 06:49 JST"
  first_disclosed_at: "2026-10-19"
  latest_public_update: "2026-11-11"
  intrusion_vector: "プログラム脆弱性・内部横展開・窃取セッションの悪用"
  affected_services: "Cuenote FC専用ASP、Cuenote BASE"
  data_exposure: "confirmed FC; BASE 190 records, access details under investigation"
  availability_impact: "一部専用ASPとBASE停止、他は正常稼働"
  restoration_state: "安全対策実施、最終フォレンジック継続"
  secondary_abuse: "unknown"
  regulatory_response: "警察、PPC、JIPDECへ報告、IPA手続き中"
  notification_state: "下流通知進行、全対象完了は未確認"
  public_record_checked_at: "2026-12-01T15:06:00+09:00"
sources:
  - id: first
    resource: https://www.cuenote.jp/information/news/unauthorizedaccess.html
    title: "不正アクセス第一報"
    author: "organization:ユミルリンク株式会社"
  - id: third
    resource: https://www.ymir.co.jp/info/ymir-information20261111.html
    title: "不正アクセス第三報"
    author: "organization:ユミルリンク株式会社"
  - id: peach
    resource: https://www.flypeach.com/application/files/3617/9515/4415/20261120_INFO_JP.pdf
    title: "メールアドレス等の漏えい"
    author: "organization:Peach Aviation株式会社"
---

# ユミルリンク／Cuenote FC — 延べ47,864,147件の外部取得

## 時系列・侵害境界

10月16日06:49に運用管理アカウントの異常を検知、10:10通信遮断、20:46修正パッチを全基盤へ適用。17日に不正プログラムを確認したサーバを隔離し、18日に共通保守・QAアカウントの削除開始と接続元IP制限を実施。19日初報、26日第二報、11月11日第三報。初報で4システム、第二報で45システム追加。25日のログ解析では42システムでセッション悪用によるデータ出力を特定した。初期侵入時刻と具体的CVEは未確定。[^first][^third]

会社はプログラム脆弱性からの内部侵入・横展開と、取得されたセッション情報を使った正規出力機能の悪用を区別した。後者は正規管理操作に似ており、セッション監査で判明。防御上は初期侵入対策だけでなく、セッション失効、共有特権の廃止、正規大量取得操作の監査が重要。[^third]

## データ被害

専用ASP49システムの配信先情報は第二報の最大延べ約5,162万件から、ログ・DB突合後に延べ47,864,147件へ訂正。メールアドレス、会員ID30,500,167件、氏名6,665,055件、ハッシュ化パスワード226,158件、閉鎖済顧客サービスの認証情報420,419件等を含む。属性別件数は同一レコードと重複するため合算不可。一意人数ではない。BASEの190件は契約者情報が閲覧可能になった事案で、個々の取得証拠は調査中。決済情報流出は未確認。その他6サービスは不正アクセス・漏えいなしと会社が報告。[^third]

## 下流・復旧・規制

Peachは11月20日、旅程・連絡先等8,997,106件の漏えいを公表。予約・航空機運航に影響なし、返金フォーム停止に対し代替運用を用意、PPC報告済み、同日から個別通知。カード・旅券情報は対象外、二次被害未確認。上流延べ件数に加算しない。[^peach]

提供者は10月19日に警察・PPCへ報告。第三報で一部専用ASPとBASEを除き正常稼働、全サーバのスキャンとIP制限を実施済みと説明。最終外部フォレンジック、業績影響は継続調査。MFA前提の特権ゲートウェイ、定期第三者診断、AIを利用するコードレビューは今後の対策であり独立検証済みではない。攻撃側のAI利用証拠ではない。[^third]

[^first]: ユミルリンク株式会社「不正アクセス第一報」（2026-10-19）. https://www.cuenote.jp/information/news/unauthorizedaccess.html
[^third]: ユミルリンク株式会社「不正アクセス第三報」（2026-11-11）. https://www.ymir.co.jp/info/ymir-information20261111.html
[^peach]: Peach Aviation株式会社「メールアドレス等の漏えい」（2026-11-20）. https://www.flypeach.com/application/files/3617/9515/4415/20261120_INFO_JP.pdf
