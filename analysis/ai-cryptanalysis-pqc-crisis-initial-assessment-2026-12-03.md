---
type: Executive Threat Analysis
title: "AIによる暗号安全性の変化と社会基盤の移行危機 — 2026年12月3日 初動調査"
description: "4月の米金融当局による銀行CEO会合から12月の米政府・技術企業の暗号警告までを時系列で検証。公開された理論研究と非公表の発見、実用攻撃と移行リスクを分離し、日本の金融・通信・行政・重要インフラの初動判断を整理する。"
tags: [ai, cryptography, pqc, financial-stability, critical-infrastructure, japan, "2026"]
status: draft
generated: { by: openai/gpt-6.2, at: "2026-12-03T18:12:45+09:00" }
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
    resource: https://github.com/anthropics/formal-math/tree/487d55985d80f85f6b749248c513ec43eae38336/lattices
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
  - id: paper-readme
    resource: https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/README.md
    title: "Four papers on lattices: a Lean 4 formalization"
    author: "organization:Anthropic"
  - id: paper-departures
    resource: https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/docs/departures.md
    title: "Where the Lean statements differ from the papers"
    author: "organization:Anthropic"
  - id: paper-pr
    resource: https://github.com/anthropics/formal-math/pull/66
    title: "Add lattices: four papers and their Lean formalization"
    author: "organization:Anthropic"
  - id: ibm
    resource: https://www.ibm.com/think/news/anthropic-claude-math-behind-quantum-safe-security
    title: "Claude helps probe the math behind quantum-safe security"
    author: "organization:IBM"
  - id: cf
    resource: https://blog.cloudflare.com/pq-is-still-safe/
    title: "Post-quantum cryptography is still safe"
    author: "organization:Cloudflare"
  - id: valsorda
    resource: https://words.filippo.io/nsa-advisory/
    title: "What to Make of the NSA Advisory"
    author: "person:Filippo Valsorda"
  - id: nsa-joint-html
    resource: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
    title: "Joint Statement from ONCD, NSA, and CISA on Recent Advances in Cryptographic and Cybersecurity Capabilities"
    author: "organization:NSA"
  - id: industry-wire
    resource: https://www.reuters.com/legal/government/anthropic-others-support-us-post-quantum-encryption-guidance-2026-12-03/
    title: "Anthropic, others support US post-quantum encryption guidance"
    author: "organization:Reuters"
  - id: osfi
    resource: https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/frontier-artificial-intelligence-implications-technology-cyber-security-operational-resilience
    title: "Frontier Artificial Intelligence: Implications for Technology, Cyber Security, and Operational Resilience"
    author: "organization:OSFI"
  - id: osfi-outlook
    resource: https://www.osfi-bsif.gc.ca/en/about-osfi/reports-publications/annual-risk-outlook-semi-annual-update-fiscal-year-2026-2027
    title: "Annual Risk Outlook — Semi-annual update — Fiscal Year 2026-2027"
    author: "organization:OSFI"
  - id: boe-may
    resource: https://www.bankofengland.co.uk/news/2026/may/boe-fca-and-hm-treasury-joint-statement-on-frontier-ai-models-and-cyber-resilience
    title: "The Bank, FCA and HM Treasury joint statement on Frontier AI models and cyber resilience"
    author: "organization:Bank of England"
  - id: boe-july
    resource: https://www.bankofengland.co.uk/financial-stability-report/2026/july-2026
    title: "Financial Stability Report — July 2026"
    author: "organization:Bank of England"
  - id: boe-nov
    resource: https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026
    title: "Financial Stability Report — November 2026"
    author: "organization:Bank of England"
  - id: australia
    resource: https://www.cyber.gov.au/blog/ai-and-the-future-of-cryptography
    title: "AI and the future of cryptography"
    author: "organization:Australian Signals Directorate ACSC"
  - id: jp-roadmap
    resource: https://www.cas.go.jp/jp/seisaku/pqc/pdf/report_202511.pdf
    title: "政府機関等における耐量子計算機暗号（PQC）への移行について（中間とりまとめ）"
    author: "organization:政府関係府省庁連絡会議"
  - id: nist-ir
    resource: https://csrc.nist.gov/News/2026/transition-to-pqc-standards-nist-ir-8547
    title: "Transition to PQC Standards — NIST IR 8547"
    author: "organization:NIST"
  - id: nsa-hub
    resource: https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/
    title: "Post-Quantum Cryptography Resource Hub"
    author: "organization:NSA"
  - id: github-ssh
    resource: https://github.blog/changelog/2026-09-22-security-improvements-for-ssh/
    title: "Security improvements for SSH"
    author: "organization:GitHub"
  - id: secureboot
    resource: https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/pqc-uefi-secure-boot-requirements-windows-devices
    title: "PQC UEFI Secure Boot Requirements for Windows Devices"
    author: "organization:Microsoft"
  - id: advisory-report
    resource: https://www.itnews.com.au/news/nsa-says-get-off-tls-12-to-start-post-quantum-migration-630834
    title: "NSA says get off TLS 1.2 to start post-quantum migration"
    author: "organization:iTnews"
  - id: nature
    resource: https://www.nature.com/articles/d41586-026-03913-3
    title: "Anthropic releases quantum code-breaking algorithm — but the Internet is safe for now"
    author: "organization:Nature"
  - id: jri
    resource: https://www.jri.co.jp/page.jsp?id=125731
    title: "暗号がAIに破られたら"
    author: "organization:日本総合研究所"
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
| 11-16 | 格子研究を一部専門家に共有したと後日報じられる | CIRGの一次声明本文でも確認。公衆への発表日ではない。[^cirg][^paper-report] |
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


