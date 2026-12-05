---
type: Cybersecurity Incident
title: "楽天証券 — テスト環境の顧客情報漏えい"
description: "個人情報約441万件、識別情報のみ約1,198万口座"
resource: https://www.rakuten-sec.co.jp/web/info/info20261117-02.html
tags: [japan, "2026", unauthorized-access]
status: draft
generated: { by: openai/gpt-6.2, at: "2026-12-05T09:41:55+09:00" }
incident:
  organization: "楽天証券株式会社"
  sector: "financial-services"
  jurisdiction: "JP"
  incident_status: "investigating"
  attack_type: "unauthorized-access"
  earliest_known_activity: "2026-10-27"
  detected_at: "2026-11-16"
  first_disclosed_at: "2026-11-17"
  latest_public_update: "2026-12-04"
  intrusion_vector: "STG環境の外部業者提供APIへのSQLインジェクション、WAF非経由通信の遮断設定漏れ"
  affected_services: "テスト環境"
  data_exposure: "confirmed"
  availability_impact: "STG全サーバ停止、本番サービス全面停止は未確認"
  restoration_state: "STG隔離、全システム再点検実施、調査継続"
  secondary_abuse: "口座不正アクセス・不正取引は12月4日時点で未確認"
  notification_state: "11月17日から個別周知、完了は未確認"
  regulatory_response: "2026-11-19金融庁報告徴求命令受領"
  data_sensitivity: "氏名・連絡先・口座・資産関連情報"
  public_record_checked_at: "2026-12-05T09:41:55+09:00"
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
  - id: third
    resource: https://www.rakuten-sec.co.jp/web/info/info20261204-02.html
    title: "情報漏えい第三報"
    author: "organization:楽天証券株式会社"
---

# 楽天証券 — テスト環境の顧客情報漏えい

## 時系列

12月4日の第三報で、10月27日の外部APIへの不正アクセス、11月8日の内部侵入、11月11日および15〜16日の外部取得、16日の検知とSTG全サーバ停止が確認された。17日初報、24日第二報。CVE・攻撃者・AI利用は未公表。[^first][^second][^third]

## 被害の単位と感度

氏名等を含む情報約441万件（うち口座保有者約322万口座、未開設者約119万件）。申込情報には重複があり得る。部店・顧客コードとログインIDに限る漏えいは約1,198万口座。楽天IDとは別であり、両値を一意の人数に合算しない。商品別資産情報約168万件、申告年収約1.4万件、申告資産約271万件は詳細情報の部分集合。自己申告の年収・資産は選択番号であって具体金額ではない。商品別残高は保有銘柄・取引履歴とは異なる。[^second]

第二報では初報の情報種別に加え、性別、国籍、FAX、入金先口座、申込等の状態やアンケート関連の情報も確認。取引に必要なパスワード、暗証番号等の漏えいおよび本件起因の不正アクセス・不正取引は11月24日時点で確認されていない。第三報でも漏えい範囲は変更されず、口座への不正アクセス・不正取引、本番基幹DBへの侵入・持ち出しは未確認。将来の悪用不存在を保証するものではない。[^second][^third]

## 規制・事故前統制の補足

11月19日、金融商品取引法56条の2第1項と個人情報保護法146条第1項に基づく金融庁の報告徴求命令を受領。初報では対象顧客の特定完了と個別報告予定、日々ログインする顧客の9割超のパスキー利用を公表した。顧客ログインの統制と非本番環境のデータ防御は別境界。初報の上限は詳細情報約447万口座、識別情報のみ約1,125万口座だった。退会者を含む。[^first][^fsa]

## 技術的原因と防御境界

第三報では、STGの一部でWAFを通らない通信を拒否する設定が欠落し、外部事業者提供APIのSQLインジェクションが悪用されたと説明された。DB更新前後の結果・性能比較のため非マスキング本番データを使用し、必要な例外申請が行われなかった。[^third]

WAF導入や例外申請制度の存在だけでは防御を保証しない。実データを必要とする試験では、外部到達性の排除、経路の強制、必要データの限定、実際の拒否動作の検証を比較する価値がある。これは分析上の提案であり、個々の対策の実装・効果は未確認。顧客のパスキーはこのデータ保管境界の代替にならない。

## 復旧・予後

11月16日の隔離後、新たな漏えいは発生していないと同社は報告。11月20〜25日に全システムを再点検し、全環境のリアルタイム監視導入とフォレンジックを進めている。隔離後の観測は防御実績の一部だが、独立検証や恒久対策完了ではない。資産被害が本件に起因する場合は個別補償を検討する方針であり、補償実績ではない。公式サイトから取引・出金の一時停止を設定できる。不審な連絡のリンクや情報要求には応じず、正規窓口を利用する。[^third]

遮断・修正と全原因究明は別段階。抜本的改善を進める方針だが、個々の対策の実装、独立検証、通知完了、財務影響、補償、規制対応の詳細は追跡する。テスト環境への実データ持込み制限、匿名化、申込途中情報の保持期限、データ削除証跡を確認すべきである。第三報で確認された統制欠落以外の原因やAI利用は推定しない。[^first][^second]

[^first]: 楽天証券株式会社「情報漏えい可能性の初報」（2026-11-17）. https://www.rakuten-sec.co.jp/web/info/info20261117-02.html
[^second]: 楽天証券株式会社「情報漏えい第二報」（2026-11-24）. https://www.rakuten-sec.co.jp/web/info/info20261124-04.html

[^fsa]: 楽天証券、金融庁による報告徴求命令の受領について（2026-11-19）. https://www.rakuten-sec.co.jp/web/company/newsrelease/pdf/press2026111901.pdf

[^third]: 楽天証券株式会社「お客様情報漏えいに関する経緯と今後の対応について（第3報）」（2026-12-04）. https://www.rakuten-sec.co.jp/web/info/info20261204-02.html
