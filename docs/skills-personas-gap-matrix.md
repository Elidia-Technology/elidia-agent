# Elidia Agent v3 — Skills & Personas Gap Matrix (Phase 0)

Repository: `elidia-agent-cli` · branch `build/bootstrap-unsigned` · HEAD `e9f7d97`

Directive: *Master implementation prompt — Elidia Agent v3* (18 domains, 360 items). This matrix maps each directive item to what already exists in the repository.

> **Status: the plan this matrix describes has been delivered.** All 17 batches
> (D01–D17 plus the §5 security personas) are committed on `build/bootstrap-unsigned`
> — 488 skills (312 bundled + 176 optional) and 108 built-in personas at HEAD
> `8452c96`. This document is the Phase-0 snapshot and is kept as the record of the
> gap that existed before the work started; the current inventory is
> [skills-personas-inventory.md](skills-personas-inventory.md).

## Method

- Scanned every `SKILL.md` under `skills/` and `optional-skills/` (frontmatter `name`, `description`, `metadata.elidia.tags`) and every `persona(...)` call under `elidia_cli/personas/builtin/`.
- **covered** — an existing skill or persona description/tags clearly match the item.
- **extend** — an existing skill or persona partially covers it (subset or adjacent capability).
- **new** — nothing in the repository matches; a new skill is required.
- Matching is strict: a `covered` row always names the skill/persona whose description or tags were read.

## Overall summary

| Metric | Count |
|---|---|
| Directive items | 360 |
| Covered | 36 |
| Extend | 139 |
| New | 185 |
| Distinct existing skills reused | 94 |
| Distinct existing personas reused | 18 |
| Skill work required (extend + new) | 324 |

### Expected Phase 1 / Phase 2 counts

| Phase | Deliverable | Count |
|---|---|---|
| Phase 1 — skills | new `SKILL.md` for **new** items | 185 |
| Phase 1 — skills | **extend** existing skill (or add new skill built on it) | 139 |
| Phase 2 — personas | new personas (directive list, incl. section 5) | 91 |
| Phase 2 — personas | extend existing persona | 27 |
| Phase 2 — personas | already covered by an existing persona | 11 |

Directive persona slots: 129 (covered 11, extend 27, new 91).

## D01 — Filmmaking, Cinema & Movie Production

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 1 | Film Direction | new | — | No film-direction skill or persona. |
| 2 | Cinematography | new | — | No cinematography skill or persona. |
| 3 | Screenwriting | new | — | No screenwriting skill; songwriting-and-ai-music is songs only. |
| 4 | Story Development | new | — | No story-development skill. |
| 5 | Storyboarding | new | — | No storyboarding skill. |
| 6 | Shot Composition | new | — | No shot-composition skill. |
| 7 | Camera Operation | new | — | No camera-operation skill. |
| 8 | Lighting Design | new | — | No lighting-design skill. |
| 9 | Production Design | new | — | No production-design skill. |
| 10 | Art Direction | new | — | No art-direction skill. |
| 11 | Film Editing | new | — | No film-editing skill. |
| 12 | Color Grading | new | — | No color-grading skill. |
| 13 | Visual Effects | new | — | No VFX skill. |
| 14 | CGI Production | extend | skill:blender-mcp (optional-skills/creative/blender-mcp/SKILL.md) | blender-mcp creates 3D objects/materials/animations in Blender; no CGI pipeline skill. |
| 15 | 3D Animation | extend | skill:blender-mcp (optional-skills/creative/blender-mcp/SKILL.md) | blender-mcp animates 3D objects in Blender; no dedicated 3D-animation skill. |
| 16 | Character Development | new | — | No character-development skill. |
| 17 | Dialogue Writing | new | — | No dialogue-writing skill. |
| 18 | Film Budgeting | new | — | No film-budgeting skill. |
| 19 | Production Management | extend | skill:kanban-video-orchestrator (optional-skills/creative/kanban-video-orchestrator/SKILL.md) | kanban-video-orchestrator coordinates a multi-agent video production pipeline; no crew/schedule/budget management. |
| 20 | Film Distribution | new | — | No film-distribution skill. |

## D02 — Advertising & Creative Production

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 21 | Advertising Strategy | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager persona (campaigns, channels, budget) is marketing, not advertising-specific. |
| 22 | Commercial Scriptwriting | new | — | No commercial-scriptwriting skill. |
| 23 | Advertisement Storyboarding | new | — | No ad-storyboarding skill. |
| 24 | Creative Concept Development | extend | skill:ideation (skills/creative/creative-ideation/SKILL.md) | ideation generates project ideas via creative constraints; not advertising concept development. |
| 25 | Brand Campaign Development | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager persona handles campaigns/channels/budget; no brand-campaign skill. |
| 26 | Product Advertisement Creation | new | — | No product-ad creation skill. |
| 27 | Video Advertisement Production | extend | skill:kanban-video-orchestrator (optional-skills/creative/kanban-video-orchestrator/SKILL.md) | kanban-video-orchestrator handles product/marketing video pipelines; not ad-specific. |
| 28 | Social Media Advertisement Creation | new | — | xurl posts to X/Twitter only; no ad-creation skill. |
| 29 | Advertising Psychology | new | — | No advertising-psychology skill. |
| 30 | Creative Copywriting | extend | persona:creative (elidia_cli/personas/builtin/creative.py) | creative persona (Creative Director: concepts, copy, narrative); no copywriting skill. |
| 31 | Commercial Photography | new | — | aiutils-image-generation generates images; no commercial-photography skill. |
| 32 | Product Photography | new | — | aiutils-image-generation generates images; no product-photography skill. |
| 33 | Motion Graphics | extend | skill:hyperframes (optional-skills/creative/hyperframes/SKILL.md) | hyperframes builds HTML video compositions/animated title cards; not general motion graphics. |
| 34 | Promotional Video Production | extend | skill:kanban-video-orchestrator (optional-skills/creative/kanban-video-orchestrator/SKILL.md) | kanban-video-orchestrator orchestrates product/marketing video pipelines; not promo-specific. |
| 35 | Advertising Performance Analysis | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager persona ties campaign choices to metrics; no ad-analytics skill. |

## D03 — Music, Singing & Audio Production

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 36 | Music Composition | extend | persona:musician (elidia_cli/personas/builtin/creative.py); skill:songwriting-and-ai-music (skills/creative/songwriting-and-ai-music/SKILL.md) | musician persona (composition/theory/production) + songwriting skill; no composition skill. |
| 37 | Songwriting | covered | skill:songwriting-and-ai-music (skills/creative/songwriting-and-ai-music/SKILL.md) | Songwriting craft and Suno AI music prompts. |
| 38 | Singing Technique | new | — | aiutils-audio-generation synthesises speech/music; no singing-technique skill. |
| 39 | Vocal Training | new | — | No vocal-training skill. |
| 40 | Music Arrangement | extend | persona:musician (elidia_cli/personas/builtin/creative.py) | musician persona outputs arrangement notes; no arrangement skill. |
| 41 | Music Theory | extend | persona:musician (elidia_cli/personas/builtin/creative.py) | musician persona covers theory; no music-theory skill. |
| 42 | Music Production | extend | persona:musician (elidia_cli/personas/builtin/creative.py); skill:songwriting-and-ai-music (skills/creative/songwriting-and-ai-music/SKILL.md) | musician persona (production) + songwriting skill; no production skill. |
| 43 | Audio Engineering | new | — | No audio-engineering skill (recording/mixing/mastering). |
| 44 | Sound Design | extend | skill:aiutils-audio-generation (skills/aiutils/aiutils-audio-generation/SKILL.md) | aiutils-audio-generation generates sound effects; no sound-design workflow. |
| 45 | Mixing | new | — | No mixing skill. |
| 46 | Mastering | new | — | No mastering skill. |
| 47 | Instrumentation | extend | persona:musician (elidia_cli/personas/builtin/creative.py) | musician persona takes instrumentation input; no instrumentation skill. |
| 48 | Background Score Composition | new | — | No background-score skill. |
| 49 | Film Scoring | new | — | No film-scoring skill. |
| 50 | Podcast Production | extend | skill:whisper (optional-skills/mlops/whisper/SKILL.md) | whisper transcribes podcast audio; no podcast-production skill. |
| 51 | Voiceover Production | extend | skill:aiutils-audio-generation (skills/aiutils/aiutils-audio-generation/SKILL.md) | aiutils-audio-generation generates speech (TTS); no voiceover-production workflow. |
| 52 | Audio Restoration | new | — | No audio-restoration skill. |
| 53 | Music Analysis | extend | skill:songsee (skills/media/songsee/SKILL.md) | songsee extracts audio spectrograms/features; not music analysis. |
| 54 | Rhythm and Melody Development | new | — | No rhythm/melody skill. |
| 55 | Music Publishing Research | new | — | No music-publishing-research skill. |

