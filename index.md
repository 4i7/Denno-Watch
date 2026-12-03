---
okf_version: "0.3"
title: Denno Watch
description: 日本の重大サイバーインシデントと公開根拠に基づく防御知見・生活者の判断支援を収録するナレッジベース。
okf_spec_revision: "527e81aff55992be21507e97004286789126f88c"
okf_spec_resource: "https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md"
---

# Denno Watch

日本の組織に影響する重大なサイバーインシデントを、防御側の観点から公開情報だけで整理するナレッジベースです。

## 最初に読む

* [AIによる暗号安全性の変化と社会基盤の移行危機 — 2026年12月3日 初動調査](analysis/ai-cryptanalysis-pqc-crisis-initial-assessment-2026-12-03.md) - 4月の米金融当局による銀行CEO会合から12月の米政府・技術企業の暗号警告までを時系列で検証。公開された理論研究と非公表の発見、実用攻撃と移行リスクを分離し、日本の金融・通信・行政・重要インフラの初動判断を整理する。

* [全資料の知見再検証・鮮度保証基準](methodology/knowledge-review-standard.md) - 記事の公表日とAIによる知見再検証を区別する。

* [国民生活における累積的な情報曝露と防御の意思決定](analysis/citizen-exposure-and-defensive-decisions.md) - 生活者・組織・行政の観点から、被害と対策、検証を考える入口。

* [国内インシデントレポート](incidents/index.md) - 2023〜2026年の国内104件について、公開根拠に基づく時系列、影響、技術事項、初動、復旧、規制・財務・長期予後を記録。
* [ローカルLLM実用化以降の重大インシデント比較](analysis/local-llm-era-incident-retrospective-2023-2025-2026-10-05.md) - 2023年7月前後を比較境界とし、2023〜2025年26件を2026年と同じ軸で比較。個別攻撃へのAI利用と時代背景を分離。
* [事故前に公表されたセキュリティ統制と実侵害のギャップ](analysis/pre-incident-control-gap-comparison-2023-2025-2026-10-05.md) - ISO、MFA、EDR、SOC、Zero Trust、SASE、CSIRT等の公表・認証と、例外・旧資産・境界機器・資格情報・パッチ・ログ・データ保持等の実失敗面を比較。
* [事故前セキュリティ・株主／規制向け資料台帳](analysis/pre-incident-security-and-ir-pdf-ledger-2023-2025.md) - 事故前の統合報告・セキュリティ資料と、事故後の調査、株主・財務、行政、第三者認証資料を対応付ける。
* [AI時代の企業サイバーリスク](analysis/executive-ai-amplified-cyber-risk-report-2026-10-04.md) - 攻撃側の経済性、AIによる自動化、想定被害、多層防御を経営・実務向けに整理。
* [知識基盤マップ](analysis/knowledge-base-map-2026-10-04.md) - 事故の発生前条件から長期予後まで、目的別に参照すべき資料を一覧化。

## ナレッジ

* [2026年10月23日 重大侵害の認証・暗号鍵・API・供給者・復旧](analysis/credential-recoverability-and-supply-chain-cyber-cases-2026-10-23.md) - 委託データの外部取得、認証と連携キー、取引口座悪用の報告、VMデータの外部取得未観測、実復元可能性とデータ最小化を区別する分析。

* [2026年10月8日 第二次情報更新・完全性と下流業務停止の差分](analysis/incident-status-and-integrity-delta-2026-10-08.md) - 新規6件、ApplyNow富士市の815件確定、IDCF関連の利用企業業務影響、復旧予定と完了の区別。


* [2026年10月8日 国内多発侵害・管理API・行政注意喚起](analysis/jpcert-ppc-2026-10-08-crosswalk.md) - JPCERT/CC・個人情報保護委員会の公表を踏まえた防御側の証拠対照。

* [海外比較インシデント](incidents/international/index.md) - 国内事例集とは別枠で、長期予後、第三者集中、SaaS共有責任、ゼロデイ一斉悪用、数年単位の財務・訴訟尾部を補完する比較ケース。
* [横断分析](analysis/index.md) - ライフサイクル、制度・報告、公表品質、財務、データ被害、完全性、バックアップ、OT安全、第三者・認証・集中リスク、事故前統制と実侵害のギャップ、長期予後、対応指標、防衛予算等を整理。
* [記録基準](methodology/reporting-standard.md) - 収録基準、証拠評価、出典管理、鮮度、各フィールド、条件付き横断メタデータの意味。
* [情報源の監視・鮮度・再確認基準](methodology/source-monitoring-and-freshness-standard.md) - 最新公表日と最終確認日を分け、活動中事故から長期予後まで再確認するルール。
* [ローカルLLM時代の対象期間と評価基準](methodology/local-llm-era-corpus-scope-2026-10-05.md) - 2023年7月18日をコア比較境界とし、個別攻撃へのAI利用と時代背景を分離するルール。
