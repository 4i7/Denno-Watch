---
type: Cybersecurity Incident
title: "楽天証券 — テスト環境の顧客情報漏えい"
description: "個人情報約441万件、識別情報のみ約1,198万口座"
resource: https://www.rakuten-sec.co.jp/web/info/info20261117-02.html
tags: [japan, "2026", unauthorized-access]
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
incident:
  organization: "楽天証券株式会社"
  sector: "financial-services"
  jurisdiction: "JP"
  incident_status: "investigating"
  attack_type: "unauthorized-access"
  earliest_known_activity: "2026-11-11（漏えいのおそれの時点）"
  detected_at: "2026-11-16"
  first_disclosed_at: "2026-11-17"
  latest_public_update: "2026-11-24"
  intrusion_vector: "詳細調査中"
  affected_services: "テスト環境"
  data_exposure: "confirmed"
  availability_impact: "アクセス遮断・修正、全面停止未確認"
  restoration_state: "遮断・修正、原因調査中"
  secondary_abuse: "口座不正アクセス・不正取引は11月24日時点で未確認"
  notification_state: "個別通知完了は未確認"
  regulatory_response: "2026-11-19金融庁報告徴求命令受領"
  data_sensitivity: "氏名・連絡先・口座・資産関連情報"
  public_record_checked_at: "2026-12-01T15:06:00+09:00"
sources:
  - id: fsa
    resource: https://www.rakuten-sec.co.jp/web/company/newsrelease/pdf/press2026111901.pdf
    title: "金融庁による報告徴求命令の受領について"
    author: "organization:楽天証券株式会社"
  - id: first
    resource: https://www.rakuten-sec.co.jp/web/info/info20261117-02.html
    title: "情報漏えい可能性の初報"
    author: "organization:楽天証券株式会社"
  - id: second
    resource: https://www.rakuten-sec.co.jp/web/info/info20261124-04.html
    title: "情報漏えい第二報"
    author: "organization:楽天証券株式会社"
---

# 楽天証券 — テスト環境の顧客情報漏えい

## 時系列

11月16日不正アクセスの可能性を検知して遮断・修正、17日初報、24日第二報で漏えい範囲を更新。漏えいのおそれのある時点と初期侵入開始は同一視しない。具体的な初期侵入経路・CVE・攻撃者は未確定。[^first][^second]

## 被害の単位と感度

氏名等を含む情報約441万件（うち口座保有者約322万口座、未開設者約119万件）。申込情報には重複があり得る。部店・顧客コードとログインIDに限る漏えいは約1,198万口座。楽天IDとは別であり、両値を一意の人数に合算しない。商品別資産情報約168万件、申告年収約1.4万件、申告資産約271万件は詳細情報の部分集合。自己申告の年収・資産は選択番号であって具体金額ではない。商品別残高は保有銘柄・取引履歴とは異なる。[^second]

第二報では初報の情報種別に加え、性別、国籍、FAX、入金先口座、申込等の状態やアンケート関連の情報も確認。取引に必要なパスワード、暗証番号等の漏えいおよび本件起因の不正アクセス・不正取引は11月24日時点で確認されていない。将来の悪用不存在を保証するものではない。[^second]

## 規制・事故前統制の補足

11月19日、金融商品取引法56条の2第1項と個人情報保護法146条第1項に基づく金融庁の報告徴求命令を受領。初報では対象顧客の特定完了と個別報告予定、日々ログインする顧客の9割超のパスキー利用を公表した。顧客ログインの統制と非本番環境のデータ防御は別境界。初報の上限は詳細情報約447万口座、識別情報のみ約1,125万口座だった。退会者を含む。[^first][^fsa]

## 復旧・予後

遮断・修正と全原因究明は別段階。抜本的改善を進める方針だが、個々の対策の実装、独立検証、通知完了、財務影響、補償、規制対応の詳細は追跡する。テスト環境への実データ持込み制限、匿名化、申込途中情報の保持期限、データ削除証跡を確認すべきである。既存統制の欠落やAI利用は根拠なしに認定しない。[^first][^second]

[^first]: 楽天証券株式会社「情報漏えい可能性の初報」（2026-11-17）. https://www.rakuten-sec.co.jp/web/info/info20261117-02.html
[^second]: 楽天証券株式会社「情報漏えい第二報」（2026-11-24）. https://www.rakuten-sec.co.jp/web/info/info20261124-04.html

[^fsa]: 楽天証券、金融庁による報告徴求命令の受領について（2026-11-19）. https://www.rakuten-sec.co.jp/web/company/newsrelease/pdf/press2026111901.pdf
