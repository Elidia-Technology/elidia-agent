---
sidebar_position: 9
title: "Optional Skills Catalog"
description: "Official optional skills shipped with elidia-agent — install via elidia skills install official/<category>/<skill>"
---

# Optional Skills Catalog

Optional skills ship with elidia-agent under `optional-skills/` but are **not active by default**. Install them explicitly:

```bash
elidia skills install official/<category>/<skill>
```

For example:

```bash
elidia skills install official/blockchain/solana
elidia skills install official/mlops/flash-attention
```

Each skill below links to a dedicated page with its full definition, setup, and usage.

To uninstall:

```bash
elidia skills uninstall <skill-name>
```

## ai

| Skill | Description |
|-------|-------------|
| [**ai-security**](/docs/user-guide/skills/optional/ai/ai-ai-security) | Secure AI systems — threat modeling, adversarial robustness, prompt injection and data protection. |
| [**machine-learning-engineering**](/docs/user-guide/skills/optional/ai/ai-machine-learning-engineering) | ML engineering — data pipelines, training, experiment tracking, deployment and monitoring. |
| [**model-optimization**](/docs/user-guide/skills/optional/ai/ai-model-optimization) | Optimize model inference — batching, caching, compilation, distillation and latency budgets. |
| [**quantization**](/docs/user-guide/skills/optional/ai/ai-quantization) | Quantize models — precision formats, calibration, accuracy checks and runtime support. |
| [**synthetic-data-generation**](/docs/user-guide/skills/optional/ai/ai-synthetic-data-generation) | Generate synthetic data — schema, realism, privacy, deduplication and quality validation. |

## astrology

| Skill | Description |
|-------|-------------|
| [**astrological-compatibility-analysis**](/docs/user-guide/skills/optional/astrology/astrology-astrological-compatibility-analysis) | Analyse chart compatibility within astrological traditions — synastry, composites and Ashtakoota matching. |
| [**planetary-position-calculation**](/docs/user-guide/skills/optional/astrology/astrology-planetary-position-calculation) | Compute planetary positions, ascendant and houses with astronomical software for astrological study. |

## autonomous-ai-agents

| Skill | Description |
|-------|-------------|
| [**antigravity-cli**](/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-antigravity-cli) | Operate the Antigravity CLI (agy): plugins, auth, sandbox. |
| [**blackbox**](/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-blackbox) | Delegate coding tasks to Blackbox AI CLI agent. Multi-model agent with built-in judge that runs tasks through multiple LLMs and picks the best result. Requires the blackbox CLI and a Blackbox AI API key. |
| [**grok**](/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-grok) | Delegate coding to xAI Grok Build CLI (features, PRs). |
| [**honcho**](/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-honcho) | Configure and use Honcho memory with Elidia -- cross-session user modeling, multi-profile peer isolation, observation config, dialectic reasoning, session summaries, and context budget enforcement. Use when setting up Honcho, troubleshoo... |
| [**openhands**](/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-openhands) | Delegate coding to OpenHands CLI (model-agnostic, LiteLLM). |

## blockchain

| Skill | Description |
|-------|-------------|
| [**evm**](/docs/user-guide/skills/optional/blockchain/blockchain-evm) | Read-only EVM client: wallets, tokens, gas across 8 chains. |
| [**hyperliquid**](/docs/user-guide/skills/optional/blockchain/blockchain-hyperliquid) | Hyperliquid market data, account history, trade review. |
| [**solana**](/docs/user-guide/skills/optional/blockchain/blockchain-solana) | Query Solana blockchain data with USD pricing — wallet balances, token portfolios with values, transaction details, NFTs, whale detection, and live network stats. Uses Solana RPC + CoinGecko. No API key required. |

## business

| Skill | Description |
|-------|-------------|
| [**business-intelligence**](/docs/user-guide/skills/optional/business/business-business-intelligence) | Design BI reporting — metrics, data sources, dashboards and decision cadence with honest data caveats. |
| [**enterprise-architecture**](/docs/user-guide/skills/optional/business/business-enterprise-architecture) | Map capabilities, applications, data and technology — current and target architecture, gaps and roadmap. |
| [**financial-planning**](/docs/user-guide/skills/optional/business/business-financial-planning) | Build financial plans and forecasts — revenue, costs, cash, scenarios and runway with stated assumptions. |
| [**procurement-management**](/docs/user-guide/skills/optional/business/business-procurement-management) | Plan and run procurement — requirements, sourcing, supplier evaluation, contracts and compliance. |

## communication

| Skill | Description |
|-------|-------------|
| [**humanizer**](/docs/user-guide/skills/optional/communication/communication-humanizer) | Humanize AI-written text with `blader/humanizer` — make machine-written prose read more naturally by reducing AI-typical phrasing, repetition, and over-formality, while preserving meaning, facts, and the author's voice. Use when the user... |
| [**one-three-one-rule**](/docs/user-guide/skills/optional/communication/communication-one-three-one-rule) | Structured decision-making framework for technical proposals and trade-off analysis. When the user faces a choice between multiple approaches (architecture decisions, tool selection, refactoring strategies, migration paths), this skill p... |

## creative