## D04 — Enterprise & Business Management

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 56 | Business Strategy | extend | persona:business (elidia_cli/personas/builtin/business.py) | business persona (Business Strategist); no strategy skill. |
| 57 | Business Planning | extend | persona:business (elidia_cli/personas/builtin/business.py) | business persona covers planning-adjacent strategy; no planning skill. |
| 58 | Business Model Development | extend | persona:business (elidia_cli/personas/builtin/business.py) | business persona (strategy/operations/market analysis); no business-model skill. |
| 59 | Market Research | extend | skill:deep-research (skills/research/deep-research/SKILL.md); skill:searxng-search (optional-skills/research/searxng-search/SKILL.md) | deep-research is generic investigation; no market-research skill. |
| 60 | Competitive Intelligence | extend | skill:osint-investigation (optional-skills/research/osint-investigation/SKILL.md); skill:domain-intel (optional-skills/research/domain-intel/SKILL.md) | osint-investigation (public records) + domain-intel (domain recon); no competitive-intelligence skill. |
| 61 | Enterprise Architecture | new | — | architecture-diagram only renders diagrams; no EA skill/persona. |
| 62 | Business Process Optimization | extend | persona:operations_manager (elidia_cli/personas/builtin/business.py) | operations_manager persona (process mapping, bottlenecks); no skill. |
| 63 | Operations Management | extend | persona:operations_manager (elidia_cli/personas/builtin/business.py) | operations_manager persona; no operations skill. |
| 64 | Project Management | extend | persona:project_manager (elidia_cli/personas/builtin/business.py) | project_manager persona; no project-management skill. |
| 65 | Product Management | extend | persona:product_manager (elidia_cli/personas/builtin/business.py) | product_manager persona; no product-management skill. |
| 66 | Risk Management | extend | persona:business (elidia_cli/personas/builtin/business.py) | business persona outputs a risk/assumption register; no risk-management skill. |
| 67 | Corporate Governance | new | — | No corporate-governance skill. |
| 68 | Strategic Planning | extend | persona:business (elidia_cli/personas/builtin/business.py) | business persona (strategy); no strategic-planning skill. |
| 69 | Business Intelligence | new | — | No BI/dashboard skill. |
| 70 | Business Development | extend | persona:sales (elidia_cli/personas/builtin/business.py); persona:business (elidia_cli/personas/builtin/business.py) | sales persona (qualification, proposals, pipeline); no BD skill. |
| 71 | Financial Planning | extend | skill:3-statement-model (optional-skills/finance/3-statement-model/SKILL.md); skill:excel-author (optional-skills/finance/excel-author/SKILL.md) | 3-statement-model + excel-author build models; no FP&A planning skill. |
| 72 | Procurement Management | new | — | No procurement skill. |
| 73 | Vendor Management | new | — | No vendor-management skill. |
| 74 | Startup Development | new | — | No startup skill/persona. |
| 75 | Investor Relations | extend | skill:pptx-author (optional-skills/finance/pptx-author/SKILL.md) | pptx-author builds pitch decks/earnings notes; no IR workflow skill. |
| 76 | Pitch Deck Development | covered | skill:pptx-author (optional-skills/finance/pptx-author/SKILL.md) | pptx-author explicitly builds pitch decks, IC memos, earnings notes. |
| 77 | Grant Research | new | — | No grant-research skill. |
| 78 | Grant Application Preparation | new | — | No grant-application skill. |
| 79 | Enterprise Digital Transformation | new | — | No digital-transformation skill. |
| 80 | Organizational Development | extend | persona:hr_manager (elidia_cli/personas/builtin/business.py) | hr_manager persona (hiring, policy, onboarding); no OD skill. |

## D05 — Legal, Regulatory & Compliance

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 81 | Legal Research | extend | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md); skill:osint-investigation (optional-skills/research/osint-investigation/SKILL.md) | aiutils-legal-analysis analyses contracts/compliance/regulation; osint-investigation has court records; no legal-research skill. |
| 82 | Indian Law Research | new | — | No India-specific legal source/capability. |
| 83 | International Law Research | new | — | No international-law skill. |
| 84 | Corporate Law Research | extend | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md) | aiutils-legal-analysis is generic legal analysis; no corporate-law research skill. |
| 85 | Contract Analysis | covered | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md) | Structured legal analysis of contracts, compliance and regulation. |
| 86 | Contract Drafting Assistance | extend | persona:legal (elidia_cli/personas/builtin/legal.py); skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md) | legal persona produces clause redlines; no drafting skill. |
| 87 | Regulatory Compliance | covered | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md) | aiutils-legal-analysis covers compliance and regulation. |
| 88 | Data Protection Compliance | extend | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md) | generic compliance analysis only; no data-protection-specific sources. |
| 89 | Intellectual Property Research | new | — | No IP research skill. |
| 90 | Patent Research | new | — | No patent-research skill. |
| 91 | Trademark Research | new | — | No trademark-research skill. |
| 92 | Copyright Research | new | — | No copyright-research skill. |
| 93 | Employment Law Research | extend | persona:hr_manager (elidia_cli/personas/builtin/business.py) | hr_manager persona is jurisdiction-aware on employment questions; no employment-law skill. |
| 94 | Tax Law Research | extend | persona:accountant (elidia_cli/personas/builtin/finance.py) | accountant persona is jurisdiction-aware on tax rules; no tax-law skill. |
| 95 | Cyber Law Research | new | — | No cyber-law skill. |
| 96 | Legal Document Analysis | covered | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md); skill:ocr-and-documents (skills/productivity/ocr-and-documents/SKILL.md) | aiutils-legal-analysis + ocr-and-documents for scanned legal documents. |
| 97 | Case Law Research | extend | skill:osint-investigation (optional-skills/research/osint-investigation/SKILL.md) | osint-investigation includes CourtListener court records; no case-law research skill. |
| 98 | Litigation Research Support | extend | skill:osint-investigation (optional-skills/research/osint-investigation/SKILL.md) | CourtListener court records only; no litigation-support workflow. |
| 99 | Compliance Auditing | extend | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md) | compliance analysis exists; no audit procedure skill. |
| 100 | Legal Risk Assessment | extend | skill:aiutils-legal-analysis (skills/aiutils/aiutils-legal-analysis/SKILL.md); persona:legal (elidia_cli/personas/builtin/legal.py) | legal persona issue-spotting memo; no risk-assessment skill. |
| 101 | Policy Analysis | extend | persona:legal (elidia_cli/personas/builtin/legal.py) | legal persona takes policy documents; no policy-analysis skill. |
| 102 | Regulatory Change Monitoring | extend | skill:watchers (optional-skills/devops/watchers/SKILL.md); skill:blogwatcher (skills/research/blogwatcher/SKILL.md) | watchers/blogwatcher monitor feeds; no regulatory source set. |

