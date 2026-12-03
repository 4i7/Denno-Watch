---
type: Cybersecurity Incident
title: "JERA — 428件の情報流出・電力供給影響なし"
description: "428件外部流出確認、発電所運転・電力供給影響なし"
resource: https://www.jera.co.jp/news/notice/20261129_2615
tags: [japan, "2026", unauthorized-access]
status: draft
generated: { by: openai/gpt-6.2, at: 2026-12-01T15:06:00+09:00 }
incident:
  organization: "株式会社JERA"
  sector: "electric-power"
  jurisdiction: "JP"
  incident_status: "investigating"
  attack_type: "unauthorized-access"
  earliest_known_activity: "unknown"
  detected_at: "2026-11-28 23時頃 JST"
  first_disclosed_at: "2026-11-29"
  latest_public_update: "2026-11-30"
  intrusion_vector: "not_publicly_disclosed"
  affected_services: "当社利用システム（詳細非公表）"
  data_exposure: "confirmed 428 items; content partly possible"
  availability_impact: "システム障害・発電設備運転・供給への影響なし（初報）"
  restoration_state: "被害拡大防止措置、調査中"
  secondary_abuse: "unknown"
  notification_state: "unknown"
  regulatory_response: "unknown"
  data_sensitivity: "メールアドレス・取引先情報の可能性"
  public_record_checked_at: "2026-12-01T15:06:00+09:00"
sources:
  - id: first
    resource: https://www.jera.co.jp/news/notice/20261129_2615
    title: "情報の流出（第一報）"
    author: "organization:株式会社JERA"
  - id: second
    resource: https://www.jera.co.jp/news/notice/20261130_2616
    title: "情報の流出（第二報）"
    author: "organization:株式会社JERA"
---

# JERA — 428件の情報流出・電力供給影響なし

## 時系列と範囲

11月28日23時頃、利用システムへの不正アクセスに起因する情報428件の外部流出を確認。29日第一報、30日第二報で情報内容を調査中と報告。428件の具体的な単位・一意人数は公表から確定できない。初期侵入時刻、経路、システム構成、攻撃者は不明。[^first][^second]

## 機密性と重要供給の区別

第一報ではシステム障害、発電設備の運転、電力供給への影響なしと説明。第二報では供給や運転に重大な影響を及ぼす情報の流出を確認していない。メールアドレスや取引先に関する情報を含む可能性があり、金銭取引関連の個人情報漏えいは未確認。機密性の被害は確認済みだが、OT侵害、安全事故、物理プロセスへの干渉は公表から認定できない。[^first][^second]

## 対応と再確認

確認後に被害拡大防止策を実施したが、措置の内訳、根絶・復旧完了、対象者通知、規制対応、二次悪用、財務損失、事故前統制と再発防止の検証は公表資料から不明。次報で対象データと範囲を精査する。重要インフラではIT情報の漏えい、工学情報への影響、運転継続、安全性をそれぞれ確認すべきであり、今回の公表は制御系の侵害や安全性の独立検証を示すものではない。別途公表された外部メール配信事業者の事故とは同一とみなさない。[^first][^second]

[^first]: 株式会社JERA「情報の流出（第一報）」（2026-11-29）. https://www.jera.co.jp/news/notice/20261129_2615
[^second]: 株式会社JERA「情報の流出（第二報）」（2026-11-30）. https://www.jera.co.jp/news/notice/20261130_2616