| Skill | Description |
|-------|-------------|
| [**blender-mcp**](/docs/user-guide/skills/optional/creative/creative-blender-mcp) | Control Blender directly from Elidia via socket connection to the blender-mcp addon. Create 3D objects, materials, animations, and run arbitrary Blender Python (bpy) code. Use when user wants to create or modify anything in Blender. |
| [**concept-diagrams**](/docs/user-guide/skills/optional/creative/creative-concept-diagrams) | Generate flat, minimal light/dark-aware SVG diagrams as standalone HTML files, using a unified educational visual language with 9 semantic color ramps, sentence-case typography, and automatic dark mode. Best suited for educational and no... |
| [**hyperframes**](/docs/user-guide/skills/optional/creative/creative-hyperframes) | Create HTML-based video compositions, animated title cards, social overlays, captioned talking-head videos, audio-reactive visuals, and shader transitions using HyperFrames. HTML is the source of truth for video. Use when the user wants... |
| [**kanban-video-orchestrator**](/docs/user-guide/skills/optional/creative/creative-kanban-video-orchestrator) | Plan, set up, and monitor a multi-agent video production pipeline backed by Elidia Kanban. Use when the user wants to make ANY video — narrative film, product/marketing, music video, explainer, ASCII/terminal art, abstract/generative loo... |
| [**meme-generation**](/docs/user-guide/skills/optional/creative/creative-meme-generation) | Generate real meme images by picking a template and overlaying text with Pillow. Produces actual .png meme files. |

## devops

| Skill | Description |
|-------|-------------|
| [**inference-sh-cli**](/docs/user-guide/skills/optional/devops/devops-cli) | Run 150+ AI apps via inference.sh CLI (infsh) — image generation, video creation, LLMs, search, 3D, social automation. Uses the terminal tool. Triggers: inference.sh, infsh, ai apps, flux, veo, image generation, video generation, seedrea... |
| [**docker-management**](/docs/user-guide/skills/optional/devops/devops-docker-management) | Manage Docker containers, images, volumes, networks, and Compose stacks — lifecycle ops, debugging, cleanup, and Dockerfile optimization. |
| [**pinggy-tunnel**](/docs/user-guide/skills/optional/devops/devops-pinggy-tunnel) | Zero-install localhost tunnels over SSH via Pinggy. |
| [**watchers**](/docs/user-guide/skills/optional/devops/devops-watchers) | Poll RSS, JSON APIs, and GitHub with watermark dedup. |

## dogfood

| Skill | Description |
|-------|-------------|
| [**adversarial-ux-test**](/docs/user-guide/skills/optional/dogfood/dogfood-adversarial-ux-test) | Roleplay the most difficult, tech-resistant user for your product. Browse the app as that persona, find every UX pain point, then filter complaints through a pragmatism layer to separate real problems from noise. Creates actionable ticke... |

## education

| Skill | Description |
|-------|-------------|
| [**knowledge-management**](/docs/user-guide/skills/optional/education/education-knowledge-management) | Capture, organise and retrieve personal or team knowledge with notes, links and review. |

## email

| Skill | Description |
|-------|-------------|
| [**agentmail**](/docs/user-guide/skills/optional/email/email-agentmail) | Give the agent its own dedicated email inbox via AgentMail. Send, receive, and manage email autonomously using agent-owned email addresses (e.g. elidia-agent@agentmail.to). |

## engineering

| Skill | Description |
|-------|-------------|
| [**3d-printing-design**](/docs/user-guide/skills/optional/engineering/engineering-3d-printing-design) | Design for additive manufacturing — orientation, supports, tolerances and slicing. |
| [**autocad-drafting**](/docs/user-guide/skills/optional/engineering/engineering-autocad-drafting) | AutoCAD drafting — command workflow, layers, blocks, layouts and plotting. |
| [**cad-automation**](/docs/user-guide/skills/optional/engineering/engineering-cad-automation) | CAD automation — scripts, API calls, parametric exports and batch drawing tasks. |
| [**electronic-simulation**](/docs/user-guide/skills/optional/engineering/engineering-electronic-simulation) | Electronic simulation — SPICE, mixed-signal, thermal and EMC modelling with result validation. |
| [**firmware-development**](/docs/user-guide/skills/optional/engineering/engineering-firmware-development) | Firmware development — C/C++/Rust, HAL, build systems, debugging, bootloaders, OTA and on-target tests. |
| [**fpga-research**](/docs/user-guide/skills/optional/engineering/engineering-fpga-research) | FPGA research — HDL, HLS, simulation, synthesis, timing closure and open-source FPGA toolchains. |
| [**iot-development**](/docs/user-guide/skills/optional/engineering/engineering-iot-development) | IoT development — MQTT, CoAP, BLE, LoRaWAN, edge gateways, device management, provisioning and OTA. |
| [**microcontroller-programming**](/docs/user-guide/skills/optional/engineering/engineering-microcontroller-programming) | Microcontroller programming — GPIO, timers, ADC, DMA, interrupts, RTOS and vendor SDKs. |
| [**parametric-modeling**](/docs/user-guide/skills/optional/engineering/engineering-parametric-modeling) | Parametric CAD — sketches, constraints, parameters, configurations and rebuilds. |
| [**pcb-design**](/docs/user-guide/skills/optional/engineering/engineering-pcb-design) | PCB design — stackup, placement, routing, design rules, DRC, Gerber and assembly outputs. |

## finance

