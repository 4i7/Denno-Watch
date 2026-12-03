---
type: Executive Threat Analysis
title: "AIによる暗号安全性の変化と社会基盤の移行危機 — 2026年12月3日 初動調査"
description: "4月の米金融当局による銀行CEO会合から12月の米政府・技術企業の暗号警告までを時系列で検証。公開された理論研究と非公表の発見、実用攻撃と移行リスクを分離し、日本の金融・通信・行政・重要インフラの初動判断を整理する。"
tags: [ai, cryptography, pqc, financial-stability, critical-infrastructure, japan, "2026"]
status: draft
generated: { by: openai/gpt-6.2, at: "2026-12-03T18:02:00+09:00" }
sources:
  - id: fed
    resource: https://www.federalreserve.gov/foia/files/chair-powell-calendar-042026.pdf
    title: "Chair Powell's calendar, April 2026"
    author: "organization:Federal Reserve"
  - id: reuters-april
    resource: https://www.reuters.com/business/finance/bessent-powell-warn-bank-ceos-about-anthropic-model-risks-bloomberg-news-reports-2026-04-10/
    title: "Bessent, Powell warned bank CEOs about Anthropic model risks, sources say"
    author: "organization:Reuters"
  - id: glasswing
    resource: https://www.anthropic.com/project/glasswing
    title: "Project Glasswing"
    author: "organization:Anthropic"
  - id: expansion
    resource: https://www.anthropic.com/news/expanding-project-glasswing
    title: "Expanding Project Glasswing"
    author: "organization:Anthropic"
  - id: eo
    resource: https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
    title: "Securing the Nation Against Advanced Cryptographic Attacks"
    author: "organization:White House"
  - id: hawk
    resource: https://www.anthropic.com/research/discovering-cryptographic-weaknesses
    title: "Discovering cryptographic weaknesses with Claude"
    author: "organization:Anthropic"
  - id: ecdsa
    resource: https://www.anthropic.com/research/ecdsa-curve-origins
    title: "Claude reveals ECDSA curve origins"
    author: "organization:Anthropic"
  - id: papers
    resource: https://github.com/anthropics/formal-math/tree/main/lattices
    title: "Four lattice papers and formalization"
    author: "organization:Anthropic"
  - id: cirg
    resource: https://cirg.org/statements/1/
    title: "Initial Assessment of Anthropic’s Findings on Lattice Cryptography"
    author: "organization:Cryptography Incident Review Group"
  - id: paper-report
    resource: https://onthewire.ai/article/new-cryptography-incident-review-group-the-confirmed-facts-and-an-unconfirmed-cl
    title: "New Cryptography Incident Review Group: the confirmed facts, and an unconfirmed claim of an Anthropic breakthrough"
    author: "organization:On The Wire"
  - id: congress
    resource: https://walkinshaw.house.gov/uploadedfiles/letter_requesting_briefing_on_ai_breaking_encryption.pdf
    title: "Letter requesting classified briefing"
    author: "organization:James Walkinshaw and Bennie Thompson"
  - id: congress-release
    resource: https://democrats-homeland.house.gov/news/correspondence/after-ai-encryption-scare-walkinshaw-ranking-member-thompson-seek-classified-briefing-with-anthropic-openai-and-federal-agencies
    title: "After AI Encryption Scare, request for classified briefing"
    author: "organization:House Committee on Homeland Security Democrats"
  - id: ncsc
    resource: https://www.ncsc.gov.uk/sites/default/files/2026-12/NCSC-statement-on-recent-post-quantum-cryptography-research_0.pdf
    title: "NCSC statement on recent post-quantum cryptography research"
    author: "organization:NCSC"
  - id: ncsc-urgent
    resource: https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography
    title: "NCSC advises urgent action on migration to post-quantum cryptography"
    author: "organization:NCSC"
  - id: us-joint
    resource: https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf
    title: "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities"
    author: "organization:ONCD, NSA, CISA"
  - id: nsa
    resource: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
    title: "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems"
    author: "organization:NSA"
  - id: industry
    resource: https://www.reuters.com/business/retail-consumer/us-tech-companies-tell-organizations-migrate-advanced-encryption-as-soon-2026-12-03/
    title: "Big Tech warns world to adopt advanced encryption as AI advances"
    author: "organization:Reuters"
  - id: industry-list
    resource: https://www.businessinsider.com/cryptography-encryption-upgrade-nsa-ai-anthropic-openai-apple-google-2026-12
    title: "Tech leaders and NSA urge encryption upgrades"
    author: "organization:Business Insider"
  - id: nist
    resource: https://www.nist.gov/news-events/news/2024/08/announcing-approval-three-federal-information-processing-standards-fips
    title: "Approval of three PQC FIPS"
    author: "organization:NIST"
  - id: g7
    resource: https://www.cyber.go.jp/news/20260903.html
    title: "G7による耐量子計算機暗号への移行に関する声明"
    author: "organization:国家サイバー統括室"
  - id: g7-finance
    resource: https://www.boj.or.jp/intl_finance/meeting/group/gro260115a.htm
    title: "金融セクターにおけるPQCへの移行に向けた協調的ロードマップ"
    author: "organization:日本銀行"
  - id: fsa
    resource: https://www.fsa.go.jp/news/r6/singi/20241126.html
    title: "預金取扱金融機関の耐量子計算機暗号への対応に関する検討会報告書"
    author: "organization:金融庁"
  - id: iosco
    resource: https://www.fsa.go.jp/inter/ios/20261127/20261127-1.html
    title: "IOSCO量子コンピューティングが金融市場に与える影響"
    author: "organization:金融庁"
  - id: vendors
    resource: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4641375/nsa-joins-asds-acsc-and-cisa-to-provide-practical-questions-to-evaluate-third-p/
    title: "Post-quantum questions to ask your vendors"
    author: "organization:NSA, CISA, ASD ACSC"