## D06 — Medical, Healthcare & Biomedical Research

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 103 | Medical Literature Research | covered | skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md) | Summarises medical and clinical literature with evidence discipline. |
| 104 | Clinical Research Analysis | extend | skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md); persona:medical (elidia_cli/personas/builtin/medical.py) | medical persona + literature summariser; no clinical-trial analysis skill. |
| 105 | Medical Data Analysis | extend | persona:data_analyst (elidia_cli/personas/builtin/technology.py); skill:jupyter-live-kernel (skills/data-science/jupyter-live-kernel/SKILL.md) | data_analyst persona + jupyter kernel; no medical-data skill. |
| 106 | Disease Research | extend | skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md) | medical literature summariser only; no disease-research workflow. |
| 107 | Disease Mechanism Analysis | extend | skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md) | medical literature summariser only; no mechanism-analysis skill. |
| 108 | Medical Imaging Analysis | new | — | No medical-imaging skill (segment-anything-model is generic segmentation). |
| 109 | Medical Diagnosis Research Support | extend | skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md) | medical persona explicitly does not diagnose; research support only. |
| 110 | Differential Diagnosis Research Support | extend | skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md) | literature summariser only; no differential-diagnosis skill. |
| 111 | Drug Discovery Research | covered | skill:drug-discovery (optional-skills/research/drug-discovery/SKILL.md) | Pharmaceutical research assistant for drug discovery workflows (ChEMBL, Lipinski, ADMET, DDI). |
| 112 | Drug Target Identification | extend | skill:drug-discovery (optional-skills/research/drug-discovery/SKILL.md) | drug-discovery covers compounds/ADMET/lead optimisation; no target-identification workflow. |
| 113 | Drug Repurposing Research | extend | skill:drug-discovery (optional-skills/research/drug-discovery/SKILL.md) | drug-discovery has no repurposing-specific workflow. |
| 114 | Molecular Biology Research | extend | skill:bioinformatics (optional-skills/research/bioinformatics/SKILL.md) | bioinformatics gateway covers structural biology/genomics; no molecular-biology skill. |
| 115 | Genomics Research | covered | skill:bioinformatics (optional-skills/research/bioinformatics/SKILL.md) | bioinformatics explicitly covers genomics, variant calling, pharmacogenomics. |
| 116 | Proteomics Research | extend | skill:bioinformatics (optional-skills/research/bioinformatics/SKILL.md) | bioinformatics gateway does not name proteomics explicitly; verify in bioSkills catalogue. |
| 117 | Bioinformatics | covered | skill:bioinformatics (optional-skills/research/bioinformatics/SKILL.md) | Gateway to 400+ bioinformatics skills. |
| 118 | Biotechnology Research | new | — | No biotech skill. |
| 119 | Biomedical Engineering | new | — | No biomedical-engineering skill. |
| 120 | Pharmaceutical Research | covered | skill:drug-discovery (optional-skills/research/drug-discovery/SKILL.md) | drug-discovery is a pharmaceutical research assistant. |
| 121 | Clinical Trial Research | new | — | No clinical-trial design/analysis skill. |
| 122 | Pharmacology Research | extend | skill:drug-discovery (optional-skills/research/drug-discovery/SKILL.md) | drug-discovery covers clinical pharmacology; no pharmacology skill. |
| 123 | Toxicology Research | extend | skill:drug-discovery (optional-skills/research/drug-discovery/SKILL.md) | ADMET covers toxicity; no toxicology skill. |
| 124 | Cancer Biology Research | new | — | No cancer-biology skill. |
| 125 | Oncology Research | new | — | No oncology skill. |
| 126 | Cancer Detection Research | new | — | No cancer-detection skill. |
| 127 | Biomarker Discovery | extend | skill:bioinformatics (optional-skills/research/bioinformatics/SKILL.md) | genomics/transcriptomics exist; no biomarker-discovery workflow. |
| 128 | Immunology Research | new | — | No immunology skill. |
| 129 | Neuroscience Research | new | — | No neuroscience skill. |
| 130 | Epidemiology Research | new | — | No epidemiology skill. |
| 131 | Medical Literature Systematic Review | extend | skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md); skill:deep-research (skills/research/deep-research/SKILL.md) | literature summariser + generic deep research; no systematic-review (PRISMA) methodology. |
| 132 | Therapeutic Candidate Evaluation | extend | skill:drug-discovery (optional-skills/research/drug-discovery/SKILL.md) | drug-discovery lead optimisation/ADMET; no candidate-evaluation skill. |

## D07 — Sales, Marketing, SEO & Content

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 133 | Sales Strategy | extend | persona:sales (elidia_cli/personas/builtin/business.py) | sales persona (Sales Lead); no sales-strategy skill. |
| 134 | Lead Generation | extend | persona:sales (elidia_cli/personas/builtin/business.py) | sales persona qualifies leads; no lead-generation skill. |
| 135 | Lead Qualification | covered | persona:sales (elidia_cli/personas/builtin/business.py) | sales persona explicitly qualifies (budget, authority, need, timeline). |
| 136 | Sales Prospecting | extend | persona:sales (elidia_cli/personas/builtin/business.py) | sales persona; no prospecting skill. |
| 137 | Sales Negotiation | extend | persona:sales (elidia_cli/personas/builtin/business.py) | sales persona; no negotiation skill. |
| 138 | Sales Funnel Optimization | extend | persona:sales (elidia_cli/personas/builtin/business.py) | sales persona pipeline forecast; no funnel skill. |
| 139 | CRM Management | extend | skill:airtable (skills/productivity/airtable/SKILL.md) | airtable is a generic record store; no CRM integration skill. |
| 140 | Email Marketing | new | — | himalaya is an IMAP/SMTP client, not email marketing. |
| 141 | Marketing Automation | new | — | No marketing-automation skill. |
| 142 | Digital Marketing | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager persona (channels, budget, metrics); no digital-marketing skill. |
| 143 | SEO Strategy | extend | persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | seo_specialist persona; no SEO-strategy skill. |
| 144 | Technical SEO | covered | persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | seo_specialist persona explicitly does technical SEO with evidence and fixes. |
| 145 | On-Page SEO | covered | persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | seo_specialist persona outputs on-page recommendations. |
| 146 | Off-Page SEO | extend | persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | seo_specialist covers technical/content SEO; off-page/backlinks not covered. |
| 147 | Local SEO | extend | persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | seo_specialist; no local-SEO workflow. |
| 148 | Keyword Research | covered | persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | seo_specialist persona outputs keyword map with intent. |
| 149 | Competitor SEO Analysis | extend | persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | seo_specialist; no competitor-analysis workflow. |
| 150 | Content Strategy | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py); persona:seo_specialist (elidia_cli/personas/builtin/marketing.py) | marketing_manager content calendar + seo_specialist content briefs; no content-strategy skill. |
| 151 | Content Writing | extend | persona:writer (elidia_cli/personas/builtin/creative.py) | writer persona (prose/editing); no content-writing skill. |
| 152 | Technical Writing | extend | skill:code-wiki (optional-skills/software-development/code-wiki/SKILL.md) | code-wiki generates code wiki docs; no technical-writing skill. |
| 153 | Copywriting | extend | persona:creative (elidia_cli/personas/builtin/creative.py) | creative persona (concepts, copy, narrative); no copywriting skill. |
| 154 | Social Media Management | extend | skill:xurl (skills/social-media/xurl/SKILL.md) | xurl manages X/Twitter only; no multi-platform social skill. |
| 155 | Social Media Strategy | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager channels; no social-strategy skill. |
| 156 | Brand Management | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager (brand guidelines, brand work); no brand skill. |
| 157 | Reputation Management | new | — | No reputation-management skill. |
| 158 | Conversion Rate Optimization | new | — | No CRO skill. |
| 159 | Marketing Analytics | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager (metrics, analytics exports); no analytics skill. |
| 160 | Campaign Performance Analysis | extend | persona:marketing_manager (elidia_cli/personas/builtin/marketing.py) | marketing_manager; no campaign-analytics skill. |