| Skill | Description |
|-------|-------------|
| [**3-statement-model**](/docs/user-guide/skills/optional/finance/finance-3-statement-model) | Build fully-integrated 3-statement models (IS, BS, CF) in Excel with working capital schedules, D&A roll-forwards, debt schedule, and the plugs that make cash and retained earnings tie. Pairs with excel-author. |
| [**comps-analysis**](/docs/user-guide/skills/optional/finance/finance-comps-analysis) | Build comparable company analysis in Excel — operating metrics, valuation multiples, statistical benchmarking vs peer sets. Pairs with excel-author. Use for public-company valuation, IPO pricing, sector benchmarking, or outlier detection. |
| [**dcf-model**](/docs/user-guide/skills/optional/finance/finance-dcf-model) | Build institutional-quality DCF valuation models in Excel — revenue projections, FCF build, WACC, terminal value, Bear/Base/Bull scenarios, 5x5 sensitivity tables. Pairs with excel-author. Use for intrinsic-value equity analysis. |
| [**excel-author**](/docs/user-guide/skills/optional/finance/finance-excel-author) | Build auditable Excel workbooks headless with openpyxl — blue/black/green cell conventions, formulas over hardcodes, named ranges, balance checks, sensitivity tables. Use for financial models, audit outputs, reconciliations. |
| [**financial-forecasting**](/docs/user-guide/skills/optional/finance/finance-financial-forecasting) | Build financial forecasts and models — revenue drivers, three-statement projections, scenarios and sensitivity analysis. |
| [**financial-risk-analysis**](/docs/user-guide/skills/optional/finance/finance-financial-risk-analysis) | Measure and stress financial risk — market, credit and liquidity risk, VaR, scenarios, hedging and exposures. |
| [**lbo-model**](/docs/user-guide/skills/optional/finance/finance-lbo-model) | Build leveraged buyout models in Excel — sources & uses, debt schedule, cash sweep, exit multiple, IRR/MOIC sensitivity. Pairs with excel-author. Use for PE screening, sponsor-case valuation, or illustrative LBO in a pitch. |
| [**merger-model**](/docs/user-guide/skills/optional/finance/finance-merger-model) | Build accretion/dilution (merger) models in Excel — pro-forma P&L, synergies, financing mix, EPS impact. Pairs with excel-author. Use for M&A pitches, board materials, or deal evaluation. |
| [**payroll-management**](/docs/user-guide/skills/optional/finance/finance-payroll-management) | Run and reconcile payroll — gross-to-net, statutory deductions, contributions, pay cycles, reports and year-end. |
| [**pptx-author**](/docs/user-guide/skills/optional/finance/finance-pptx-author) | Build PowerPoint decks headless with python-pptx. Pairs with excel-author for model-backed decks where every number traces to a workbook cell. Use for pitch decks, IC memos, earnings notes. |
| [**stocks**](/docs/user-guide/skills/optional/finance/finance-stocks) | Stock quotes, history, search, compare, crypto via Yahoo. |

## gaming

| Skill | Description |
|-------|-------------|
| [**cpp-game-programming**](/docs/user-guide/skills/optional/gaming/gaming-cpp-game-programming) | Write C++ for games — Unreal C++, memory ownership, data-oriented design, build systems and hot reload. |
| [**csharp-game-programming**](/docs/user-guide/skills/optional/gaming/gaming-csharp-game-programming) | Write C# for games — Unity/godot scripting, components, ECS patterns, memory and async patterns. |
| [**game-optimization**](/docs/user-guide/skills/optional/gaming/gaming-game-optimization) | Optimize games — frame-time profiling, CPU/GPU budgets, memory, draw calls, loading and platform targets. |
| [**shader-development**](/docs/user-guide/skills/optional/gaming/gaming-shader-development) | Write and tune game shaders — vertex/fragment, PBR, post-processing, HLSL/GLSL and shader graphs. |
| [**unity-development**](/docs/user-guide/skills/optional/gaming/gaming-unity-development) | Build games in Unity — scenes, prefabs, components, scripting, packages, builds and editor tooling. |
| [**unreal-engine-development**](/docs/user-guide/skills/optional/gaming/gaming-unreal-engine-development) | Build games in Unreal Engine — actors, Blueprints, C++, UMG, packaging, plugins and project settings. |

## health

| Skill | Description |
|-------|-------------|
| [**fitness-nutrition**](/docs/user-guide/skills/optional/health/health-fitness-nutrition) | Gym workout planner and nutrition tracker. Search 690+ exercises by muscle, equipment, or category via wger. Look up macros and calories for 380,000+ foods via USDA FoodData Central. Compute BMI, TDEE, one-rep max, macro splits, and body... |
| [**neuroskill-bci**](/docs/user-guide/skills/optional/health/health-neuroskill-bci) | Connect to a running NeuroSkill instance and incorporate the user's real-time cognitive and emotional state (focus, relaxation, mood, cognitive load, drowsiness, heart rate, HRV, sleep staging, and 40+ derived EXG scores) into responses.... |

## legal

| Skill | Description |
|-------|-------------|
| [**case-law-research**](/docs/user-guide/skills/optional/legal/legal-case-law-research) | Search and verify case law — citations, reporters and subsequent treatment — via court databases and official sources. |
| [**litigation-research-support**](/docs/user-guide/skills/optional/legal/legal-litigation-research-support) | Support litigation research — dockets, filings, parties, procedural history and precedent by forum. |
| [**patent-research**](/docs/user-guide/skills/optional/legal/legal-patent-research) | Search and analyse patents — prior art, claims, families and legal status — via patent-office databases. |
| [**regulatory-change-monitoring**](/docs/user-guide/skills/optional/legal/legal-regulatory-change-monitoring) | Monitor and summarise regulatory changes — proposed rules, final rules, guidance and effective dates. |
| [**trademark-research**](/docs/user-guide/skills/optional/legal/legal-trademark-research) | Search and assess trademarks — registers, similarity, classes and conflicts — via trademark databases. |