---

# AIによる暗号安全性の変化と社会基盤の移行危機 — 2026年12月3日 初動調査

## まず理解すべきこと

本稿は12月3日日本時間の初動評価であり、事故の確報でも、暗号方式の破綻宣言でもない。

2026年4月にAIによる脆弱性発見能力が金融安定性の議題になり、12月には暗号方式の安全性を支える数学上の前提にまで政府の警戒が及んだ。両者をつなぐのは、特定モデルによる同一攻撃の証拠ではなく、**AIの能力変化に対し、社会が防御基盤を更新するまでの時間が長すぎる可能性**である。

米政府は12月2日、米国AI企業が現用暗号の一部の安全性に影響する発見を開示したと認めた。同時に現時点で直ちに広範な脅威になるとは評価していない。NSAは国家安全保障システム（NSS）のPQC移行を急ぐよう求めた。対象方式・鍵長・攻撃計算量・悪用実績は公開声明から特定できない。[^us-joint][^nsa]

一方、公開された格子暗号研究について英国NCSCは現行ML-KEM、ML-DSAへの実用的な脅威ではないと評価する。**公開研究の評価と米政府が受けた非公開情報の全体は同一と断定できない。**[^ncsc]

## 1. 2026年の時系列と一次資料

| 日付（現地表記） | 公表・出来事 | 意味 |
| --- | --- | --- |
| 2026-01-12 | G7金融サイバー専門家グループのPQCロードマップ声明 | 暗号移行は今回以前から金融当局の課題。[^g7-finance] |
| 04-07 | Mythos Previewを用いるProject Glasswing発表 | 重要ソフトウェアの脆弱性発見・修正にAIを活用する12組織の取り組み。[^glasswing] |
| 04-07 | 米財務省で財務長官・FRB議長・金融機関CEO会合 | FRB日程表で会合自体を確認。議題の詳細は報道。[^fed][^reuters-april] |
| 04-09〜10 | Reuters等が会合を報道 | AIの脆弱性発見能力を金融システムの防衛に関わる問題として報道。 |
| 06-02 | Glasswing拡大を発表 | 当初約50のアクセス先から拡大。提供対象と共同創設組織数、実際の修正数を混同しない。[^expansion] |
| 06-22 | 米大統領令14412 | 政府情報システムのPQC移行と重要インフラ支援を加速する政策。[^eo] |
| 09-03 | 日本の国家サイバー統括室がG7共同声明を案内 | 同声明の共同発出日は6月4日。国内案内日と分離する。[^g7] |
| 10-16 | AnthropicがECDSA曲線生成に関する研究を公表 | 曲線パラメータの由来に関する研究であり、署名偽造の実証ではない。[^ecdsa] |
| 11-16 | 格子研究を一部専門家に共有したと後日報じられる | 直接のCIRG原文は取得制限。公衆への発表日ではない。[^cirg][^paper-report] |
| 11-19／27 | IOSCO報告公表／金融庁が案内 | 金融市場の量子リスクとPQC対応の課題。[^iosco] |
| 11-30 | Anthropicの格子関連4論文、CIRG初期評価 | 理論的進展。実用的な標準破綻とは別。[^papers][^paper-report][^ncsc] |
| 11-30／12-01 | 米下院議員が機密説明会を要請／公式発表 | CISA、NIST、ODNI、Anthropic、OpenAIに説明を求めた。開催・報告内容は未確認。[^congress][^congress-release] |
| 12-01 | 英NCSC技術評価 | 公開研究は現行格子PQCを実用上脅かさないと説明。[^ncsc] |
| 12-02 | 米ONCD・NSA・CISA共同声明とNSA別途勧告 | 現用暗号への影響を認識。即時広範な脅威という評価はしていない。[^us-joint][^nsa] |
| 12-02 | 英NCSC移行促進声明 | 高価値データ・重要システム・複雑な依存関係を持つ組織の移行優先。[^ncsc-urgent] |
| 12-02〜03 | 米技術企業8社が移行促進を支持と報道 | Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle。実装完了を意味しない。[^industry][^industry-list] |