## D08 — Career, Education, Learning & Lifestyle

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 161 | Career Planning | new | — | No career-planning skill/persona. |
| 162 | Resume Development | new | — | No resume skill. |
| 163 | Interview Preparation | new | — | No interview-prep skill. |
| 164 | Professional Development | new | — | No professional-development skill. |
| 165 | Skill Gap Analysis | new | — | No skill-gap skill. |
| 166 | Personalized Learning | extend | persona:student (elidia_cli/personas/builtin/education.py) | student persona (Tutor: learning and revision); no personalized-learning skill. |
| 167 | Curriculum Development | new | — | No curriculum skill. |
| 168 | Educational Research | new | — | No educational-research skill. |
| 169 | Technical Tutoring | extend | persona:student (elidia_cli/personas/builtin/education.py) | student persona is a tutor; no technical-tutoring skill. |
| 170 | Learning Path Creation | extend | persona:student (elidia_cli/personas/builtin/education.py) | student persona outputs a revision plan; no learning-path skill. |
| 171 | Productivity Optimization | new | — | No productivity skill. |
| 172 | Time Management | new | — | No time-management skill. |
| 173 | Personal Goal Management | new | — | No goal-management skill. |
| 174 | Lifestyle Planning | extend | skill:fitness-nutrition (optional-skills/health/fitness-nutrition/SKILL.md) | fitness-nutrition (gym/nutrition planner); not general lifestyle planning. |
| 175 | Professional Communication | new | — | No professional-communication skill. |
| 176 | Public Speaking | new | — | No public-speaking skill. |
| 177 | Critical Thinking | extend | skill:one-three-one-rule (optional-skills/communication/one-three-one-rule/SKILL.md) | one-three-one-rule is a technical decision framework; not critical thinking. |
| 178 | Knowledge Management | extend | skill:obsidian (skills/note-taking/obsidian/SKILL.md); skill:qmd (optional-skills/research/qmd/SKILL.md); skill:siyuan (optional-skills/productivity/siyuan/SKILL.md); skill:llm-wiki (skills/research/llm-wiki/SKILL.md) | Note/KB tools exist; no knowledge-management methodology skill. |

## D09 — Software, Web & Mobile Development

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 179 | Software Architecture | extend | persona:engineering (elidia_cli/personas/builtin/technology.py); skill:architecture-diagram (skills/creative/architecture-diagram/SKILL.md) | engineering persona (architecture trade-offs) + diagram skill; no architecture skill. |
| 180 | Backend Development | new | — | No backend-development skill. |
| 181 | Frontend Development | extend | skill:claude-design (skills/creative/claude-design/SKILL.md) | claude-design makes one-off HTML artifacts; not frontend development. |
| 182 | Full-Stack Development | new | — | No full-stack skill. |
| 183 | Website Development | new | — | No website-development skill (here.now only publishes static sites). |
| 184 | Web Application Development | new | — | page-agent embeds an in-page agent, not web-app development. |
| 185 | Mobile Application Development | new | — | No mobile-development skill. |
| 186 | API Development | extend | skill:rest-graphql-debug (optional-skills/software-development/rest-graphql-debug/SKILL.md) | rest-graphql-debug debugs APIs; no API-development skill. |
| 187 | Database Architecture | new | — | No database-architecture skill. |
| 188 | Database Optimization | new | — | No database-optimization skill. |
| 189 | DevOps Engineering | extend | skill:docker-management (optional-skills/devops/docker-management/SKILL.md) | docker-management covers containers only; no DevOps skill. |
| 190 | Cloud Architecture | extend | skill:lambda-labs-gpu-cloud (optional-skills/mlops/lambda-labs/SKILL.md); skill:modal-serverless-gpu (optional-skills/mlops/modal/SKILL.md); skill:architecture-diagram (skills/creative/architecture-diagram/SKILL.md) | GPU cloud skills + cloud diagrams; no cloud-architecture skill. |
| 191 | CI/CD Engineering | extend | skill:github-pr-workflow (skills/github/github-pr-workflow/SKILL.md) | github-pr-workflow includes CI/merge; no CI/CD skill. |
| 192 | Software Testing | extend | skill:test-driven-development (skills/software-development/test-driven-development/SKILL.md); skill:dogfood (skills/dogfood/SKILL.md) | TDD practice + exploratory QA; no software-testing skill. |
| 193 | Quality Assurance | extend | skill:dogfood (skills/dogfood/SKILL.md) | dogfood is exploratory QA of web apps; no QA skill. |
| 194 | Code Review | covered | skill:github-code-review (skills/github/github-code-review/SKILL.md); skill:requesting-code-review (skills/software-development/requesting-code-review/SKILL.md) | github-code-review (PR review) + requesting-code-review (pre-commit review). |
| 195 | Performance Optimization | new | — | Model-level perf skills exist (optimizing-attention-flash/tensorrt-llm); no app performance skill. |
| 196 | Application Security | extend | skill:web-pentest (optional-skills/security/web-pentest/SKILL.md) | web-pentest is pentesting, not secure application development. |
| 197 | Distributed Systems Engineering | new | — | No distributed-systems skill. |
| 198 | Microservices Architecture | new | — | No microservices skill. |
| 199 | System Integration | new | — | No system-integration skill. |
| 200 | Technical Documentation | extend | skill:code-wiki (optional-skills/software-development/code-wiki/SKILL.md) | code-wiki generates wiki docs/Mermaid; no documentation skill. |