## marketing

| Skill | Description |
|-------|-------------|
| [**campaign-performance-analysis**](/docs/user-guide/skills/optional/marketing/marketing-campaign-performance-analysis) | Analyse campaign results — what worked, what didn't, and what to change next time. |
| [**conversion-rate-optimization**](/docs/user-guide/skills/optional/marketing/marketing-conversion-rate-optimization) | Improve conversion through evidence — research, hypotheses, tests and analysis. |
| [**crm-management**](/docs/user-guide/skills/optional/marketing/marketing-crm-management) | Manage CRM data — pipeline hygiene, records, reporting and data quality. |
| [**email-marketing**](/docs/user-guide/skills/optional/marketing/marketing-email-marketing) | Plan and run email marketing — list health, segmentation, deliverability and campaigns. |
| [**local-seo**](/docs/user-guide/skills/optional/marketing/marketing-local-seo) | Improve local search visibility — profiles, citations, reviews and location pages. |
| [**marketing-analytics**](/docs/user-guide/skills/optional/marketing/marketing-marketing-analytics) | Measure marketing performance — tracking, attribution, dashboards and honest reporting. |
| [**marketing-automation**](/docs/user-guide/skills/optional/marketing/marketing-marketing-automation) | Design marketing automation workflows — triggers, segmentation and QA before launch. |
| [**social-media-management**](/docs/user-guide/skills/optional/marketing/marketing-social-media-management) | Operate social accounts day to day — scheduling, publishing, community and reporting. |

## mcp

| Skill | Description |
|-------|-------------|
| [**apify-mcp**](/docs/user-guide/skills/optional/mcp/mcp-apify-mcp) | Run Apify Actors as MCP tools through `apify/apify-mcp-server` — turn-key web-scraping, crawling, data-extraction, and content-acquisition pipelines (search engines, social media, e-commerce, reviews, SERP, and 40+ prebuilt Actors) witho... |
| [**fastmcp**](/docs/user-guide/skills/optional/mcp/mcp-fastmcp) | Build, test, inspect, install, and deploy MCP servers with FastMCP in Python. Use when creating a new MCP server, wrapping an API or database as MCP tools, exposing resources or prompts, or preparing a FastMCP server for Claude Code, Cur... |
| [**mcporter**](/docs/user-guide/skills/optional/mcp/mcp-mcporter) | Use the mcporter CLI to list, configure, auth, and call MCP servers/tools directly (HTTP or stdio), including ad-hoc servers, config edits, and CLI/type generation. |

## media

| Skill | Description |
|-------|-------------|
| [**3d-animation**](/docs/user-guide/skills/optional/media/media-3d-animation) | Animate 3D characters and objects — blocking, timing, arcs, polish and render delivery. |
| [**audio-engineering**](/docs/user-guide/skills/optional/media/media-audio-engineering) | Record and process audio — signal flow, gain staging, editing, routing and delivery. |
| [**audio-restoration**](/docs/user-guide/skills/optional/media/media-audio-restoration) | Restore damaged or noisy audio — denoise, declick, de-hum, repair and remaster. |
| [**cgi-production**](/docs/user-guide/skills/optional/media/media-cgi-production) | Plan and run a CGI pipeline — modelling, look development, lighting, rendering and delivery. |
| [**color-grading**](/docs/user-guide/skills/optional/media/media-color-grading) | Grade film and video — primary correction, shot matching, looks and LUTs — in a grading app or FFmpeg. |
| [**commercial-photography**](/docs/user-guide/skills/optional/media/media-commercial-photography) | Plan and direct commercial photo shoots — brief, lighting, styling, shot list and delivery. |
| [**film-editing**](/docs/user-guide/skills/optional/media/media-film-editing) | Edit film and video — assembly, pacing, trims, sound and delivery — with an NLE or FFmpeg. |
| [**film-scoring**](/docs/user-guide/skills/optional/media/media-film-scoring) | Score to picture — spotting, cue writing, sync, orchestration and recording delivery. |
| [**mastering**](/docs/user-guide/skills/optional/media/media-mastering) | Master finished mixes — loudness, dynamics, tone, sequencing and delivery specs. |
| [**mixing**](/docs/user-guide/skills/optional/media/media-mixing) | Mix a multitrack session — balance, EQ, dynamics, space and automation to a clear mix. |
| [**motion-graphics**](/docs/user-guide/skills/optional/media/media-motion-graphics) | Create motion graphics — kinetic type, logos, lower thirds, data and transitions — for video. |
| [**music-production**](/docs/user-guide/skills/optional/media/media-music-production) | Produce a track — DAW session setup, tracking, editing, sound selection and release prep. |
| [**podcast-production**](/docs/user-guide/skills/optional/media/media-podcast-production) | Produce a podcast — planning, recording, editing, levels, chapters and publishing. |
| [**product-photography**](/docs/user-guide/skills/optional/media/media-product-photography) | Photograph products for e-commerce and ads — angles, lighting, backgrounds, retouching and specs. |
| [**promo-video-production**](/docs/user-guide/skills/optional/media/media-promo-video-production) | Produce a promotional video — plan, script, assemble, brand and export for web and social. |
| [**video-ad-production**](/docs/user-guide/skills/optional/media/media-video-ad-production) | Produce a video ad end to end — pre-production, shoot, edit, sound, graphics and delivery. |
| [**visual-effects**](/docs/user-guide/skills/optional/media/media-visual-effects) | Plan and execute VFX — shot breakdown, tracking, compositing, cleanup and delivery. |
| [**voiceover-production**](/docs/user-guide/skills/optional/media/media-voiceover-production) | Produce voiceover — script prep, performance direction, recording, editing and delivery. |