### 4月7日の会合 — 金融安定性との関係

FRBの公式日程には午前8時〜8時30分、米財務省での会合としてScott Bessent財務長官と次の7社のCEOが記録されている。当時の議長はJerome Powell。報道で挙がる5社にBNYとState Streetを加える必要がある。[^fed]

| 金融機関 | CEO（当時の日程表） |
| --- | --- |
| Bank of America | Brian Moynihan |
| Wells Fargo | Charlie Scharf |
| Goldman Sachs | David Solomon |
| Citigroup | Jane Fraser |
| BNY | Robin Vince |
| State Street | Ronald O'Hanley |
| Morgan Stanley | Ted Pick |

Reutersは、Mythos等のリスク認識と防御策を促すための会合だったと関係者を根拠に報じた。JPMorganのJamie Dimonは参加できなかったと報じられる。公式日程は会合を裏付けるが、議事録、個別の防御指示、参加行の侵害発生、実施された対策の効果を証明しない。[^reuters-april]

預金取扱銀行だけでなく、証券・資産管理・決済関連の依存関係に接続する金融機関の経営者が集まった点は、防御の更新遅れが一社の情報システムに閉じない可能性を考える上で重要である。これは参加者と業態からの防御上の解釈であり、当局内部の認識や非公開の政策決定を断定するものではない。

### 4月と12月の違い

| 評価軸 | 4月の主題 | 12月の主題 |
| --- | --- | --- |
| 弱点 | 実装・設計・設定に存在する脆弱性を発見する能力 | 暗号を支える計算困難性の仮定が弱まる可能性 |
| 防御 | 修正、更新、隔離、権限縮小、検知 | 方式・鍵確立・署名・信頼根の移行と検証 |
| 対応範囲 | 製品、ソフトウェア供給網 | 通信、認証、署名、機器、組織間の信頼基盤 |
| 時間制約 | 発見から悪用・修正まで | 数学的安全余裕の変化から大規模移行完了まで |
| 証拠 | AIによる発見を提供者が公表。修正成果は別途評価 | 理論的成果と政府への開示を確認。対象・実用性は不明 |

この二分は説明用である。4月の脆弱性は単純なプログラムミスだけではなく設計の弱点も含み、12月も実装攻撃が消えるわけではない。Mythosが11月の研究を行った、4月の会合が12月の暗号警告を予見していた、といった直接因果は公開根拠から確認できない。

## 2. 暗号研究の証拠状態

| 主張 | 初動判定 |
| --- | --- |
| 公開研究で従来の数学的問題への理論的改善が示された | 確認。英国NCSCも評価。 |
| 現行ML-KEM・ML-DSAが実用的に破られた | 公開4論文に関してはNCSCが否定的評価。 |
| 米政府が現用暗号の一部に影響する発見を把握 | 公式声明で確認。対象非公表。 |
| 非公開情報と公開格子研究が同一 | 不明。 |
| RSA・ECDSA・AES等の特定方式が今回破綻 | 確認できない。 |
| P=NPが証明された、インターネットの全暗号が破られた | 根拠不足。 |
| 盗聴・署名偽造・資産窃取が今回の成果を使って発生 | 公開被害根拠を確認できない。 |