## D10 — Artificial Intelligence & Machine Learning

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 201 | AI Architecture | new | — | No AI-architecture skill. |
| 202 | Machine Learning Engineering | extend | skill:pytorch-lightning (optional-skills/mlops/pytorch-lightning/SKILL.md); skill:huggingface-accelerate (optional-skills/mlops/accelerate/SKILL.md); skill:weights-and-biases (skills/mlops/evaluation/weights-and-biases/SKILL.md) | Training frameworks + experiment tracking; no ML-engineering skill. |
| 203 | Deep Learning | extend | skill:pytorch-lightning (optional-skills/mlops/pytorch-lightning/SKILL.md); skill:pytorch-fsdp (optional-skills/mlops/pytorch-fsdp/SKILL.md) | PyTorch frameworks; no deep-learning skill. |
| 204 | LLM Application Development | extend | skill:dspy (skills/mlops/research/dspy/SKILL.md); skill:guidance (optional-skills/mlops/guidance/SKILL.md); skill:outlines (optional-skills/mlops/inference/outlines/SKILL.md); skill:instructor (optional-skills/mlops/instructor/SKILL.md) | Prompt/structured-output libraries; no LLM-app-development skill. |
| 205 | LLM Fine-Tuning | covered | skill:fine-tuning-with-trl (optional-skills/mlops/training/trl-fine-tuning/SKILL.md); skill:peft-fine-tuning (optional-skills/mlops/peft/SKILL.md); skill:unsloth (optional-skills/mlops/training/unsloth/SKILL.md); skill:axolotl (optional-skills/mlops/training/axolotl/SKILL.md) | Four dedicated fine-tuning skills (TRL, PEFT/LoRA, Unsloth, Axolotl). |
| 206 | Model Training | covered | skill:pytorch-lightning (optional-skills/mlops/pytorch-lightning/SKILL.md); skill:huggingface-accelerate (optional-skills/mlops/accelerate/SKILL.md); skill:distributed-llm-pretraining-torchtitan (optional-skills/mlops/torchtitan/SKILL.md) | Training frameworks covering single-node and distributed pretraining. |
| 207 | Model Evaluation | covered | skill:evaluating-llms-harness (skills/mlops/evaluation/lm-evaluation-harness/SKILL.md) | lm-eval-harness benchmarks LLMs (MMLU, GSM8K, ...). |
| 208 | Dataset Preparation | covered | skill:nemo-curator (optional-skills/mlops/nemo-curator/SKILL.md) | GPU-accelerated data curation, dedup, quality filtering, PII redaction. |
| 209 | Synthetic Data Generation | new | — | No synthetic-data skill (nemo-curator is curation). |
| 210 | Retrieval-Augmented Generation | covered | skill:aiutils-knowledge-base (skills/aiutils/aiutils-knowledge-base/SKILL.md) | AiUtils RAG knowledge base for document retrieval. |
| 211 | Vector Database Engineering | covered | skill:chroma (optional-skills/mlops/chroma/SKILL.md); skill:faiss (optional-skills/mlops/faiss/SKILL.md); skill:qdrant-vector-search (optional-skills/mlops/qdrant/SKILL.md); skill:pinecone (optional-skills/mlops/pinecone/SKILL.md) | Four dedicated vector-database skills. |
| 212 | Agent Development | extend | skill:elidia-agent (skills/autonomous-ai-agents/elidia-agent/SKILL.md) | elidia-agent configures/extends Elidia Agent; no agent-development skill. |
| 213 | Multi-Agent Orchestration | covered | skill:kanban-orchestrator (skills/devops/kanban-orchestrator/SKILL.md); skill:subagent-driven-development (skills/software-development/subagent-driven-development/SKILL.md) | kanban-orchestrator decomposition/routing + subagent-driven-development. |
| 214 | MCP Integration | covered | skill:native-mcp (skills/mcp/native-mcp/SKILL.md); skill:fastmcp (optional-skills/mcp/fastmcp/SKILL.md); skill:mcporter (optional-skills/mcp/mcporter/SKILL.md) | native-mcp (client), fastmcp (server), mcporter (CLI). |
| 215 | AI Evaluation | covered | skill:evaluating-llms-harness (skills/mlops/evaluation/lm-evaluation-harness/SKILL.md) | LLM benchmark evaluation. |
| 216 | Prompt Engineering | extend | skill:dspy (skills/mlops/research/dspy/SKILL.md); skill:guidance (optional-skills/mlops/guidance/SKILL.md); skill:outlines (optional-skills/mlops/inference/outlines/SKILL.md); skill:instructor (optional-skills/mlops/instructor/SKILL.md) | Prompt optimisation/constrained generation libraries; no prompt-engineering skill. |
| 217 | Model Optimization | extend | skill:optimizing-attention-flash (optional-skills/mlops/flash-attention/SKILL.md); skill:tensorrt-llm (optional-skills/mlops/tensorrt-llm/SKILL.md); skill:serving-llms-vllm (skills/mlops/inference/vllm/SKILL.md) | Model-level optimisation skills; no general model-optimisation skill. |
| 218 | Quantization | extend | skill:tensorrt-llm (optional-skills/mlops/tensorrt-llm/SKILL.md); skill:serving-llms-vllm (skills/mlops/inference/vllm/SKILL.md); skill:llama-cpp (skills/mlops/inference/llama-cpp/SKILL.md) | Quantization is a feature inside serving skills; no dedicated quantization skill. |
| 219 | Model Deployment | covered | skill:serving-llms-vllm (skills/mlops/inference/vllm/SKILL.md); skill:tensorrt-llm (optional-skills/mlops/tensorrt-llm/SKILL.md); skill:modal-serverless-gpu (optional-skills/mlops/modal/SKILL.md) | vLLM serving, TensorRT production deployment, Modal serverless deployment. |
| 220 | AI Security | extend | skill:godmode (skills/red-teaming/godmode/SKILL.md); skill:web-pentest (optional-skills/security/web-pentest/SKILL.md) | godmode (jailbreak) + web-pentest; no AI-security skill. |
| 221 | AI Red Teaming | covered | skill:godmode (skills/red-teaming/godmode/SKILL.md) | Jailbreak LLMs: Parseltongue, GODMODE, ULTRAPLINIAN. |
| 222 | Computer Vision | covered | skill:clip (optional-skills/mlops/clip/SKILL.md); skill:llava (optional-skills/mlops/llava/SKILL.md); skill:segment-anything-model (skills/mlops/models/segment-anything/SKILL.md) | CLIP, LLaVA, SAM. |
| 223 | Natural Language Processing | extend | skill:huggingface-tokenizers (optional-skills/mlops/huggingface-tokenizers/SKILL.md) | Tokenizers only; no NLP skill. |
| 224 | Speech AI | covered | skill:whisper (optional-skills/mlops/whisper/SKILL.md) | Whisper speech recognition/translation, 99 languages. |
| 225 | Multimodal AI | covered | skill:clip (optional-skills/mlops/clip/SKILL.md); skill:llava (optional-skills/mlops/llava/SKILL.md); skill:whisper (optional-skills/mlops/whisper/SKILL.md) | Vision-language + speech models. |

## D11 — AutoCAD, CAD & Industrial Design

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 226 | AutoCAD Drafting | new | — | No CAD skill. |
| 227 | 2D CAD Design | new | — | No 2D CAD skill. |
| 228 | 3D CAD Modeling | extend | skill:blender-mcp (optional-skills/creative/blender-mcp/SKILL.md) | blender-mcp is 3D DCC (Blender), not CAD. |
| 229 | Mechanical Design | new | — | No mechanical-design skill. |
| 230 | Product Design | new | — | No product-design skill. |
| 231 | Industrial Design | new | — | No industrial-design skill. |
| 232 | Architectural Drafting | new | — | No architectural-drafting skill. |
| 233 | Engineering Drawing | new | — | No engineering-drawing skill. |
| 234 | Parametric Modeling | new | — | No parametric-modeling skill. |
| 235 | Design for Manufacturing | new | — | No DFM skill. |
| 236 | 3D Printing Design | new | — | No 3D-printing skill. |
| 237 | Structural Design Research | new | — | No structural-design skill. |
| 238 | CAD Automation | new | — | No CAD-automation skill. |
| 239 | Technical Drawing Documentation | extend | skill:concept-diagrams (optional-skills/creative/concept-diagrams/SKILL.md) | concept-diagrams renders SVG diagrams; not engineering drawings. |

## D12 — Game Development, Unity & Unreal Engine

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 240 | Game Design | new | — | No game-design skill/persona. |
| 241 | Game Mechanics Design | new | — | No game-mechanics skill. |
| 242 | Game Development | extend | skill:p5js (skills/creative/p5js/SKILL.md) | p5js makes interactive browser sketches/3D; not game development. |
| 243 | Unity Development | new | — | No Unity skill. |
| 244 | Unreal Engine Development | new | — | No Unreal skill. |
| 245 | C# Game Programming | new | — | No C# skill. |
| 246 | C++ Game Programming | new | — | No C++ skill. |
| 247 | Gameplay Programming | new | — | No gameplay-programming skill. |
| 248 | Game AI | new | — | No game-AI skill. |
| 249 | Character Design | new | — | pixel-art is a style, not character design. |
| 250 | Environment Design | new | — | No environment-design skill. |
| 251 | Level Design | new | — | No level-design skill. |
| 252 | Game Physics | new | — | No game-physics skill. |
| 253 | Shader Development | extend | skill:p5js (skills/creative/p5js/SKILL.md); skill:touchdesigner-mcp (skills/creative/touchdesigner-mcp/SKILL.md) | p5js shaders + TouchDesigner visuals; no shader-development skill. |
| 254 | Multiplayer Architecture | new | — | No multiplayer skill. |
| 255 | Game Optimization | new | — | No game-optimization skill. |
| 256 | Game Testing | new | — | pokemon-player is a single game bot; no game-testing skill. |
| 257 | Game Publishing | new | — | No game-publishing skill. |