## medical

| Skill | Description |
|-------|-------------|
| [**biomarker-discovery**](/docs/user-guide/skills/optional/medical/medical-biomarker-discovery) | Discover and evaluate biomarkers — association, validation and clinical utility. |
| [**cancer-detection-research**](/docs/user-guide/skills/optional/medical/medical-cancer-detection-research) | Research cancer detection — screening, imaging and biomarker-based early detection. |
| [**clinical-trial-research**](/docs/user-guide/skills/optional/medical/medical-clinical-trial-research) | Research clinical trials — registry search, design, endpoints and results. |
| [**drug-repurposing-research**](/docs/user-guide/skills/optional/medical/medical-drug-repurposing-research) | Research drug repurposing opportunities — existing drugs, new indications and evidence. |
| [**drug-target-identification**](/docs/user-guide/skills/optional/medical/medical-drug-target-identification) | Identify and validate drug targets — genetics, expression and tractability evidence. |
| [**epidemiology-research**](/docs/user-guide/skills/optional/medical/medical-epidemiology-research) | Epidemiology research — incidence, risk factors, study design and public health. |
| [**medical-data-analysis**](/docs/user-guide/skills/optional/medical/medical-medical-data-analysis) | Analyse de-identified health and clinical data — cohorts, outcomes and bias. |
| [**medical-imaging-analysis**](/docs/user-guide/skills/optional/medical/medical-medical-imaging-analysis) | Research medical imaging findings — modalities, interpretation and clinical validation. |
| [**proteomics-research**](/docs/user-guide/skills/optional/medical/medical-proteomics-research) | Proteomics research — protein identification, abundance and modification analysis. |

## migration

| Skill | Description |
|-------|-------------|
| [**openclaw-migration**](/docs/user-guide/skills/optional/migration/migration-openclaw-migration) | Migrate a user's OpenClaw customization footprint into Elidia Agent. Imports Elidia-compatible memories, SOUL.md, command allowlists, user skills, and selected workspace assets from ~/.openclaw, then reports exactly what could not be mig... |

## mlops