[^ncsc][^us-joint][^nsa][^paper-report]

公開研究の計算量上の改善と、現実の鍵長で既存攻撃より速くなることは異なる。英国NCSCの評価では量子計算に必要な資源は現実的な水準を大きく超える。理論論文の形式化も、計算モデルの妥当性、現用機器での攻撃、実装全体の安全性を保証しない。

反証・比較として、Anthropicは別のHAWK署名候補に関する弱点を報告しているが、その結果を全格子暗号へ一般化しないと説明している。[^hawk] 研究成果による安全余裕の変化は方式・仮定・パラメータごとに評価する。

## 3. どの暗号機能が壊れれば、何が起きるか

| 機能 | 主な方式・用途 | 仮にその安全性前提が破綻した場合 |
| --- | --- | --- |
| 鍵確立 | ECDH/ECDHE、旧式RSA鍵配送、ML-KEM | 保存通信の復号や将来の通信秘密喪失。前方秘匿性は長期鍵漏えいへの対策であり、鍵合意の数学的破綻には万能でない。 |
| 署名・認証 | RSA署名、ECDSA、EdDSA、ML-DSA | なりすまし、証明書・更新・取引署名の偽造。 |
| 共通鍵暗号 | AES等 | 公開鍵暗号の破綻から直接AESの破綻は帰結しない。データ鍵が漏れれば復号され得る。 |
| ハッシュ | SHA-2、SHA-3等 | 衝突と原像探索は別の性質。公開鍵暗号の弱点と同一視しない。 |
| 非格子PQC署名 | SLH-DSA | 格子ベース署名と異なる基盤を持つ。鍵配送の代替ではなく、サイズ・性能上の制約がある。 |

NISTのFIPS 203は鍵カプセル化、204・205は署名標準。PQCは量子計算への耐性を狙った設計であって、将来の数学的発見やAIへの絶対安全を保証する名称ではない。[^nist]

暗号の交換可能性（crypto-agility）は特定方式の永続的安全性に依存しないための性質である。ハイブリッド構成は適切な合成・交渉・ダウングレード対策を伴えばリスク分散に寄与するが、独自合成や単なる二重暗号化を推奨しない。鍵確立だけをPQC化しても署名・信頼根が古いままの場合がある。

## 4. 日本の社会・経済への波及（条件付きシナリオ）

| 領域 | 暗号依存 | 実用的破綻時の影響・防御判断 |
| --- | --- | --- |
| 金融・証券 | 取引署名、顧客認証、銀行間通信、HSM | 取引真正性と信用、照合・決済・代替経路。預金や資産の消失を現時点で予測しない。 |
| 通信・クラウド | TLS、VPN、API、サービス間認証 | 共有終端への集中、内部経路と外部経路の区別。 |
| 医療・行政 | 長期間保存される記録、電子署名 | 将来復号、証拠の真正性、鍵保護の更新。 |
| ソフトウェア供給網 | CI、コード署名、証明書、信頼根 | 更新の偽造、下流依存。信頼根の安全な更新と検証。 |
| OT・電力・交通 | 装置認証、遠隔管理、ファームウェア | 更新不能な機器、更新失敗時の安全な運転継続。物理安全への影響は装置構成次第。 |
| 暗号資産 | 取引署名、公開鍵、合意・移行ルール | 署名方式の破綻を仮定した不正移転リスク。資産価格の変動は技術的侵害と別。 |

一つの方式の破綻でも、その方式を共通利用する多数の組織が同時に更新を迫られる場合、供給業者・機器・専門家・検証環境がボトルネックとなり得る。金融機関の個別の復旧力だけでなく、決済・証券保管・取引照合・共通認証などの相互依存を考える必要がある。これは条件付きストレス評価であり、被害確率や金額の予測ではない。

既存の[システム依存・集中リスク](systemic-dependency-and-concentration-graph-model-2026-10-04.md)、[OT安全と復旧](ot-critical-infrastructure-safety-and-recovery-2026-10-04.md)、[財務・事業影響](incident-financial-and-business-impact-knowledge-base-2026-10-04.md)と接続する。

日本は既に金融庁の2024年検討会報告、G7の金融ロードマップ、国家サイバー統括室の共同声明案内、IOSCO報告を持つ。[^fsa][^g7-finance][^g7][^iosco] 既存工程の存在は移行完了の証明ではない。今回の警告に対する日本の新たな公式措置と国内各組織の対応状況は本初報では確認できていない。米国のNSS向け勧告を日本企業への法的命令と読み替えない。