## D13 — Electronics, Embedded Systems & Robotics

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 258 | Electronic Circuit Design | new | — | No electronics skill. |
| 259 | PCB Design | new | — | No PCB skill. |
| 260 | Schematic Design | new | — | No schematic skill. |
| 261 | Embedded Systems | new | — | No embedded-systems skill. |
| 262 | Firmware Development | new | — | No firmware skill. |
| 263 | Microcontroller Programming | new | — | No microcontroller skill. |
| 264 | IoT Development | new | — | openhue controls Hue lights only; no IoT development. |
| 265 | Robotics Engineering | new | — | No robotics skill. |
| 266 | Robot Motion Planning | new | — | No motion-planning skill. |
| 267 | Control Systems | new | — | No control-systems skill. |
| 268 | Sensor Integration | new | — | No sensor-integration skill. |
| 269 | Hardware Prototyping | new | — | No hardware-prototyping skill. |
| 270 | Digital Electronics | new | — | No digital-electronics skill. |
| 271 | Analog Electronics | new | — | No analog-electronics skill. |
| 272 | FPGA Research | new | — | No FPGA skill. |
| 273 | Hardware Testing | new | — | No hardware-testing skill. |
| 274 | Electronic Simulation | new | — | No simulation skill. |
| 275 | Industrial Automation | new | — | No industrial-automation skill. |

## D14 — Accounting, Finance & Taxation

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 276 | Financial Accounting | extend | skill:3-statement-model (optional-skills/finance/3-statement-model/SKILL.md); persona:accountant (elidia_cli/personas/builtin/finance.py) | 3-statement model + accountant persona; no financial-accounting skill. |
| 277 | Management Accounting | new | — | No management-accounting skill. |
| 278 | Bookkeeping | covered | persona:accountant (elidia_cli/personas/builtin/finance.py) | accountant persona: Bookkeeping, reconciliation, Tally and Excel — audit-ready. |
| 279 | Financial Statement Analysis | extend | skill:3-statement-model (optional-skills/finance/3-statement-model/SKILL.md); skill:comps-analysis (optional-skills/finance/comps-analysis/SKILL.md) | Statement building + comps multiples; no statement-analysis skill. |
| 280 | Budgeting | new | — | No budgeting skill. |
| 281 | Financial Forecasting | extend | skill:dcf-model (optional-skills/finance/dcf-model/SKILL.md); skill:3-statement-model (optional-skills/finance/3-statement-model/SKILL.md) | DCF/3-statement projections; no forecasting skill. |
| 282 | Cost Accounting | new | — | No cost-accounting skill. |
| 283 | Tax Research | extend | persona:accountant (elidia_cli/personas/builtin/finance.py) | accountant persona is jurisdiction-aware on tax; no tax-research skill. |
| 284 | GST Compliance Research | extend | persona:accountant (elidia_cli/personas/builtin/finance.py) | accountant persona is jurisdiction-aware; no GST-specific sources. |
| 285 | Payroll Management | new | — | No payroll skill. |
| 286 | Financial Auditing Support | extend | persona:accountant (elidia_cli/personas/builtin/finance.py); skill:excel-author (optional-skills/finance/excel-author/SKILL.md) | audit-ready outputs; no auditing skill. |
| 287 | Financial Modeling | covered | skill:3-statement-model (optional-skills/finance/3-statement-model/SKILL.md); skill:dcf-model (optional-skills/finance/dcf-model/SKILL.md); skill:lbo-model (optional-skills/finance/lbo-model/SKILL.md); skill:merger-model (optional-skills/finance/merger-model/SKILL.md); skill:comps-analysis (optional-skills/finance/comps-analysis/SKILL.md) | Five dedicated financial-model skills. |
| 288 | Cash Flow Analysis | extend | skill:3-statement-model (optional-skills/finance/3-statement-model/SKILL.md); skill:dcf-model (optional-skills/finance/dcf-model/SKILL.md) | Cash-flow statement + FCF build; no cash-flow analysis skill. |
| 289 | Financial Risk Analysis | extend | persona:trader (elidia_cli/personas/builtin/finance.py) | trader persona (risk/asymmetry); no financial-risk skill. |
| 290 | Corporate Finance | extend | skill:dcf-model (optional-skills/finance/dcf-model/SKILL.md); skill:merger-model (optional-skills/finance/merger-model/SKILL.md); skill:lbo-model (optional-skills/finance/lbo-model/SKILL.md) | Valuation/M&A models; no corporate-finance skill. |

## D15 — Astronomy, Astrophysics & Space Science

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 291 | Astronomy Research | new | — | No astronomy skill. |
| 292 | Astrophysics Research | new | — | No astrophysics skill. |
| 293 | Celestial Mechanics | new | — | No celestial-mechanics skill. |
| 294 | Orbital Mechanics | new | — | No orbital-mechanics skill. |
| 295 | Cosmology Research | new | — | No cosmology skill. |
| 296 | Planetary Science | new | — | No planetary-science skill. |
| 297 | Stellar Evolution Research | new | — | No stellar-evolution skill. |
| 298 | Exoplanet Research | new | — | No exoplanet skill. |
| 299 | Space Mission Research | new | — | No space-mission skill. |
| 300 | Astronomical Data Analysis | new | — | No astronomical-data skill. |
| 301 | Telescope Data Interpretation | new | — | No telescope-data skill. |
| 302 | Astrophotography | new | — | No astrophotography skill. |
| 303 | Space Technology Research | new | — | No space-technology skill. |

## D16 — Astrology & Historical Systems

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 304 | Vedic Astrology | new | — | No astrology skill (domain absent from repo). |
| 305 | Western Astrology | new | — | No astrology skill. |
| 306 | Birth Chart Interpretation | new | — | No birth-chart skill. |
| 307 | Planetary Position Calculation | new | — | No planetary-position skill. |
| 308 | Astrological Compatibility Analysis | new | — | No astrology skill. |
| 309 | Historical Astrology Research | new | — | No astrology skill. |
| 310 | Comparative Astrology | new | — | No astrology skill. |
| 311 | Astrological Text Research | new | — | No astrology skill. |

## D17 — Operating Systems, Desktop & Application Automation

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 312 | Windows Administration | new | — | No Windows skill. |
| 313 | Linux Administration | new | — | Only elidia-s6-container-supervision (Elidia Docker image); no Linux admin skill. |
| 314 | macOS Administration | extend | skill:macos-computer-use (skills/apple/macos-computer-use/SKILL.md) | macos-computer-use drives the desktop; not system administration. |
| 315 | Operating System Troubleshooting | new | — | systematic-debugging is for code, not OS. |
| 316 | PowerShell Automation | new | — | No PowerShell skill. |
| 317 | Bash Automation | new | — | No Bash skill. |
| 318 | Desktop Application Automation | extend | skill:macos-computer-use (skills/apple/macos-computer-use/SKILL.md) | macOS desktop only; no cross-platform desktop automation. |
| 319 | GUI Interaction | extend | skill:macos-computer-use (skills/apple/macos-computer-use/SKILL.md) | macOS GUI only. |
| 320 | File System Management | new | — | No file-system skill. |
| 321 | System Performance Optimization | new | — | No system-performance skill. |
| 322 | Software Installation | new | — | No installation skill. |
| 323 | Application Configuration | new | — | No app-configuration skill. |
| 324 | System Diagnostics | new | — | No system-diagnostics skill. |
| 325 | Network Configuration | new | — | pinggy-tunnel is SSH tunnelling only. |
| 326 | Virtual Machine Management | new | — | No VM skill. |
| 327 | Container Management | covered | skill:docker-management (optional-skills/devops/docker-management/SKILL.md) | Manage Docker containers, images, volumes, networks, Compose stacks. |
| 328 | Remote System Administration | extend | skill:pinggy-tunnel (optional-skills/devops/pinggy-tunnel/SKILL.md) | SSH tunnels only; no remote-admin skill. |
| 329 | Log Analysis | new | — | No log-analysis skill. |
| 330 | Endpoint Security Management | new | — | 1password is secrets management, not endpoint security. |

## D18 — Advanced Reasoning, Research & Self-Reliance

