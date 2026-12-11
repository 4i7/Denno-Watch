---
type: Cybersecurity Incident
title: "アクル — 分析システムへの不正アクセスと利用企業への波及"
description: "持ち出しは未確認。利用企業4社の一次公表から、会員・寄附者情報のどの項目が対象かを比較する。"
resource: https://akuru-inc.com/news/2026-12-3/
tags: [japan, "2026", downstream-exposure]
status: draft
generated: { by: "agent:Denno-Watch-maintenance", at: "2026-12-12T01:24:52+09:00" }
incident:
  organization: "株式会社アクル"
  sector: "EC向け不正対策サービス"
  jurisdiction: JP
  incident_status: investigating
  attack_type: unauthorized-access
  first_disclosed_at: "2026-11-30"
  latest_public_update: "2026-12-07"
  public_record_checked_at: "2026-12-12T01:24:52+09:00"
  data_exposure: possible
  downstream_impact: "利用企業の顧客情報が対象になり得る。赤ちゃん本舗の自社システムへの侵害ではない。"
  secondary_abuse: "公表時点で未確認"
  notification_state: "本人または関係事業者から個別案内を予定、完了は未確認"
sources:
  - id: fda
    resource: https://www.fujidream.co.jp/special_notice/20261130/
    title: "FDAメンバーズへの案内（11月30日）"
    author: "organization:フジドリームエアラインズ"
  - id: aoki
    resource: https://ir.aoki-hd.co.jp/ja/news/news/auto_20261202590494/pdfFile.pdf
    title: "業務委託企業への不正アクセスのお知らせ（12月2日）"
    author: "organization:AOKIホールディングス"
  - id: trust
    resource: https://www.trustbank.co.jp/newsroom/news/news261207/
    title: "外部サービスへの不正アクセスに関するお知らせ（12月7日）"
    author: "organization:トラストバンク"
  - id: akuru
    resource: https://akuru-inc.com/news/2026-12-3/
    title: "アクルの事案公表（12月3日）"
    author: "organization:株式会社アクル"
  - id: retail
    resource: https://www.akachan.jp/news/article/261203/
    title: "利用企業から公式アプリ・EC利用者への案内（12月3日）"
    author: "organization:株式会社赤ちゃん本舗"
---

# 不正ログイン対策の提供元と、利用企業の顧客への影響

アクルの「Account Protection」「Chant」の分析システムで不正アクセスが確認された。11月19日は同社が情報漏えいのおそれを認識した日で、侵入日ではない。一部領域でアクセスログを取得していなかったため、外部への持ち出しは確認も否定もできない。12月3日の公表には対象者数がない。[^akuru]

## 自分のどの情報が対象か

赤ちゃん本舗は、公式アプリ・EC利用者の識別子、氏名、連絡先、住所、IPアドレスなどを対象候補とした。一方、同社利用分にはカード情報、パスワード、子どもの情報は含まれない。同社自身のサーバーに侵入した事案でもない。他社利用者の対象範囲は契約・サービスごとに異なるため、この除外を一般化しない。[^retail][^akuru]

### 他の利用企業では何が違うか

| 公表者・公表日 | 公表資料で確認できた範囲 |
| --- | --- |
| FDA（11月30日） | FDAメンバーズの会員ID、メール・IPアドレス。カード情報は含まれず、人数は調査中。今回照合した資料で最も早い公表で、アクル自身の12月3日の説明より前。[^fda][^akuru] |
| AOKIホールディングス（12月2日） | AOKI・ORIHICA公式オンラインショップで使う再委託先サービスの事案。会員ID、連絡先、氏名、住所、IPアドレスなどが対象候補。カード情報は含まれず、総件数は調査中。[^aoki] |
| トラストバンク（12月7日） | この外部サービスで対象となり得るのは寄附者のアカウントIDとIPアドレス。同社によれば、氏名・住所・電話番号・パスワード・カード情報は含まれず、寄附者に必要な手続きもない。他の顧客企業の公表をこの案内に当てはめない。[^trust] |

## 通知と次の確認点

アクルと赤ちゃん本舗は公表時に二次被害を確認していない。不審なメールやSMSから情報を入力せず、確認が必要なら利用企業の公式案内へ直接アクセスする。アクルは関係事業者へ連絡し、個人情報保護委員会へ報告した。対象者への個別連絡は予定であり、通知完了ではない。今後の確認点は対象範囲の確定、通知実績と調査結果。[^akuru][^retail]

[^akuru]: アクル「当社システムへの不正アクセスによる個人情報の漏えいのおそれに関するお知らせとお詫び」（2026-12-03）。https://akuru-inc.com/news/2026-12-3/
[^retail]: 赤ちゃん本舗「不正利用検知サービス提供元（株式会社アクル）への不正アクセスに関するお知らせ」（2026-12-03）。https://www.akachan.jp/news/article/261203/
[^fda]: フジドリームエアラインズ「FDAメンバーズへの案内（11月30日）」。https://www.fujidream.co.jp/special_notice/20261130/
[^aoki]: AOKIホールディングス「業務委託企業への不正アクセスのお知らせ（12月2日）」。https://ir.aoki-hd.co.jp/ja/news/news/auto_20261202590494/pdfFile.pdf
[^trust]: トラストバンク「外部サービスへの不正アクセスに関するお知らせ（12月7日）」。https://www.trustbank.co.jp/newsroom/news/news261207/