| Skill | Description |
|-------|-------------|
| [**huggingface-accelerate**](/docs/user-guide/skills/optional/mlops/mlops-accelerate) | Simplest distributed training API. 4 lines to add distributed support to any PyTorch script. Unified API for DeepSpeed/FSDP/Megatron/DDP. Automatic device placement, mixed precision (FP16/BF16/FP8). Interactive config, single launch comm... |
| [**axolotl**](/docs/user-guide/skills/optional/mlops/mlops-training-axolotl) | Axolotl: YAML LLM fine-tuning (LoRA, DPO, GRPO). |
| [**chroma**](/docs/user-guide/skills/optional/mlops/mlops-chroma) | Open-source embedding database for AI applications. Store embeddings and metadata, perform vector and full-text search, filter by metadata. Simple 4-function API. Scales from notebooks to production clusters. Use for semantic search, RAG... |
| [**clip**](/docs/user-guide/skills/optional/mlops/mlops-clip) | OpenAI's model connecting vision and language. Enables zero-shot image classification, image-text matching, and cross-modal retrieval. Trained on 400M image-text pairs. Use for image search, content moderation, or vision-language tasks w... |
| [**faiss**](/docs/user-guide/skills/optional/mlops/mlops-faiss) | Facebook's library for efficient similarity search and clustering of dense vectors. Supports billions of vectors, GPU acceleration, and various index types (Flat, IVF, HNSW). Use for fast k-NN search, large-scale vector retrieval, or whe... |
| [**optimizing-attention-flash**](/docs/user-guide/skills/optional/mlops/mlops-flash-attention) | Optimizes transformer attention with Flash Attention for 2-4x speedup and 10-20x memory reduction. Use when training/running transformers with long sequences (>512 tokens), encountering GPU memory issues with attention, or need faster in... |
| [**guidance**](/docs/user-guide/skills/optional/mlops/mlops-guidance) | Control LLM output with regex and grammars, guarantee valid JSON/XML/code generation, enforce structured formats, and build multi-step workflows with Guidance - Microsoft Research's constrained generation framework |
| [**huggingface-tokenizers**](/docs/user-guide/skills/optional/mlops/mlops-huggingface-tokenizers) | Fast tokenizers optimized for research and production. Rust-based implementation tokenizes 1GB in &lt;20 seconds. Supports BPE, WordPiece, and Unigram algorithms. Train custom vocabularies, track alignments, handle padding/truncation. Integ... |
| [**instructor**](/docs/user-guide/skills/optional/mlops/mlops-instructor) | Extract structured data from LLM responses with Pydantic validation, retry failed extractions automatically, parse complex JSON with type safety, and stream partial results with Instructor - battle-tested structured output library |
| [**lambda-labs-gpu-cloud**](/docs/user-guide/skills/optional/mlops/mlops-lambda-labs) | Reserved and on-demand GPU cloud instances for ML training and inference. Use when you need dedicated GPU instances with simple SSH access, persistent filesystems, or high-performance multi-node clusters for large-scale training. |
| [**llava**](/docs/user-guide/skills/optional/mlops/mlops-llava) | Large Language and Vision Assistant. Enables visual instruction tuning and image-based conversations. Combines CLIP vision encoder with Vicuna/LLaMA language models. Supports multi-turn image chat, visual question answering, and instruct... |
| [**modal-serverless-gpu**](/docs/user-guide/skills/optional/mlops/mlops-modal) | Serverless GPU cloud platform for running ML workloads. Use when you need on-demand GPU access without infrastructure management, deploying ML models as APIs, or running batch jobs with automatic scaling. |
| [**nemo-curator**](/docs/user-guide/skills/optional/mlops/mlops-nemo-curator) | GPU-accelerated data curation for LLM training. Supports text/image/video/audio. Features fuzzy deduplication (16× faster), quality filtering (30+ heuristics), semantic deduplication, PII redaction, NSFW detection. Scales across GPUs wit... |
| [**outlines**](/docs/user-guide/skills/optional/mlops/mlops-inference-outlines) | Outlines: structured JSON/regex/Pydantic LLM generation. |
| [**peft-fine-tuning**](/docs/user-guide/skills/optional/mlops/mlops-peft) | Parameter-efficient fine-tuning for LLMs using LoRA, QLoRA, and 25+ methods. Use when fine-tuning large models (7B-70B) with limited GPU memory, when you need to train &lt;1% of parameters with minimal accuracy loss, or for multi-adapter se... |
| [**pinecone**](/docs/user-guide/skills/optional/mlops/mlops-pinecone) | Managed vector database for production AI applications. Fully managed, auto-scaling, with hybrid search (dense + sparse), metadata filtering, and namespaces. Low latency (&lt;100ms p95). Use for production RAG, recommendation systems, or se... |
| [**pytorch-fsdp**](/docs/user-guide/skills/optional/mlops/mlops-pytorch-fsdp) | Expert guidance for Fully Sharded Data Parallel training with PyTorch FSDP - parameter sharding, mixed precision, CPU offloading, FSDP2 |
| [**pytorch-lightning**](/docs/user-guide/skills/optional/mlops/mlops-pytorch-lightning) | High-level PyTorch framework with Trainer class, automatic distributed training (DDP/FSDP/DeepSpeed), callbacks system, and minimal boilerplate. Scales from laptop to supercomputer with same code. Use when you want clean training loops w... |
| [**qdrant-vector-search**](/docs/user-guide/skills/optional/mlops/mlops-qdrant) | High-performance vector similarity search engine for RAG and semantic search. Use when building production RAG systems requiring fast nearest neighbor search, hybrid search with filtering, or scalable vector storage with Rust-powered per... |
| [**sparse-autoencoder-training**](/docs/user-guide/skills/optional/mlops/mlops-saelens) | Provides guidance for training and analyzing Sparse Autoencoders (SAEs) using SAELens to decompose neural network activations into interpretable features. Use when discovering interpretable features, analyzing superposition, or studying... |
| [**simpo-training**](/docs/user-guide/skills/optional/mlops/mlops-simpo) | Simple Preference Optimization for LLM alignment. Reference-free alternative to DPO with better performance (+6.4 points on AlpacaEval 2.0). No reference model needed, more efficient than DPO. Use for preference alignment when want simpl... |
| [**slime-rl-training**](/docs/user-guide/skills/optional/mlops/mlops-slime) | Provides guidance for LLM post-training with RL using slime, a Megatron+SGLang framework. Use when training GLM models, implementing custom data generation workflows, or needing tight Megatron-LM integration for RL scaling. |
| [**stable-diffusion-image-generation**](/docs/user-guide/skills/optional/mlops/mlops-stable-diffusion) | State-of-the-art text-to-image generation with Stable Diffusion models via HuggingFace Diffusers. Use when generating images from text prompts, performing image-to-image translation, inpainting, or building custom diffusion pipelines. |
| [**tensorrt-llm**](/docs/user-guide/skills/optional/mlops/mlops-tensorrt-llm) | Optimizes LLM inference with NVIDIA TensorRT for maximum throughput and lowest latency. Use for production deployment on NVIDIA GPUs (A100/H100), when you need 10-100x faster inference than PyTorch, or for serving models with quantizatio... |
| [**distributed-llm-pretraining-torchtitan**](/docs/user-guide/skills/optional/mlops/mlops-torchtitan) | Provides PyTorch-native distributed LLM pretraining using torchtitan with 4D parallelism (FSDP2, TP, PP, CP). Use when pretraining Llama 3.1, DeepSeek V3, or custom models at scale from 8 to 512+ GPUs with Float8, torch.compile, and dist... |
| [**fine-tuning-with-trl**](/docs/user-guide/skills/optional/mlops/mlops-training-trl-fine-tuning) | TRL: SFT, DPO, PPO, GRPO, reward modeling for LLM RLHF. |
| [**unsloth**](/docs/user-guide/skills/optional/mlops/mlops-training-unsloth) | Unsloth: 2-5x faster LoRA/QLoRA fine-tuning, less VRAM. |
| [**whisper**](/docs/user-guide/skills/optional/mlops/mlops-whisper) | OpenAI's general-purpose speech recognition model. Supports 99 languages, transcription, translation to English, and language identification. Six model sizes from tiny (39M params) to large (1550M params). Use for speech-to-text, podcast... |

