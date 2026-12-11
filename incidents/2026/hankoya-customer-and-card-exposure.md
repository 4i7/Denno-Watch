---
type: Cybersecurity Incident
title: "ハンコヤドットコム — 過去の顧客情報とカード決済の対象範囲"
description: "個人情報はメール重複除外で最大約291万件。別期間のPCカード決済8,220件とは合算できない。"
resource: https://www.hankoya.org/contents/press/20261207.html
tags: [japan, "2026", ecommerce]
status: draft
generated: { by: "agent:Denno-Watch-maintenance", at: "2026-12-12T01:23:04+09:00" }
incident:
  organization: "株式会社ハンコヤドットコム"
  sector: "通信販売"
  jurisdiction: JP
  incident_status: investigating
  attack_type: unauthorized-access
  detected_at: "2026-11-12"
  first_disclosed_at: "2026-11-16"
  latest_public_update: "2026-12-07"
  public_record_checked_at: "2026-12-12T01:23:04+09:00"
  data_exposure: possible
  availability_impact: "公式通販サイトのサービス停止"
  restoration_state: "公式FAQでは再開時期未定"
  notification_state: "カード対象へ11月19日以降に順次連絡、その他個人情報の対象へ12月7日以降に順次開始予定"
sources:
  - id: first
    resource: https://www.hankoya.org/contents/press/20261116.html
    title: "初報"
    author: "organization:株式会社ハンコヤドットコム"
  - id: cards
    resource: https://www.hankoya.org/contents/press/20261119.html
    title: "第2報：カード決済の対象期間"
    author: "organization:株式会社ハンコヤドットコム"
  - id: customer
    resource: https://www.hankoya.org/contents/press/20261207.html
    title: "第3報：顧客情報の対象範囲"
    author: "organization:株式会社ハンコヤドットコム"
  - id: faq
    resource: https://www.hankoya.com/
    title: "不正アクセスに関するご案内・FAQ"
    author: "organization:株式会社ハンコヤドットコム"
---

# 通知は2種類。対象期間と取るべき行動が異なる

同社は11月12日に不正アクセスを確認し、公式通販の全サービスを停止した。第2報では決済への影響、第3報では決済とは別の顧客情報の範囲を明らかにした。[^first][^cards][^customer]

| 確認したいこと | 対象・判断 |
| --- | --- |
| 過去の会員・注文・メルマガ登録 | 2008〜2026年。退会者やゲスト購入も含む。メールアドレスの重複を除いた最大約291万件で、流出が確定した人数ではない。氏名、連絡先、請求額、ログイン情報などのどれが該当するかは人によって異なる。[^customer] |
| カード情報 | 2026年10月13日〜11月12日に公式サイトへPCからカード情報を入力して決済した8,220件。顧客情報の集計とは期間・単位が違い、足し合わせない。[^cards] |
| 印影・モール購入 | 印影データの漏えいは確認されていない。モール購入分への影響は公式FAQで調査中。いずれも「対象外と確定」とは違う。[^customer][^faq] |

## 自分が今できること

個人情報についての通知だけでカード情報も対象になったとはいえない。同じパスワードを別のサービスでも使っている場合はそちらを変更する。請求額を知る相手からの連絡でも本人確認の根拠にはしない。カード情報の対象で明細に身に覚えのない請求があれば、通知中のリンクではなくカード裏面の発行会社へ連絡する。[^customer][^cards][^faq]

カード分の個別連絡は11月19日以降に順次実施。その他個人情報分については、第3報で12月7日以降に順次開始する予定とした。社告での周知もあるため、通知がないことのみで対象外とは判断できない。再開予定は未定で、新環境への移行方針と復旧完了を区別する。[^customer][^faq]

[^first]: ハンコヤドットコム初報（2026-11-16）。https://www.hankoya.org/contents/press/20261116.html
[^cards]: 同社第2報（2026-11-19）。https://www.hankoya.org/contents/press/20261119.html
[^customer]: 同社第3報（2026-12-07）。https://www.hankoya.org/contents/press/20261207.html
[^faq]: 同社公式案内・FAQ（記載更新日2026-12-07）。https://www.hankoya.com/