| # | Item | Status | Matched existing | Note |
|---|---|---|---|---|
| 331 | Advanced Analytical Reasoning | extend | skill:deep-research (skills/research/deep-research/SKILL.md) | deep-research investigates; no analytical-reasoning skill. |
| 332 | Multi-Step Problem Solving | extend | skill:plan (skills/software-development/plan/SKILL.md); skill:writing-plans (skills/software-development/writing-plans/SKILL.md) | Planning skills; no multi-step problem-solving skill. |
| 333 | Hypothesis Generation | extend | skill:deep-research (skills/research/deep-research/SKILL.md) | deep-research decomposes questions; no hypothesis-generation skill. |
| 334 | Hypothesis Testing | extend | skill:spike (skills/software-development/spike/SKILL.md) | spike validates an idea experimentally; no hypothesis-testing skill. |
| 335 | Scientific Method Application | extend | skill:research-paper-writing (skills/research/research-paper-writing/SKILL.md); skill:deep-research (skills/research/deep-research/SKILL.md) | Research writing + investigation; no scientific-method skill. |
| 336 | Independent Research | covered | skill:deep-research (skills/research/deep-research/SKILL.md) | Multi-round autonomous investigation with cited report. |
| 337 | Deep Research | covered | skill:deep-research (skills/research/deep-research/SKILL.md) | deep-research is the named skill. |
| 338 | Evidence Evaluation | extend | skill:deep-research (skills/research/deep-research/SKILL.md); skill:aiutils-medical-research (skills/aiutils/aiutils-medical-research/SKILL.md) | evidence gathering + medical evidence discipline; no grading skill. |
| 339 | Source Verification | extend | skill:deep-research (skills/research/deep-research/SKILL.md); skill:osint-investigation (optional-skills/research/osint-investigation/SKILL.md) | cited reports + evidence chains; no source-verification skill. |
| 340 | Contradiction Detection | new | — | No contradiction-detection skill. |
| 341 | Root Cause Analysis | covered | skill:systematic-debugging (skills/software-development/systematic-debugging/SKILL.md) | 4-phase root cause debugging. |
| 342 | First-Principles Reasoning | new | — | No first-principles skill. |
| 343 | Decision Analysis | covered | skill:one-three-one-rule (optional-skills/communication/one-three-one-rule/SKILL.md) | Structured decision framework: problem, three options, recommendation. |
| 344 | Scenario Analysis | extend | skill:one-three-one-rule (optional-skills/communication/one-three-one-rule/SKILL.md); skill:dcf-model (optional-skills/finance/dcf-model/SKILL.md) | Trade-off options + Bear/Base/Bull scenarios; no scenario-analysis skill. |
| 345 | Risk-Based Reasoning | new | — | No risk-based-reasoning skill. |
| 346 | Self-Questioning | new | — | No self-questioning skill. |
| 347 | Self-Reflection | new | — | No self-reflection skill. |
| 348 | Self-Evaluation | new | — | No self-evaluation skill. |
| 349 | Answer Verification | new | — | No answer-verification skill. |
| 350 | Uncertainty Assessment | new | — | No uncertainty-assessment skill. |
| 351 | Knowledge Gap Identification | extend | skill:deep-research (skills/research/deep-research/SKILL.md) | deep-research notices gaps; no gap-identification skill. |
| 352 | Research Planning | extend | skill:deep-research (skills/research/deep-research/SKILL.md); skill:writing-plans (skills/software-development/writing-plans/SKILL.md) | decompose + plan; no research-planning skill. |
| 353 | Iterative Improvement | extend | skill:darwinian-evolver (optional-skills/research/darwinian-evolver/SKILL.md) | Prompt/code evolution loop; no iterative-improvement skill. |
| 354 | Autonomous Task Planning | extend | skill:plan (skills/software-development/plan/SKILL.md); skill:writing-plans (skills/software-development/writing-plans/SKILL.md); skill:kanban-orchestrator (skills/devops/kanban-orchestrator/SKILL.md) | Planning/decomposition skills; no autonomous-planning skill. |
| 355 | Execution Recovery | new | — | No execution-recovery skill. |
| 356 | Failure Analysis | extend | skill:systematic-debugging (skills/software-development/systematic-debugging/SKILL.md) | Debugging phases; no failure-analysis skill. |
| 357 | Continuous Learning | new | — | No continuous-learning skill. |
| 358 | Knowledge Synthesis | extend | skill:llm-wiki (skills/research/llm-wiki/SKILL.md); skill:deep-research (skills/research/deep-research/SKILL.md) | KB building + research synthesis; no synthesis skill. |
| 359 | Cross-Disciplinary Research | extend | skill:deep-research (skills/research/deep-research/SKILL.md) | deep-research; no cross-disciplinary skill. |
| 360 | Critical Review | new | — | Code-review skills exist; no critical-review reasoning skill. |

## Per-domain summary

| Domain | Items | Covered | Extend | New | Existing skills referenced | Existing personas referenced |
|---|---|---|---|---|---|---|
| D01 Filmmaking, Cinema & Movie Production | 20 | 0 | 3 | 17 | 2 | 0 |
| D02 Advertising & Creative Production | 15 | 0 | 8 | 7 | 3 | 2 |
| D03 Music, Singing & Audio Production | 20 | 1 | 9 | 10 | 4 | 1 |
| D04 Enterprise & Business Management | 25 | 1 | 15 | 9 | 7 | 6 |
| D05 Legal, Regulatory & Compliance | 22 | 3 | 12 | 7 | 5 | 3 |
| D06 Medical, Healthcare & Biomedical Research | 30 | 5 | 15 | 10 | 5 | 2 |
| D07 Sales, Marketing, SEO & Content | 28 | 4 | 20 | 4 | 3 | 5 |
| D08 Career, Education, Learning & Lifestyle | 18 | 0 | 6 | 12 | 6 | 1 |
| D09 Software, Web & Mobile Development | 22 | 1 | 10 | 11 | 13 | 1 |
| D10 Artificial Intelligence & Machine Learning | 25 | 14 | 9 | 2 | 38 | 0 |
| D11 AutoCAD, CAD & Industrial Design | 14 | 0 | 2 | 12 | 2 | 0 |
| D12 Game Development, Unity & Unreal Engine | 18 | 0 | 2 | 16 | 2 | 0 |
| D13 Electronics, Embedded Systems & Robotics | 18 | 0 | 0 | 18 | 0 | 0 |
| D14 Accounting, Finance & Taxation | 15 | 2 | 9 | 4 | 6 | 2 |
| D15 Astronomy, Astrophysics & Space Science | 13 | 0 | 0 | 13 | 0 | 0 |
| D16 Astrology & Historical Systems | 8 | 0 | 0 | 8 | 0 | 0 |
| D17 Operating Systems, Desktop & Application Automation | 19 | 1 | 4 | 14 | 3 | 0 |
| D18 Advanced Reasoning, Research & Self-Reliance | 30 | 4 | 15 | 11 | 13 | 0 |
| **Total** | **360** | **36** | **139** | **185** | **94** | **18** |

## Persona gaps (directive persona lists)