## productivity

| Skill | Description |
|-------|-------------|
| [**canvas**](/docs/user-guide/skills/optional/productivity/productivity-canvas) | Canvas LMS integration — fetch enrolled courses and assignments using API token authentication. |
| [**here.now**](/docs/user-guide/skills/optional/productivity/productivity-here-now) | Publish static sites to &#123;slug&#125;.here.now and store private files in cloud Drives for agent-to-agent handoff. |
| [**memento-flashcards**](/docs/user-guide/skills/optional/productivity/productivity-memento-flashcards) | Spaced-repetition flashcard system. Create cards from facts or text, chat with flashcards using free-text answers graded by the agent, generate quizzes from YouTube transcripts, review due cards with adaptive scheduling, and export/impor... |
| [**shop-app**](/docs/user-guide/skills/optional/productivity/productivity-shop-app) | Shop.app: product search, order tracking, returns, reorder. |
| [**shopify**](/docs/user-guide/skills/optional/productivity/productivity-shopify) | Shopify Admin & Storefront GraphQL APIs via curl. Products, orders, customers, inventory, metafields. |
| [**siyuan**](/docs/user-guide/skills/optional/productivity/productivity-siyuan) | SiYuan Note API for searching, reading, creating, and managing blocks and documents in a self-hosted knowledge base via curl. |
| [**telephony**](/docs/user-guide/skills/optional/productivity/productivity-telephony) | Give Elidia phone capabilities without core tool changes. Provision and persist a Twilio number, send and receive SMS/MMS, make direct calls, and place AI-driven outbound calls through Bland.ai or Vapi. |

## research

| Skill | Description |
|-------|-------------|
| [**bioinformatics**](/docs/user-guide/skills/optional/research/research-bioinformatics) | Gateway to 400+ bioinformatics skills from bioSkills and ClawBio. Covers genomics, transcriptomics, single-cell, variant calling, pharmacogenomics, metagenomics, structural biology, and more. Fetches domain-specific reference material on... |
| [**darwinian-evolver**](/docs/user-guide/skills/optional/research/research-darwinian-evolver) | Evolve prompts/regex/SQL/code with Imbue's evolution loop. |
| [**domain-intel**](/docs/user-guide/skills/optional/research/research-domain-intel) | Passive domain reconnaissance using Python stdlib. Subdomain discovery, SSL certificate inspection, WHOIS lookups, DNS records, domain availability checks, and bulk multi-domain analysis. No API keys required. |
| [**drug-discovery**](/docs/user-guide/skills/optional/research/research-drug-discovery) | Pharmaceutical research assistant for drug discovery workflows. Search bioactive compounds on ChEMBL, calculate drug-likeness (Lipinski Ro5, QED, TPSA, synthetic accessibility), look up drug-drug interactions via OpenFDA, interpret ADMET... |
| [**duckduckgo-search**](/docs/user-guide/skills/optional/research/research-duckduckgo-search) | Free web search via DuckDuckGo — text, news, images, videos. No API key needed. Prefer the `ddgs` CLI when installed; use the Python DDGS library only after verifying that `ddgs` is available in the current runtime. |
| [**gitnexus-explorer**](/docs/user-guide/skills/optional/research/research-gitnexus-explorer) | Index a codebase with GitNexus and serve an interactive knowledge graph via web UI + Cloudflare tunnel. |
| [**osint-investigation**](/docs/user-guide/skills/optional/research/research-osint-investigation) | Public-records OSINT investigation framework — SEC EDGAR filings, USAspending contracts, Senate lobbying, OFAC sanctions, ICIJ offshore leaks, NYC property records (ACRIS), OpenCorporates registries, CourtListener court records, Wayback... |
| [**parallel-cli**](/docs/user-guide/skills/optional/research/research-parallel-cli) | Optional vendor skill for Parallel CLI — agent-native web search, extraction, deep research, enrichment, FindAll, and monitoring. Prefer JSON output and non-interactive flows. |
| [**qmd**](/docs/user-guide/skills/optional/research/research-qmd) | Search personal knowledge bases, notes, docs, and meeting transcripts locally using qmd — a hybrid retrieval engine with BM25, vector search, and LLM reranking. Supports CLI and MCP integration. |
| [**scrapling**](/docs/user-guide/skills/optional/research/research-scrapling) | Web scraping with Scrapling - HTTP fetching, stealth browser automation, Cloudflare bypass, and spider crawling via CLI and Python. |
| [**searxng-search**](/docs/user-guide/skills/optional/research/research-searxng-search) | Free meta-search via SearXNG — aggregates results from 70+ search engines. Self-hosted or use a public instance. No API key needed. Falls back automatically when the web search toolset is unavailable. |

## security

