# Denno Watch

**変化するサイバー脅威を、防御側の立場から追跡する公開ナレッジベース**

日本の組織に影響する重大なサイバーインシデントを、公開情報だけで追跡・整理する防御側のオープンナレッジベースです。国内事例は2023年7月前後から2026年までを対象に、事故発生時の環境、侵入・拡大、検知・初動、復旧、通知・規制、財務影響、長期予後までを同じ軸で記録します。

**Web UI:** [Denno Watch Knowledge Browser](https://4i7.github.io/Denno-Watch/) — `main` の公開 Markdown / OKF から GitHub Pages 上で自動生成される全文閲覧・目次・脚注・文書間リンク・検索を提供する閲覧レイヤーです。

- 被害組織・規制当局などの一次情報を優先します。
- 発生前条件、侵入、拡大、検知、公表、影響、封じ込め、復旧、通知、財務・長期予後、再確認を時系列で分離します。
- 技術復旧と業務復旧、バックアップからのクリーン復旧、OT・重要インフラの安全確認、影響範囲確定を別の節目として扱います。
- 確認済みの事実、可能性、未観測、未公表事項、不明事項を分離します。
- 件数だけでなく、データ感度・保持期間・変更可能性、完全性・破壊、下流依存、安全、実測財務影響も扱います。
- 報告、本人通知、監督当局対応、市場開示、契約上の通知、公表品質を技術対応と混同しません。
- 事故前の統合報告書、セキュリティ資料、認証・監査資料と、事故後に判明した実装範囲・例外・運用上の失敗面を分離して比較します。
- [Open Knowledge Format（OKF）v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md) に沿って、出典・鮮度・生成履歴を機械可読に保持します。OKFの検証状態と、本文・依存版に結び付いたDenno WatchのAI再検証は別々に表示します。
- 公開根拠のない攻撃者帰属、侵入経路、被害規模、欠落統制、AI/LLM利用は推測しません。
- 失敗だけでなく、防御・封じ込め・復旧が機能した観測と反証も扱います。目指すのは管理業務や対策の増加ではなく、社会全体の実際の安全性と、生活者・現場の自律的な判断能力の向上です。組織の責任を個人に転嫁せず、対策の効果と負担を比較し、必要なら簡素化・代替・廃止も検討します。判断原則は[記録基準](methodology/reporting-standard.md)に従います。
- 知見の再評価は [リスク別の再検証基準](methodology/knowledge-review-standard.md) に従い、本文・根拠の変化を優先します。
- 海外ケースは国内事例集の統計・件数へ混ぜず、比較知見として明確に分離します。

**読者別の入口:** [国民生活における累積的な情報曝露と防御の意思決定](analysis/citizen-exposure-and-defensive-decisions.md) — 情報種別ごとの行動・相談先、組織の判断、社会的な論点。

**入口:** [国内インシデント索引](incidents/index.md) · [ローカルLLM実用化以降の重大インシデント比較](analysis/local-llm-era-incident-retrospective-2023-2025-2026-10-05.md) · [事故前統制と実侵害のギャップ](analysis/pre-incident-control-gap-comparison-2023-2025-2026-10-05.md) · [事故前セキュリティ・株主／規制向け資料台帳](analysis/pre-incident-security-and-ir-pdf-ledger-2023-2025.md) · [横断分析](analysis/index.md) · [知識基盤マップ](analysis/knowledge-base-map-2026-10-04.md) · [記録基準](methodology/reporting-standard.md) · [鮮度・再確認基準](methodology/source-monitoring-and-freshness-standard.md)

> Denno Watch は公的なインシデント対応機関ではありません。公式発表と本リポジトリの記載が矛盾する場合は、一次情報を優先して記録を再評価します。