| Domain | Directive persona | Existing persona | Status |
|---|---|---|---|
| D01 | Film Director | — | new |
| D01 | Cinematographer | — | new |
| D01 | Screenwriter | — | new |
| D01 | Executive Producer | — | new |
| D01 | Film Editor | — | new |
| D01 | VFX Supervisor | — | new |
| D01 | Production Designer | — | new |
| D01 | Casting Director | — | new |
| D02 | Advertising Creative Director | `creative` | extend |
| D02 | Commercial Director | — | new |
| D02 | Brand Strategist | — | new |
| D02 | Creative Producer | — | new |
| D02 | Advertising Copywriter | — | new |
| D03 | Music Composer | `musician` | extend |
| D03 | Singer and Vocal Coach | — | new |
| D03 | Music Producer | `musician` | covered |
| D03 | Audio Engineer | — | new |
| D03 | Sound Designer | — | new |
| D03 | Film Score Composer | — | new |
| D04 | CEO | — | new |
| D04 | CTO | — | new |
| D04 | COO | `operations_manager` | extend |
| D04 | CFO | — | new |
| D04 | Business Consultant | `business` | extend |
| D04 | Enterprise Architect | — | new |
| D04 | Startup Advisor | — | new |
| D04 | Product Manager | `product_manager` | covered |
| D04 | Strategy Consultant | `business` | extend |
| D05 | Corporate Legal Researcher | `legal` | extend |
| D05 | Contract Analyst | `legal` | covered |
| D05 | Compliance Officer | `legal` | covered |
| D05 | Intellectual Property Researcher | — | new |
| D05 | Cyber Law Researcher | — | new |
| D05 | Regulatory Affairs Specialist | `legal` | extend |
| D06 | Medical Research Scientist | `medical` | covered |
| D06 | Biomedical Researcher | — | new |
| D06 | Pharmaceutical Scientist | — | new |
| D06 | Drug Discovery Scientist | — | new |
| D06 | Bioinformatics Specialist | — | new |
| D06 | Clinical Research Analyst | `medical` | extend |
| D06 | Cancer Research Scientist | — | new |
| D06 | Molecular Biologist | — | new |
| D06 | Medical Data Scientist | `data_analyst` | extend |
| D07 | Chief Marketing Officer | `marketing_manager` | extend |
| D07 | Sales Director | `sales` | extend |
| D07 | SEO Specialist | `seo_specialist` | covered |
| D07 | Growth Hacker | — | new |
| D07 | Content Strategist | — | new |
| D07 | Digital Marketing Manager | `marketing_manager` | covered |
| D07 | Business Development Executive | `sales` | extend |
| D08 | Career Consultant | — | new |
| D08 | Learning Architect | — | new |
| D08 | Academic Researcher | `research_scientist` | extend |
| D08 | Technical Educator | `student` | covered |
| D08 | Productivity Coach | — | new |
| D08 | Professional Development Mentor | — | new |
| D09 | Principal Software Architect | `engineering` | extend |
| D09 | Senior Backend Engineer | `engineering` | extend |
| D09 | Frontend Architect | — | new |
| D09 | Full-Stack Engineer | — | new |
| D09 | Mobile Application Architect | — | new |
| D09 | DevOps Engineer | — | new |
| D09 | Database Architect | — | new |
| D09 | QA Architect | — | new |
| D10 | AI Research Scientist | `research_scientist` | extend |
| D10 | Machine Learning Architect | — | new |
| D10 | LLM Engineer | — | new |
| D10 | AI Agent Architect | — | new |
| D10 | Data Scientist | `data_analyst` | extend |
| D10 | Computer Vision Engineer | — | new |
| D10 | AI Security Researcher | — | new |
| D11 | Industrial Designer | — | new |
| D11 | Mechanical Design Engineer | — | new |
| D11 | CAD Specialist | — | new |
| D11 | Product Design Architect | — | new |
| D11 | Manufacturing Engineer | — | new |
| D12 | Game Director | — | new |
| D12 | Game Designer | — | new |
| D12 | Unity Developer | — | new |
| D12 | Unreal Engine Developer | — | new |
| D12 | Gameplay Engineer | — | new |
| D12 | Technical Artist | — | new |
| D12 | Game AI Engineer | — | new |
| D13 | Electronics Engineer | — | new |
| D13 | PCB Design Engineer | — | new |
| D13 | Embedded Systems Architect | — | new |
| D13 | Robotics Engineer | — | new |
| D13 | Automation Engineer | — | new |
| D13 | Hardware Research Scientist | — | new |
| D14 | Financial Controller | `accountant` | extend |
| D14 | Accountant | `accountant` | covered |
| D14 | Management Accountant | `accountant` | extend |
| D14 | Tax Research Analyst | `accountant` | extend |
| D14 | Financial Analyst | `trader` | extend |
| D14 | Internal Audit Specialist | `accountant` | extend |
| D15 | Astronomer | — | new |
| D15 | Astrophysicist | — | new |
| D15 | Planetary Scientist | — | new |
| D15 | Space Systems Researcher | — | new |
| D15 | Cosmology Researcher | — | new |
| D16 | Vedic Astrology Researcher | — | new |
| D16 | Western Astrology Researcher | — | new |
| D16 | Historical Astrology Researcher | — | new |
| D17 | Windows System Administrator | — | new |
| D17 | Linux System Administrator | — | new |
| D17 | macOS Administrator | — | new |
| D17 | IT Support Engineer | — | new |
| D17 | Systems Automation Engineer | — | new |
| D17 | Infrastructure Engineer | — | new |
| §5 additional | Chief Executive Officer | — | new |
| §5 additional | Chief Technology Officer | — | new |
| §5 additional | Chief Financial Officer | — | new |
| §5 additional | Chief Information Security Officer | — | new |
| §5 additional | Chief Product Officer | `product_manager` | extend |
| §5 additional | Principal Architect | `engineering` | extend |
| §5 additional | Research Director | `research_scientist` | extend |
| §5 additional | Scientific Researcher | `research_scientist` | covered |
| §5 additional | Patent Research Specialist | — | new |
| §5 additional | Forensic Analyst | — | new |
| §5 additional | Cybersecurity Investigator | — | new |
| §5 additional | Digital Forensics Examiner | — | new |
| §5 additional | Intelligence Analyst | — | new |
| §5 additional | Technical Project Manager | `project_manager` | covered |
| §5 additional | Product Innovation Consultant | `product_manager` | extend |
| §5 additional | Healthcare Technology Architect | — | new |
| §5 additional | Pharmaceutical Research Director | `medical` | extend |
| §5 additional | Biotech Innovation Specialist | — | new |
| §5 additional | Enterprise AI Consultant | — | new |
| §5 additional | Autonomous Systems Engineer | — | new |

## Reused existing skills

`3-statement-model`, `airtable`, `aiutils-audio-generation`, `aiutils-knowledge-base`, `aiutils-legal-analysis`, `aiutils-medical-research`, `architecture-diagram`, `axolotl`, `bioinformatics`, `blender-mcp`, `blogwatcher`, `chroma`, `claude-design`, `clip`, `code-wiki`, `comps-analysis`, `concept-diagrams`, `darwinian-evolver`, `dcf-model`, `deep-research`, `distributed-llm-pretraining-torchtitan`, `docker-management`, `dogfood`, `domain-intel`, `drug-discovery`, `dspy`, `elidia-agent`, `evaluating-llms-harness`, `excel-author`, `faiss`, `fastmcp`, `fine-tuning-with-trl`, `fitness-nutrition`, `github-code-review`, `github-pr-workflow`, `godmode`, `guidance`, `huggingface-accelerate`, `huggingface-tokenizers`, `hyperframes`, `ideation`, `instructor`, `jupyter-live-kernel`, `kanban-orchestrator`, `kanban-video-orchestrator`, `lambda-labs-gpu-cloud`, `lbo-model`, `llama-cpp`, `llava`, `llm-wiki`, `macos-computer-use`, `mcporter`, `merger-model`, `modal-serverless-gpu`, `native-mcp`, `nemo-curator`, `obsidian`, `ocr-and-documents`, `one-three-one-rule`, `optimizing-attention-flash`, `osint-investigation`, `outlines`, `p5js`, `peft-fine-tuning`, `pinecone`, `pinggy-tunnel`, `plan`, `pptx-author`, `pytorch-fsdp`, `pytorch-lightning`, `qdrant-vector-search`, `qmd`, `requesting-code-review`, `research-paper-writing`, `rest-graphql-debug`, `searxng-search`, `segment-anything-model`, `serving-llms-vllm`, `siyuan`, `songsee`, `songwriting-and-ai-music`, `spike`, `subagent-driven-development`, `systematic-debugging`, `tensorrt-llm`, `test-driven-development`, `touchdesigner-mcp`, `unsloth`, `watchers`, `web-pentest`, `weights-and-biases`, `whisper`, `writing-plans`, `xurl`

## Reused existing personas

`accountant`, `business`, `creative`, `data_analyst`, `engineering`, `hr_manager`, `legal`, `marketing_manager`, `medical`, `musician`, `operations_manager`, `product_manager`, `project_manager`, `sales`, `seo_specialist`, `student`, `trader`, `writer`