| Skill | Description |
|-------|-------------|
| [**1password**](/docs/user-guide/skills/optional/security/security-1password) | Set up and use 1Password CLI (op). Use when installing the CLI, enabling desktop app integration, signing in, and reading/injecting secrets for commands. |
| [**oss-forensics**](/docs/user-guide/skills/optional/security/security-oss-forensics) | Supply chain investigation, evidence recovery, and forensic analysis for GitHub repositories. Covers deleted commit recovery, force-push detection, IOC extraction, multi-source evidence collection, hypothesis formation/validation, and st... |
| [**rea**](/docs/user-guide/skills/optional/security/security-rea) | Reverse-engineer a binary the user owns or is authorized to analyze, using the rea-agents MCP server (`npx rea-agents`). Use when the user explicitly asks to inspect, disassemble, decompile, or understand the behaviour of a target binary... |
| [**sherlock**](/docs/user-guide/skills/optional/security/security-sherlock) | OSINT username search across 400+ social networks. Hunt down social media accounts by username. |
| [**web-pentest**](/docs/user-guide/skills/optional/security/security-web-pentest) | Authorized web application penetration testing — reconnaissance, vulnerability analysis, proof-based exploitation, and professional reporting. Adapts Shannon's "No Exploit, No Report" methodology with hard guardrails for scope, authoriza... |

## software-development

| Skill | Description |
|-------|-------------|
| [**application-security**](/docs/user-guide/skills/optional/software-development/software-development-application-security) | Secure applications — threat modeling, input validation, authn/authz, secrets and dependency risk. |
| [**ci-cd-engineering**](/docs/user-guide/skills/optional/software-development/software-development-ci-cd-engineering) | Build CI/CD pipelines — builds, tests, artifacts, environments and release automation. |
| [**cloud-architecture**](/docs/user-guide/skills/optional/software-development/software-development-cloud-architecture) | Design cloud architecture — providers, networking, compute, storage, cost and resilience. |
| [**code-wiki**](/docs/user-guide/skills/optional/software-development/software-development-code-wiki) | Generate wiki docs + Mermaid diagrams for any codebase. |
| [**database-optimization**](/docs/user-guide/skills/optional/software-development/software-development-database-optimization) | Optimize databases — query plans, indexing, schema tuning, connection pooling and load testing. |
| [**devops-engineering**](/docs/user-guide/skills/optional/software-development/software-development-devops-engineering) | Run DevOps — environments, deployment, monitoring, incident response and infrastructure as code. |
| [**performance-optimization**](/docs/user-guide/skills/optional/software-development/software-development-performance-optimization) | Optimize performance — profiling, bottlenecks, load testing, caching and measured improvements. |
| [**rest-graphql-debug**](/docs/user-guide/skills/optional/software-development/software-development-rest-graphql-debug) | Debug REST/GraphQL APIs: status codes, auth, schemas, repro. |

## space

| Skill | Description |
|-------|-------------|
| [**astronomical-data-analysis**](/docs/user-guide/skills/optional/space/space-astronomical-data-analysis) | Analyse astronomical data — FITS images, spectra, light curves, catalogs and statistical inference. |
| [**astrophotography**](/docs/user-guide/skills/optional/space/space-astrophotography) | Astrophotography — planning, acquisition, calibration frames, stacking and post-processing. |
| [**telescope-data-interpretation**](/docs/user-guide/skills/optional/space/space-telescope-data-interpretation) | Interpret telescope data products — headers, calibration, artifacts, signal and noise. |

## system

| Skill | Description |
|-------|-------------|
| [**bash-automation**](/docs/user-guide/skills/optional/system/system-bash-automation) | Automate POSIX shell tasks with Bash — scripts, pipelines, text processing, error handling and scheduling. |
| [**network-configuration**](/docs/user-guide/skills/optional/system/system-network-configuration) | Configure host networking — interfaces, routes, DNS, firewall rules and connectivity testing. |
| [**powershell-automation**](/docs/user-guide/skills/optional/system/system-powershell-automation) | Automate Windows and cross-platform tasks with PowerShell — objects, pipelines, remoting and modules. |
| [**remote-system-administration**](/docs/user-guide/skills/optional/system/system-remote-system-administration) | Administer remote systems securely — SSH, remote sessions, file transfer, tunnelling and audit. |
| [**system-performance-optimization**](/docs/user-guide/skills/optional/system/system-system-performance-optimization) | Tune system performance — measure bottlenecks, tune CPU, memory, disk, I/O and services. |
| [**virtual-machine-management**](/docs/user-guide/skills/optional/system/system-virtual-machine-management) | Manage virtual machines — create, configure, snapshot, network and operate VMs and hypervisors. |

## web-development

| Skill | Description |
|-------|-------------|
| [**page-agent**](/docs/user-guide/skills/optional/web-development/web-development-page-agent) | Embed alibaba/page-agent into your own web application — a pure-JavaScript in-page GUI agent that ships as a single &lt;script> tag or npm package and lets end-users of your site drive the UI with natural language ("click login, fill userna... |
| [**playwright-cli**](/docs/user-guide/skills/optional/web-development/web-development-playwright-cli) | Automate a real browser with Microsoft's Playwright CLI (`@playwright/cli`) — open pages, click, type, fill, screenshot, trace/video, accessibility snapshots, and run Playwright test scripts against web apps. Use when the user needs dete... |

---

## Contributing Optional Skills

To add a new optional skill to the repository:

1. Create a directory under `optional-skills/<category>/<skill-name>/`
2. Add a `SKILL.md` with standard frontmatter (name, description, version, author)
3. Include any supporting files in `references/`, `templates/`, or `scripts/` subdirectories
4. Submit a pull request — the skill will appear in this catalog and get its own docs page once merged