## 5. 初動 — 今すぐ実施する価値のあること

移行までの期間Y、情報の残存機密性寿命X、実用的な危殆化までの期間Zを比較する。X+YがZを超えるおそれがある用途を優先する。Zは不明であるため具体年の予測ではなく、長寿命データと長期移行案件の優先付けに用いる。収集済み通信を将来復号するHNDLリスクでは、後日の暗号移行で既に取得された通信を回収できない。

| 時間軸（提案。法令の期限ではない） | 実務上の行動 | 成否の確認 |
| --- | --- | --- |
| 当日〜72時間 | 公式勧告の適用範囲、既存PQC移行計画、重要な外部通信・署名基盤の担当を確認 | 対象方式が不明なまま全面停止や全鍵交換を指示しない |
| 1〜2週間 | 既存資産台帳・構成管理から鍵合意、署名、HSM、証明書、長寿命データ、変更困難な機器の依存を抽出 | 実通信の交渉結果と構成を照合し、未把握の依存を特定 |
| 1〜3か月 | ベンダーの提供計画・互換性・更新可能性、既存標準に基づく段階移行、切戻し・安全試験 | 実際の鍵確立、署名検証、旧方式への意図しない降格、遅延、可用性を検証 |
| 継続 | 新しい方式・独立評価・当局指針の変更に合わせて計画を修正 | 棚卸し件数や導入率だけでなく、高リスクの依存が実際に減ったかを測る |

既存の資産管理・調達・更新手順を利用し、資料作成や会議の増加自体を対策とみなさない。移行不可能な装置には分離や更新時期の前倒し等を比較し、運転安全を損ねる無計画な更新を避ける。ベンダー質問事項についてはNSA等の2026年11月の共同資料も参照する。[^vendors]

生活者は通常のOS・ブラウザ更新と正規サービス利用を維持し、暗号危機を口実とする偽の更新案内、送金要求、認証情報要求に注意する。現時点の公開情報を理由とする全パスワード変更、銀行からの一斉出金、独自暗号への切替は推奨しない。サービス側の暗号基盤を利用者個人だけで変更することはできない。

## 6. 次報を発動する条件

- 具体的な方式・パラメータ・計算資源の公表、独立再現、NIST標準の変更・撤回。
- 議会への説明の開催・公開可能な結論、米英・日本の当局勧告の変更。
- 現実の盗聴・偽造・取引侵害・更新署名侵害が公表された場合は別途事案として確認。
- クラウド、通信、金融基盤、HSM、機器・ソフトウェアの具体的な移行実績・失敗・互換性の問題。
- 4月のGlasswingや金融当局対応における実際の防御効果・限界。発見数や提供組織数とリスク低減は別。

初動の結論を変更する最も重要な証拠は、実用パラメータでの攻撃可能性と対象方式の明示である。移行はその証拠を待つ必要がないが、緊急停止・失効・再署名などの破壊的な対応には適用条件が必要となる。

## 7. 根拠の限界と再検証

FRB日程表、米政府共同声明、議会書簡、英NCSC評価は公開PDFの抽出本文を確認した。画像によるページ照合は取得制限により未完了。CIRG原文とAnthropic論文リポジトリはWeb直接取得に失敗したため、公開研究の存在・評価はNCSC本文と報道で照合し、論文の独立検証・形式証明の実行は行っていない。NSA個別勧告等も一部は公式検索結果と報道による確認である。カナダ・英国の4月の金融会合に関する提供情報はこの初報では個別の一次資料を確認できず、確定時系列には含めない。8社の声明は報道で照合し、各社発表原文の全件検証は残る。

本稿は公開情報に限る。非公開会合の内容や機密報告にアクセスしたという意味ではない。2026年を通じて政府の対応範囲が拡大したことは観測できるが、単一の研究、単一のモデル、同じ攻撃者による因果連鎖を証明しない。危機は個別の事故として計上せず、急変する横断脅威分析として再検証対象にする。