## 7. 公開研究の原典と独立評価 — 何が本当に変わったか

公開PR #66のマージコミット `487d55985d80f85f6b749248c513ec43eae38336` に固定し、README、形式化と論文の差異を説明する departures.md、4本のPDFの存在をGitHub APIで確認した。著者の説明では内部研究用Claudeが成果を発見し、AIモデルが形式化を作成した。商用Mythosそのものによる全成果とは特定されていない。[^paper-pr][^paper-readme][^paper-departures]

| 論文 | 研究対象（題名・著者の概要・形式化説明による） | 防御上の解釈 |
| --- | --- | --- |
| 1: Galactic quasi-polynomial quantum algorithms for integral and module lattices | 一部の整数格子・モジュール格子問題の量子計算量 | 固定ランク等の条件下での漸近的改善。標準パラメータの実用攻撃を示さない。 |
| 2: Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP | 格子問題間の還元関係 | 問題の難しさの関係を調べる研究。展開済みのKEMや署名の実用破綻とは別。 |
| 3: A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates | 小さい誤差条件での格子問題間の関係 | 条件付き理論結果。標準パラメータへの適用条件と費用評価を別途必要とする。 |
| 4: Public-key encryption from GapSVP within Õ(n), classically | 格子問題から公開鍵暗号を構成する古典計算上の還元 | 安全性の理論的基礎を調べる研究であり、現用暗号の解読実証ではない。 |

