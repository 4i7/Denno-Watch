---
type: Cybersecurity Incident
title: "ZOZO — 開発・本番・検証環境の横断侵害"
description: "本番1人確認、開発最大約594万人・画像最大約45.6万人・WEAR最大2,020人可能性"
resource: https://corp.zozo.com/information/20261127-029115/
tags: [japan, "2026", unauthorized-access]
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
incident:
  organization: "株式会社ZOZO"
  sector: "ecommerce"
  jurisdiction: "JP"
  incident_status: "contained_investigating_and_notification"
  attack_type: "unauthorized-access-and-credential-theft"
  earliest_known_activity: "unknown"
  detected_at: "2026-10-21"
  first_disclosed_at: "2026-11-27"
  latest_public_update: "2026-11-27"
  intrusion_vector: "開発環境の脆弱性、管理ページからのクラウド認証情報取得"
  affected_services: "ZOZOTOWN開発・本番環境、WEAR検証環境"
  data_exposure: "confirmed 1 person; other populations possible"
  availability_impact: "10月30日からメッセージカード作成停止"
  restoration_state: "資格情報無効化・修正、調査中"
  secondary_abuse: "11月27日時点で二次被害未確認"
  notification_state: "確定対象に個別通知済、可能性対象へ11月27日から順次"
  regulatory_response: "PPC報告を含め法令対応と公表"
  data_sensitivity: "購買履歴、画像、プロフィール、連絡先"
  public_record_checked_at: "2026-12-01T15:06:00+09:00"
sources:
  - id: primary
    resource: https://corp.zozo.com/information/20261127-029115/
    title: "当社システムへの不正アクセスによる情報漏えいのお知らせ"
    author: "organization:株式会社ZOZO"
---

# ZOZO — 開発・本番・検証環境の横断侵害

## 時系列・侵害境界

10月21日監視システムが異常を検知。認証制限のある開発環境の脆弱性が悪用され、そこで得たクラウド資格情報から本番クラウド、別資格情報を介し本番自社DBにも不正アクセスが及んだ。WEARの検証環境でも閲覧・取得を確認。同日資格情報を無効化・再設定し通信を遮断、後に管理ページ削除、外部経路遮断と修正。11月27日公表。初期侵入の正確な時刻・CVEは不明。[^primary]

## 被害範囲

| 環境 | 対象 | 状態 |
| --- | --- | --- |
| 本番自社DB | 1人（ログイン名・連絡先等） | confirmed |
| 本番画像 | 最大約45.6万人（ギフト添付画像） | possible |
| 開発 | 最大約594万人（購入・ポイント・属性） | possible |
| WEAR検証 | 最大2,020人（プロフィール等） | possible |

マスク済み開発データ単体では識別不能と会社が確認したが、同社の他データとの照合で識別可能なため個人情報漏えいとして扱う。開発・検証環境には退会者情報も存在し、WEARは2019年4月時点の複製。開発環境のログには限界があり対象全体で評価。各母集団の重複は不明で合算しない。カード、口座、パスワードは対象外。[^primary]

## 対応・復旧・予後

本番の確定対象には通知済み、可能性対象に11月27日から通知。10月30日からギフトカード作成を停止し、保存画像は削除済み、再開後の保持期間見直しを予定。PPC報告を含む法令対応を公表したが具体日・全通知完了・財務損失は未確認。二次被害と対策後の同様侵入は公表時未確認。[^primary]

## 防御面

非本番環境の認証が存在しても本番への資格情報経路がある場合、独立した境界にならない。実データ複製の最小化、秘密管理・権限分離、退会後複製の削除、監査ログの粒度を検証する。KARTE経由の被害とは異なる自社システム侵害として扱い、両者の因果関係を認定しない。

[^primary]: 株式会社ZOZO「当社システムへの不正アクセスによる情報漏えいのお知らせ」（2026-11-27）. https://corp.zozo.com/information/20261127-029115/