[^fed]: Federal Reserve「Chair Powell's calendar, April 2026」（2026-04-07の日程）. https://www.federalreserve.gov/foia/files/chair-powell-calendar-042026.pdf
[^reuters-april]: Reuters「Bessent, Powell warned bank CEOs about Anthropic model risks, sources say」（2026-04-09/10）. https://www.reuters.com/business/finance/bessent-powell-warn-bank-ceos-about-anthropic-model-risks-bloomberg-news-reports-2026-04-10/
[^glasswing]: Anthropic「Project Glasswing」（2026-04-07）. https://www.anthropic.com/project/glasswing
[^expansion]: Anthropic「Expanding Project Glasswing」（2026-06-02）. https://www.anthropic.com/news/expanding-project-glasswing
[^eo]: White House「Securing the Nation Against Advanced Cryptographic Attacks」（2026-06-22）. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
[^hawk]: Anthropic「Discovering cryptographic weaknesses with Claude」（2026年公開）. https://www.anthropic.com/research/discovering-cryptographic-weaknesses
[^ecdsa]: Anthropic「Claude reveals ECDSA curve origins」（2026-10-16）. https://www.anthropic.com/research/ecdsa-curve-origins
[^papers]: Anthropic「Four lattice papers and formalization」（2026-11-30）. https://github.com/anthropics/formal-math/tree/main/lattices
[^cirg]: Cryptography Incident Review Group「Initial Assessment of Anthropic’s Findings on Lattice Cryptography」（2026-11-30）. https://cirg.org/statements/1/
[^paper-report]: On The Wire「New Cryptography Incident Review Group: the confirmed facts, and an unconfirmed claim of an Anthropic breakthrough」（2026-11-30）. https://onthewire.ai/article/new-cryptography-incident-review-group-the-confirmed-facts-and-an-unconfirmed-cl
[^congress]: James Walkinshaw and Bennie Thompson「Letter requesting classified briefing」（2026-11-30）. https://walkinshaw.house.gov/uploadedfiles/letter_requesting_briefing_on_ai_breaking_encryption.pdf
[^congress-release]: House Committee on Homeland Security Democrats「After AI Encryption Scare, request for classified briefing」（2026-12-01）. https://democrats-homeland.house.gov/news/correspondence/after-ai-encryption-scare-walkinshaw-ranking-member-thompson-seek-classified-briefing-with-anthropic-openai-and-federal-agencies
[^ncsc]: NCSC「NCSC statement on recent post-quantum cryptography research」（2026-12-01）. https://www.ncsc.gov.uk/sites/default/files/2026-12/NCSC-statement-on-recent-post-quantum-cryptography-research_0.pdf
[^ncsc-urgent]: NCSC「NCSC advises urgent action on migration to post-quantum cryptography」（2026-12-02）. https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography
[^us-joint]: ONCD, NSA, CISA「Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities」（2026-12-02）. https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf
[^nsa]: NSA「NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems」（2026-12-02）. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
[^industry]: Reuters「Big Tech warns world to adopt advanced encryption as AI advances」（2026-12-03）. https://www.reuters.com/business/retail-consumer/us-tech-companies-tell-organizations-migrate-advanced-encryption-as-soon-2026-12-03/
[^industry-list]: Business Insider「Tech leaders and NSA urge encryption upgrades」（2026-12-03）. https://www.businessinsider.com/cryptography-encryption-upgrade-nsa-ai-anthropic-openai-apple-google-2026-12
[^nist]: NIST「Approval of three PQC FIPS」（2024-08-13）. https://www.nist.gov/news-events/news/2024/08/announcing-approval-three-federal-information-processing-standards-fips
[^g7]: 国家サイバー統括室「G7による耐量子計算機暗号への移行に関する声明」（2026-09-03）. https://www.cyber.go.jp/news/20260903.html
[^g7-finance]: 日本銀行「金融セクターにおけるPQCへの移行に向けた協調的ロードマップ」（2026-01-15）. https://www.boj.or.jp/intl_finance/meeting/group/gro260115a.htm
[^fsa]: 金融庁「預金取扱金融機関の耐量子計算機暗号への対応に関する検討会報告書」（2024-11-26）. https://www.fsa.go.jp/news/r6/singi/20241126.html
[^iosco]: 金融庁「IOSCO量子コンピューティングが金融市場に与える影響」（2026-11-27）. https://www.fsa.go.jp/inter/ios/20261127/20261127-1.html
[^vendors]: NSA, CISA, ASD ACSC「Post-quantum questions to ask your vendors」（2026-11-04）. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4641375/nsa-joins-asds-acsc-and-cisa-to-provide-practical-questions-to-evaluate-third-p/