各論文のPDFは固定版の [papers一覧](https://github.com/anthropics/formal-math/tree/487d55985d80f85f6b749248c513ec43eae38336/lattices/papers) から参照できる。原典PDF四点はWeb取得エラーで全文取得できず、上表は題名と著者自身の説明に基づく範囲に限定する。

形式化は主定理132、追加定理190、計算機モデル関係63の記述を含む。これらの個数は著者による報告で、独立検証の数ではない。計算時間の単位が論文と異なる箇所、明示されていないサブルーチンの補完、計算モデル・閾値の定義、未形式化の注記、未解決問題を仮定する結果がある。証明検査器は形式化された命題の証明を検査するもので、命題が実環境の安全性を表現することまでは保証しない。自前のLeanビルド、Comparatorによる再検査、論文と定義の完全照合は行っていない。公開リポジトリ自体も、ビルドが取得した依存コードを実行することを警告している。[^paper-readme][^paper-departures]

### CIRG・政府・実装者の評価を突き合わせる

11月30日付CIRG声明は検索インデックスで一次本文を取得できた。11月16日に一部の研究者へ成果が共有されたこと、構造を持つ格子に対する量子アルゴリズムの漸近的改善が主要結果であることを確認した。標準ML-KEM・ML-DSAでの計算コストは従来知られた攻撃よりなお大きく、主流格子暗号への古典攻撃の改善や非構造格子への量子攻撃改善はAnthropicから報告されていないと説明する。これはCIRGによる初期評価であって、全暗号方式について無条件に安全を証明するものではない。[^cirg]

英国NCSC、IBM研究者（CIRG参加者）、Cloudflareの評価も、公開4論文から実用上の標準破綻は導けないという方向で整合する。オーストラリア当局も公開研究を説明している。CIRGの専門家とIBMの評価には人的重複があり、複数の報道も同じ発表を参照するため、独立した攻撃再現の数として数えない。[^ncsc][^ibm][^cf][^australia][^nature]

7月28日のHAWK署名候補の弱点と、ラウンド数を減らしたAESに関する成果も別事象である。実用中の全ラウンドAESが破られたという結果ではない。この区別はAIによる研究速度の変化を観測する上で必要だが、7月の研究と今回の非公開発見の同一性は不明。[^hawk][^australia]

## 8. 非公開発見に関する分析者の推論（事実認定ではない）

### 8.1 最重要の観測差

公開格子研究を説明するCIRG・NCSCの評価と、12月2日の米政府による現用暗号への警告は対象範囲が異なる。米共同声明は複数形で企業と発見に言及し、現在用いられている暗号の一部に影響すると説明する一方、直ちに広範な脅威とは判断していない。NSAはこれを従来の量子計算の懸念に加わる脅威として位置付け、署名、ファームウェア、ハードウェア信頼根にも言及する。[^us-joint][^nsa-joint-html][^nsa]

**私の中心仮説は、政府が問題視しているのは「全暗号が既に破られた状態」ではなく、少なくとも一部方式の将来の安全余裕が、社会の移行所要時間に比べて予測しにくくなった状態である。** 公開4論文以外の研究結果が開示されている可能性は真剣に扱うべきだが、共同声明だけから別の特定成果の存在・内容を確定できない。

政府が脆弱性の詳細を伏せる理由として、調整開示、技術評価中、影響範囲の精査、実用化を助長しないための配慮、国家安全保障上の情報管理が考えられる。いずれも一般的な説明仮説であって、実際の非公表理由を知っているわけではない。非公表それ自体は攻撃の成功証拠にならない。

### 8.2 競合する仮説とその評価

仮説は相互排他的でない。発生確率を割り当てるに足る情報はないため、証拠との整合性と判断の頑健性で比較する。

| 仮説 | 支持する観測・反対材料 | 現時点の判断 |
| --- | --- | --- |
| H1: 理論研究と既存移行政策を契機とした予防的加速 | 6月の大統領令、10月NIST移行基準、従来からのHNDL対策。公開格子研究は実用攻撃ではない。一方、現用暗号への新たな発見という声明は単なる定例警告以上の内容。 | 確認済みの政策変化を説明する。これだけで非公開情報の全体を説明できるか不明。 |
| H2: 特定の公開鍵方式・パラメータについて従来より安全余裕が減った | NSAの現用暗号への言及、信頼根・署名の重視、限定した現時点評価と両立。具体的な方式・鍵長・計算量は出ていない。 | 重要な作業仮説。限定的な古典計算上の進展も排除できない。 |
| H3: 特定の現用方式について実用攻撃が一部主体に可能 | 即時かつ広範ではないという文言は、限定的・高コスト・特定条件の脅威を論理上排除しない。ただし公開再現、被害証拠、標準撤回は得られていない。 | 重大なストレスシナリオとして準備するが、事実認定しない。 |
| H4: 主流公開鍵暗号の広範な古典計算上の破綻 | これが成立すれば移行を急ぐ理由になる。しかし共同声明の限定評価、公開研究の実用性評価、従来政策との連続性と比べ、積極的な支持証拠が不足。 | 現段階で採用する結論ではない。実証が出れば直ちに再評価。 |
| H5: 今後も複数の数学的前提が継続して弱体化する | AIによる研究成果が複数の時期・対象で観測された。将来の進展速度、失敗数、研究資源、一般化可能性は未知。 | 一回限りの移行ではなく交換可能性と独立防御を重視する設計仮説。 |

暗号技術者Filippo ValsordaはNSA勧告の方式選択から256ビット級ECCへの懸念を読み取る仮説を提示した。報道による勧告の説明も弱い方式の排除とTLS 1.3への移行を示す。ただし、従来のCNSA選定・適用範囲・安全余裕方針でも強い方式の優先は説明でき、勧告の指定だけではP-256、secp256k1、X25519等のどれかが破られた証拠ではない。P-384やRSA-3072への暫定的切替は該当方式が影響外と確認され、適用標準・互換性が許す場合の選択肢に過ぎず、PQCの代替ではない。[^valsorda][^advisory-report][^nsa-hub]

### 8.3 推論の結論を変える証拠

対象方式、実用鍵長、攻撃モデル（古典／量子、必要な観測、特定条件）、必要な時間・計算・記憶資源、成功率、独立検証、現実の悪用、対応標準の変更を確認する。単一の数学的発見から世界の全暗号への波及を推定しない。反対に、公開4論文が実用的でないという評価から非公開の全成果も無害と結論しない。

今すぐ実行する価値があるのは、仮説H1〜H5のどれでも無駄になりにくい、既存標準での移行、長寿命秘密の保護、更新できない信頼根の識別、復旧能力の確保である。方式を特定した緊急失効や全面停止はH3以上を裏付ける具体的な適用条件に従う。今回の発見が古典計算上の暗号解読だという断定や、逆に量子計算だけの話という断定はいずれも避ける。

## 9. 追加確認した各国の対応と実装状況

| 組織・制度 | 確認できる内容 | 限界 |
| --- | --- | --- |
| カナダOSFI | 4月の金融機関向けAI技術リスク通知、11月のリスク見通しで9月の当局・業界交流を記録。 | 4月10日の非公開会合の具体的出席者・発言を確定する資料ではない。[^osfi][^osfi-outlook] |
| 英国BoE・FCA・財務省 | 5月15日共同声明、7月金融安定報告で当局・企業の会合とAI脆弱性発見リスクを確認。11月報告は先端AIによる暗号弱点も金融安定性の文脈で扱う。 | 米国との秘密情報共有内容・実効性は不明。[^boe-may][^boe-july][^boe-nov] |
| 英国NCSC | 12月2日、高優先度の移行を2031年1月1日までに完了する従来助言を強調。 | 全利用者の緊急停止・即時機器交換を要求していない。[^ncsc-urgent] |
| 米国NIST | 10月27日IR 8547最終版の公表。PQC移行の技術方針。 | 12月の発見を理由とする特定方式の撤回とは異なる。[^nist-ir] |
| 日本政府 | 2025年11月の中間とりまとめは原則2035年までの移行目標と2026年度の工程表策定を掲げる。 | 12月2日警告を受けた新しい国内命令や工程表の完了はこの調査で未確認。[^jp-roadmap] |
| 主要技術企業8社 | 米政府方針支持の共同文面をReuters報道で照合。 | 署名企業名は確認できるが、各社の移行完了・非公開結果へのアクセスは確認不能。[^industry-wire] |

日本総研の12月2日付論考も実用RSA破綻の噂と公開PQC研究を分離し、政府と企業の対応を論じている。政府の見解ではなく国内の独立した分析資料として位置付ける。[^jri]

### 防御が既に進んでいる具体例と限界

Cloudflareは12月1日に、人間による同社への通信の73%がPQCで暗号化されていると公表。全インターネットの73%、全顧客の通信、オリジンまでの全経路、署名・認証の73%という意味ではない。GitHubは9月22日にSSHハイブリッド鍵交換を追加した（データレジデンシーの米国リージョンを除く）。接続ごとの実際の交渉やユーザー／ホスト署名の耐量子化は別に評価する。[^cf][^github-ssh]

MicrosoftはWindows Secure BootのPQC移行に向け、UEFI 2.12予定の機能、複合署名、信頼根と失効変数、記憶容量などの機器要件を示した。27H2は対応準備の段階で既定有効ではなく、2028年の新規適格機器向け既定化は計画。未公開の最終仕様、未配布の証明書、旧機器の実対応を済んだものとして扱わない。これは暗号ライブラリ更新だけでは信頼根全体を更新できない実例である。[^secureboot]

## 10. 真正性の危機 — 機密性以外の防御設計

鍵交換に対する攻撃と署名偽造を分ける。署名の安全性が失われても、攻撃者には通信経路・配布経路・対象システムの到達性や権限、他の検証条件が必要である。暗号破綻だけで任意の装置や全資産を支配できるわけではない。一方、正しい命令と偽造命令を機械が見分けられなくなることは、単なる情報流出とは異なる構造的な問題である。

| 信頼の境界 | 条件付きの被害 | 暗号とは独立して残せる防御 |
| --- | --- | --- |
| HTTPS・VPN・SSH | 鍵交換が弱ければ記録通信の秘密性、認証署名が弱ければ相手真正性に影響。 | 経路分離、短命権限、独立した取引確認、通信単位での交渉結果の検証。 |
| パスキー・SSH鍵・クライアント証明書 | 対象署名方式が破られれば端末の秘密鍵隔離だけでは十分でない場合がある。 | 認証後の権限縮小、異常操作検知、独立した高影響操作の確認。現時点でフィッシング耐性を捨てない。 |
| TOTP・パスワード | 公開鍵方式の数学的破綻から直接は導けないが通信や認証サーバーへの侵害に弱い。 | 既存の認証防御を維持し、復旧経路・認証基盤の独立性を確認。 |
| OS・ドライバー・ファームウェア更新 | 署名偽造が配布・検証条件と組み合わさると防御基盤への波及。 | 更新経路の限定、段階導入、独立した既知正常イメージ、切戻しと起動後検証。 |
| CI/CD・自律エージェント | 認証または承認経路への侵害が自動実行を通じて被害を増幅。 | 内容の同一性、承認権限、実行権限を分け、外部命令の停止と限定運転を設計。 |
| 電子契約・行政・金融記録 | 署名の証拠価値が弱まり、真偽・帰属の判定が困難。 | 独立した監査記録・時刻証拠・会計照合・法的手続。過去署名が一律に無効になるとは限らない。 |
| 暗号資産 | 署名方式が破られ、必要な条件を満たすと本来の所有者の承認なしに支出条件を満たす危険。 | プロトコルの安全な移行、サービス側の監視・制限。物理ウォレットのみでは数学的弱点は解消しない。 |

BitcoinではECDSA・Schnorr署名とSHA-256等のハッシュ機能を分離する。署名方式の弱体化は採掘・ハッシュの同時破綻を意味しない。署名方式の変更は利用者単独で行えず、合意規則、ウォレット、取引所、既存資産の移行が関係する。今回は具体的な暗号資産の盗難・署名偽造やBIP案の採択を確認していない。銀行預金・証券についても暗号学的な真正性の問題と法的な権利、出金・決済・売却の一時的な不能は区別する。価格予測・個別銘柄推奨・個人資産の避難判断は本稿の対象外。

### 暗号方式の多様性と交換可能性

同じ数学的前提を共有するアルゴリズムを複数導入しても、共通の弱点には独立防御にならない。格子系KEM・署名、ハッシュ系署名、共通鍵、鍵配送、物理的アクセス制御を別々に評価する。非格子署名は鍵確立の代替ではない。ハイブリッドは標準化された安全な合成と失敗時の扱いが成立する場合に限り防御効果を期待できる。移行互換性のため旧署名だけでも承認する設計は、旧方式への信頼を残すことがある。

極端な危殆化でも、物理アクセス制限、独立した人・組織による確認、法的記録、事前共有秘密など、失敗原因が異なる防御は残り得る。ただし大規模な鍵配送・運用費用・真正性・可用性の問題があり、万能ではない。ワンタイムパッドも真にランダムな十分長い秘密を安全に配送し一度だけ利用する等の厳格な条件を必要とし、それ自体は真正性を保証しない。

### 11. 危機の段階と運用判断（Denno Watchの分析枠組み）

| 段階 | 判定する証拠 | 比例的な対応 |
| --- | --- | --- |
| S1: 公的警告・予防的移行加速 | 現状。具体的実用攻撃や被害未確認。 | 既存PQC移行を優先。保守更新、長期秘密、信頼根・復旧経路を確認。 |
| S2: 限定的弱体化 | 特定方式、適用条件、安全余裕の変化が信頼できる資料で特定。 | 影響対象を絞った更新、代替・段階移行。 |
| S3: 実用的な公開鍵攻撃 | 現用パラメータへの実用性を独立確認、または権威ある当局が対象を明示。 | 対象方式の新規利用抑制、失効・再発行、重要操作の追加制限。 |
| S4: 広範な悪用・業務影響 | 複数の実被害、信頼基盤・金融・供給網の連鎖。 | 影響経路の隔離、独立した取引照合と縮退運転、クリーン復旧。 |
| S5: 複数の暗号前提の実用破綻 | 独立する方式・機能の安全性喪失を複数確認。 | 利用可能な異種の信頼基盤で重要業務を限定継続、物理・制度的代替を使用。 |

この段階は政府のDEFCONや公式警戒区分ではない。S1は危機が小さいという判断ではなく、現時点の公開証拠で発動できる行動の区分である。事業者固有の侵害・安全上の異常があれば全社会の段階にかかわらず固有事故として対応する。

自動化基盤では通常運転、権限縮小、外部命令の隔離、復旧の状態遷移を考える。コミットハッシュ・exact-treeの一致は対象の同一性を確認するが、承認者の正当性やCI条件の健全性は保証しない。独立した正常状態の保存、外部命令の拒否、復旧時の信頼根・権限・検証条件の再構築が重要。日常の全操作に人間承認を増やすのではなく、権限拡張・破壊的操作・機密情報の外部送信など高影響境界に独立制御を置く。

## 12. 初動調査の結論と残存する不確実性

**観測されたのは暗号技術の全面崩壊ではなく、先端AIが既存暗号の安全余裕と、それを評価・更新する時間の前提を変え得るという危機である。** 4月以来の金融当局対応はその問題が技術部門だけに閉じないことを示す。12月の警告は特に更新困難な信頼根、長期秘密、共有サービスの同時移行が社会的なボトルネックになるという判断を強める。これは公表された事実からの分析であり、非公開攻撃の存在・実用性を認定しない。

| 残存事項 | 現時点の証拠・取得状態 | 何で解消できるか |
| --- | --- | --- |
| 政府に開示された研究の全体、モデル、対象方式 | 非公表。公開研究と同一と断定不能。 | 当局・研究者による具体的開示。 |
| 実用計算資源・攻撃成功率・悪用状況 | 公開根拠で不明。 | 実用パラメータでの独立評価、権威ある勧告、実被害の検証。 |
| 議会の機密説明会 | 要求の公表のみ、開催結果不明。 | 議会や関係機関の公開可能な報告。 |
| CIRG声明 | 一次本文を検索インデックスから取得。直接ページは取得エラー。 | 直接原本の再取得と版確認。 |
| 4論文と形式証明 | 固定Git treeのREADME・差異説明・ファイル一覧を取得。PDF全文・独立証明再実行は未完了。 | 原典全文と定義・論文・検査器の専門的独立照合。 |
| 米共同声明・NSA別添勧告等のPDF | 公式検索抽出・前回の本文抽出・報道で確認。画像照合、別添勧告原本の完全照合は未完了。 | PDF原本取得とページ単位の確認。 |
| 4月のカナダ・英国会合 | 公式の通知・後続報告を補強。指定日の会合原本・議事録は未確認。 | 出席機関の公式記録や公開議事録。 |
| 8社の共同声明 | Reutersが共同文面を報道。各社一次掲載は未取得。 | 原文掲載元の確認。 |
| 国内の12月警告への追加措置・各組織の実装 | 今回取得できた公開情報から未確定。 | 国家サイバー統括室・CRYPTREC・金融庁・日銀・業界の実装記録。 |

公開情報の不足は推論で事実に置き換えない。未公開事項は、公開されれば結論を変更し得る証拠として追跡する。今回の判断は個別システムの実構成監査、暗号の独立解読、資産価格予測ではない。既存の知見再検証制度で急変する分析（3日周期）とし、重要公表時は前倒しする。


[^fed]: Federal Reserve「Chair Powell's calendar, April 2026」（2026-04-07の日程）. https://www.federalreserve.gov/foia/files/chair-powell-calendar-042026.pdf
[^reuters-april]: Reuters「Bessent, Powell warned bank CEOs about Anthropic model risks, sources say」（2026-04-09/10）. https://www.reuters.com/business/finance/bessent-powell-warn-bank-ceos-about-anthropic-model-risks-bloomberg-news-reports-2026-04-10/
[^glasswing]: Anthropic「Project Glasswing」（2026-04-07）. https://www.anthropic.com/project/glasswing
[^expansion]: Anthropic「Expanding Project Glasswing」（2026-06-02）. https://www.anthropic.com/news/expanding-project-glasswing
[^eo]: White House「Securing the Nation Against Advanced Cryptographic Attacks」（2026-06-22）. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
[^hawk]: Anthropic「Discovering cryptographic weaknesses with Claude」（2026-07-28）. https://www.anthropic.com/research/discovering-cryptographic-weaknesses
[^ecdsa]: Anthropic「Claude reveals ECDSA curve origins」（2026-10-16）. https://www.anthropic.com/research/ecdsa-curve-origins
[^papers]: Anthropic「Four lattice papers and formalization」（2026-11-30）. https://github.com/anthropics/formal-math/tree/487d55985d80f85f6b749248c513ec43eae38336/lattices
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
[^paper-readme]: Anthropic「Four papers on lattices: a Lean 4 formalization」（2026-11-30）. https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/README.md
[^paper-departures]: Anthropic「Where the Lean statements differ from the papers」（2026-11-30）. https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/docs/departures.md
[^paper-pr]: Anthropic「Add lattices: four papers and their Lean formalization」（2026-11-30）. https://github.com/anthropics/formal-math/pull/66
[^ibm]: IBM「Claude helps probe the math behind quantum-safe security」（2026-11-30）. https://www.ibm.com/think/news/anthropic-claude-math-behind-quantum-safe-security
[^cf]: Cloudflare「Post-quantum cryptography is still safe」（2026-12-01）. https://blog.cloudflare.com/pq-is-still-safe/
[^valsorda]: Filippo Valsorda「What to Make of the NSA Advisory」（2026-12-02）. https://words.filippo.io/nsa-advisory/
[^nsa-joint-html]: NSA「Joint Statement from ONCD, NSA, and CISA on Recent Advances in Cryptographic and Cybersecurity Capabilities」（2026-12-02）. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[^industry-wire]: Reuters「Anthropic, others support US post-quantum encryption guidance」（2026-12-03）. https://www.reuters.com/legal/government/anthropic-others-support-us-post-quantum-encryption-guidance-2026-12-03/
[^osfi]: OSFI「Frontier Artificial Intelligence: Implications for Technology, Cyber Security, and Operational Resilience」（2026年4月）. https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/frontier-artificial-intelligence-implications-technology-cyber-security-operational-resilience
[^osfi-outlook]: OSFI「Annual Risk Outlook — Semi-annual update — Fiscal Year 2026-2027」（2026年11月）. https://www.osfi-bsif.gc.ca/en/about-osfi/reports-publications/annual-risk-outlook-semi-annual-update-fiscal-year-2026-2027
[^boe-may]: Bank of England「The Bank, FCA and HM Treasury joint statement on Frontier AI models and cyber resilience」（2026-05-15）. https://www.bankofengland.co.uk/news/2026/may/boe-fca-and-hm-treasury-joint-statement-on-frontier-ai-models-and-cyber-resilience
[^boe-july]: Bank of England「Financial Stability Report — July 2026」（2026年7月）. https://www.bankofengland.co.uk/financial-stability-report/2026/july-2026
[^boe-nov]: Bank of England「Financial Stability Report — November 2026」（2026年11月）. https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026
[^australia]: Australian Signals Directorate ACSC「AI and the future of cryptography」（2026-12-02）. https://www.cyber.gov.au/blog/ai-and-the-future-of-cryptography
[^jp-roadmap]: 政府関係府省庁連絡会議「政府機関等における耐量子計算機暗号（PQC）への移行について（中間とりまとめ）」（2025-11-20）. https://www.cas.go.jp/jp/seisaku/pqc/pdf/report_202511.pdf
[^nist-ir]: NIST「Transition to PQC Standards — NIST IR 8547」（2026-10-27）. https://csrc.nist.gov/News/2026/transition-to-pqc-standards-nist-ir-8547
[^nsa-hub]: NSA「Post-Quantum Cryptography Resource Hub」（2026-12-02掲載）. https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/
[^github-ssh]: GitHub「Security improvements for SSH」（2026-09-22）. https://github.blog/changelog/2026-09-22-security-improvements-for-ssh/
[^secureboot]: Microsoft「PQC UEFI Secure Boot Requirements for Windows Devices」（2026年11月）. https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/pqc-uefi-secure-boot-requirements-windows-devices
[^advisory-report]: iTnews「NSA says get off TLS 1.2 to start post-quantum migration」（2026-12-03）. https://www.itnews.com.au/news/nsa-says-get-off-tls-12-to-start-post-quantum-migration-630834
[^nature]: Nature「Anthropic releases quantum code-breaking algorithm — but the Internet is safe for now」（2026-12-01）. https://www.nature.com/articles/d41586-026-03913-3
[^jri]: 日本総合研究所「暗号がAIに破られたら」（2026-12-02）. https://www.jri.co.jp/page.jsp?id=125731
