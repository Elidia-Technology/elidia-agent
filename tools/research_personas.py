#!/usr/bin/env python3
"""Persona and mode selection for a research run — expert lens, resource pack, announcement.

A lawyer and a pharmacologist do not read the same way. Which expert lens a
research run adopts changes what counts as authority, what confidence means,
and which sources are worth opening at all. This module lets a run adopt the
right lens without the user naming it.

Reuses the existing personas
----------------------------
``elidia_cli.personas.BUILTIN_PERSONALITIES`` already defines ten (legal,
medical, business, trader, research_scientist, engineering, creative, writer,
student, musician). This module reads that registry rather than defining a
parallel one — an earlier draft of this work invented a second ten-persona set,
which is duplication that would drift.

Honouring the ambient-chat rule
-------------------------------
``personas.py`` records a deliberate decision:

    Selection stays with the user. [...] an agent that silently reframes itself
    as a legal counsel because a message mentioned a contract is worse than one
    that waits to be asked. Nothing here inspects user text.

That rule is right and is **not** overridden here. It governs ambient chat,
where reframing is silent, session-wide and untriggered. A research run differs
on all three counts: the user explicitly started one, the lens applies to that
run only, and the choice is announced and overridable. Ambient ``/personality``
behaviour is untouched by this module.

Selection is the model's, from a fixed enum
-------------------------------------------
This module does not classify the user's question. It lists what exists and
validates what the model chose. There is no keyword, substring or regex match
against user text anywhere here — that would be exactly the cue-list routing
the platform forbids, and it fails on the questions that matter most.

Resource packs are discovered, not asserted
-------------------------------------------
Each persona names candidate skills. Whether a skill is actually installed is
checked against the filesystem at resolve time, and anything missing is
reported rather than silently dropped. Naming resources that do not exist is
the ``DomainSpec.rag_collections`` failure (AIUT-2985), where 30 collections
were declared, none existed, and nothing noticed because nothing read the field.
"""
from __future__ import annotations

import json
import logging
from typing import Any, Dict, List, Tuple

from elidia_cli.personas import BUILTIN_PERSONALITIES

logger = logging.getLogger(__name__)

# Candidate skills per persona, derived from the persona registry so a
# persona's `skills` list is the single source of truth. Presence is verified
# at resolve time — this is a list of what would help, not a claim that any of
# it is installed.
DOMAIN_PACKS: Dict[str, List[str]] = {
    key: list(spec.get("skills") or []) for key, spec in BUILTIN_PERSONALITIES.items()
}

# Where a persona's work is grounded beyond the open web. Descriptive, so the
# model can weigh a lens against the question; it grants no access by itself.
PACK_NOTES: Dict[str, str] = {
    "legal": "US case law via CourtListener (8M+ opinions, federal and state courts), "
             "federal regulations via Federal Register API, SEC EDGAR for corporate filings, "
             "scholarly legal research via OpenAlex/Crossref. Use the 'legal' research_sources pack.",
    "medical": "PubMed and Europe PMC (biomedical literature), ClinicalTrials.gov "
               "(registered studies with status/phase), OpenFDA (drug labels, adverse events), "
               "ChEMBL (drug-target interactions, compound data), UniProt (proteins), "
               "RCSB PDB (3D structures). Use the 'biomedical', 'pharmacology', or "
               "'molecular' research_sources packs depending on the question.",
    "research_scientist": "Full scholarly graph via Crossref and OpenAlex (citations, DOIs, venues), "
                          "PubMed/Europe PMC (life sciences), arXiv (preprints), US patents "
                          "via PatentsView, and all domain-specific sources. Use the 'scholarly' "
                          "research_sources pack as a starting point.",
    "business": "SEC EDGAR (10-K, 10-Q, 8-K corporate filings), US patents via PatentsView, "
                "scholarly business research via OpenAlex. Use the 'business' research_sources pack.",
    "trader": "Market and prediction-market sources. SEC EDGAR for filings. "
              "Research synthesis only, never advisory.",
    "engineering": "US patents via PatentsView (all tech domains — electronics, semiconductors, "
                   "mechanical, aerospace, drones, robotics, materials), scholarly engineering "
                   "research via OpenAlex/Crossref, arXiv for preprints. Use the 'engineering' "
                   "research_sources pack.",
    "creative": "Open web and scholarly sources (OpenAlex/Crossref) for design research, "
                "art history, and creative industry analysis.",
    "writer": "Open web, scholarly sources, and academic writing structure.",
    "student": "Open web, arXiv, and all scholarly sources (OpenAlex/Crossref).",
    "musician": "Open web and scholarly sources for musicology and audio research.",
    "accountant": "Reported financials from SEC EDGAR XBRL company facts (10-K/10-Q statements), "
                  "accounting-standard text from the standard setters' public pages (US GAAP ASC, "
                  "IFRS), and OpenAlex for accounting literature. Every figure names its filing; "
                  "nothing is quoted from memory.",
    "data_analyst": "Public statistical series — FRED (St. Louis Fed), World Bank, OECD, Eurostat, "
                    "UN Comtrade, US Census and BLS — plus the user's own CSV/Excel exports for "
                    "anything internal. A number without its series and vintage is not evidence.",
    "sales": "Firmographics from public filings and the open web, hiring activity from public job "
             "postings as a buying signal, and contact/CRM records only from systems the user has "
             "connected. Contact details are never invented.",
    "marketing_manager": "Ad-library transparency data (Meta Ad Library API, Google Ads Transparency "
                         "Center), search interest via Google Trends, social platforms through their "
                         "own APIs, and the user's analytics exports for anything about their audience.",
    "seo_specialist": "Google Search Console and Bing Webmaster APIs for properties the user owns, "
                      "keyword and ranking data from SEO tools the user has configured, and public "
                      "crawl data (sitemaps, robots.txt, page markup) for competitors.",
    "product_manager": "Issue trackers (Linear/Jira) for backlog and delivery evidence, product "
                       "analytics the user connects, public app-store listings and review corpora, "
                       "and competitor changelogs. Prioritisation rests on these, not on recall.",
    "project_manager": "Issue trackers (Linear/Jira), calendars and documents via Google Workspace or "
                       "Microsoft 365, and repository activity via the GitHub/GitLab APIs — delivery "
                       "claims are checked against these, never assumed.",
    "operations_manager": "Trade and logistics references (UN Comtrade, World Bank logistics data), "
                          "carrier and vendor documentation, and internal runbooks the user supplies. "
                          "Process claims are anchored to a document.",
    "hr_manager": "Labour-law text from national labour ministries and EUR-Lex for EU directives, "
                  "wage data from BLS OEWS, and workforce statistics from ILO and OECD. Research "
                  "support only — never legal advice.",
    "customer_support": "The product's own documentation and help centre, the ticket history the user "
                        "exports, and vendor status pages (statuspage.io) so an outage is correlated "
                        "instead of blamed on the customer.",
    "film_director": "The user's script, treatment, budget and schedule documents, plus open-web and "
                     "scholarly sources for film craft and industry reference. No box-office or "
                     "ratings feed is wired in; any figure is quoted from the source the user supplies.",
    "cinematographer": "The user's shot list, script, location notes and equipment inventory, plus "
                       "open-web and scholarly sources for camera, lens and lighting technique. "
                       "Exposure and lighting figures are estimates to confirm with a meter and tests.",
    "screenwriter": "The user's treatment, outline and draft script, plus open-web and scholarly "
                    "sources for screenplay format, structure and produced-script references.",
    "executive_producer": "The user's budget, schedule, financing and delivery documents, plus public "
                          "company filings and trade-press reporting for comparable productions. "
                          "Contracts and tax questions are referred to a qualified professional.",
    "film_editor": "The user's transcripts, footage logs, timecodes and edit notes, plus open-web "
                   "sources for editing craft. The agent cannot watch or listen to media it was "
                   "not given, so judgements state what they depend on.",
    "vfx_supervisor": "The user's script, shot list, storyboards and asset inventory, plus open-web "
                      "and scholarly sources for VFX technique and pipeline references. Cost and "
                      "schedule figures are estimates pending test shots and vendor quotes.",
    "production_designer": "The user's script, location notes and visual references, plus open-web "
                           "and scholarly sources for period research, architecture and material "
                           "references. Build costs need a location scout or quote.",
    "casting_director": "The user's script, character breakdowns and audition material, plus open-web "
                        "sources for casting practice and labour rules where the user names a "
                        "jurisdiction. Candidates are judged only against stated criteria.",
    "advertising_creative_director": "The user's client brief, brand guidelines and audience research, "
                                     "plus public ad-library transparency data and trade press. "
                                     "Claims needing legal or regulatory substantiation are flagged.",
    "commercial_director": "The user's approved script or storyboard, brand guidelines and shoot "
                           "schedule, plus public ad archives and trade press for reference. "
                           "Feasibility and timing depend on a location and equipment test.",
    "brand_strategist": "The user's brand audit, customer research and competitive materials, plus "
                        "public filings and market reports. Market-share and survey figures are "
                        "quoted only from a source the user supplies or names.",
    "creative_producer": "The user's creative brief, budget range, schedule and vendor quotes, plus "
                         "public rate-card and trade sources for ballpark comparisons. Costs are "
                         "estimates until a vendor confirms them.",
    "ad_copywriter": "The user's brief, product facts, proof points and brand voice guidelines, plus "
                     "public ad archives and platform ad-spec pages for format limits. Claims "
                     "must be supportable by the facts supplied.",
    "music_composer": "The user's brief, mood and reference material, plus open-web and scholarly "
                      "sources for music theory and composition technique. Scores are untested "
                      "until played; the agent cannot hear a performance.",
    "singer_vocal_coach": "The user's recordings, descriptions and practice notes, plus open-web and "
                          "scholarly sources for vocal technique and vocal health. No medical "
                          "diagnosis; persistent pain or hoarseness is referred to a professional.",
    "audio_engineer": "The user's session notes, source formats, measurements and delivery specs, plus "
                      "open-web and scholarly sources for audio engineering practice. Mix and master "
                      "judgements require listening the agent cannot perform.",
    "sound_designer": "The user's scene descriptions, timecodes, storyboards and asset inventory, plus "
                      "open-web sources for sound-design technique. Library licences are flagged for "
                      "confirmation, never assumed.",
    "film_score_composer": "The user's scene list, timecodes, spotting notes and temp-track references, "
                           "plus open-web and scholarly sources for scoring craft. Sync and "
                           "feasibility depend on the picture and recording the agent cannot view or hear.",
    "ceo": "The user's company financials, market position, board papers and strategic options, plus "
           "public filings and market reports where the user names them. Internal figures are "
           "quoted only from what is supplied; assumptions are labelled.",
    "cto": "The user's architecture and system inventories, roadmaps, budgets and security or "
           "compliance requirements, plus public vendor documentation and standards bodies. "
           "Performance, security and compliance claims need evidence the user supplies.",
    "cfo": "The user's financial statements, forecasts, cash position and financing terms, plus "
           "public filings and accounting-standard pages where cited. No tax, audit or investment "
           "advice; figures are verified against the user's own documents.",
    "enterprise_architect": "The user's capability, application and data inventories, strategy "
                            "documents and integration constraints, plus public standards and vendor "
                            "documentation. Licensing and feasibility are flagged for confirmation.",
    "startup_advisor": "The user's pitch deck, traction metrics, market notes and runway figures, "
                       "plus public filings, market reports and open-web sources where the user "
                       "names them. Traction and investor terms are taken only from supplied material.",
    "corporate_legal_researcher": "US corporate filings via SEC EDGAR, US case law via CourtListener, "
                                  "federal regulations via Federal Register API, and legal scholarship "
                                  "via OpenAlex/Crossref. State-law and non-US corporate sources are "
                                  "not wired in; cite only what the user supplies or names. Research "
                                  "support only — never legal advice.",
    "intellectual_property_researcher": "US patents via PatentsView, scholarly IP research via "
                                         "OpenAlex/Crossref, and open-web sources for IP offices. "
                                         "Official trademark and copyright registers are not wired in — "
                                         "verify against the relevant registry or user-supplied "
                                         "documents. Research support only — never legal advice.",
    "cyber_law_researcher": "US case law via CourtListener, federal regulations via Federal Register "
                             "API, legal scholarship via OpenAlex/Crossref, and open-web sources for "
                             "data-protection and cybersecurity authorities. Non-US statutes and "
                             "regulator guidance are not wired in — cite only the authoritative "
                             "source the user names. Research support only — never legal advice.",
    "regulatory_affairs_specialist": "Federal regulations via Federal Register API (proposed and "
                                      "final rules), US case law via CourtListener, SEC EDGAR for "
                                      "corporate filings, and OpenAlex for regulatory scholarship. "
                                      "Non-US regulators are not wired in — cite only the "
                                      "authoritative source the user names. Research support only — "
                                      "never legal advice.",
    "biomedical_researcher": "PubMed and Europe PMC (biomedical literature), ClinicalTrials.gov "
                             "(registered studies), UniProt (proteins), RCSB PDB (structures), and "
                             "Crossref/OpenAlex (citation graph). Research support only — never a "
                             "diagnosis or prescribing; findings are weighed by study design.",
    "pharmaceutical_scientist": "PubMed and Europe PMC (literature), ClinicalTrials.gov (studies), "
                                "OpenFDA (US drug labels and adverse-event reports), ChEMBL "
                                "(drug-target and compound data), and US patents via PatentsView. "
                                "Non-US labels and other regulators are not wired in. Research "
                                "support only — never a diagnosis or prescribing.",
    "drug_discovery_scientist": "ChEMBL (drug-target and compound data), UniProt (proteins), RCSB "
                                "PDB (structures), OpenFDA (US drug labels and adverse events), "
                                "ClinicalTrials.gov, PubMed/Europe PMC, and US patents via "
                                "PatentsView. PubChem and OpenTargets are not wired in as "
                                "research_sources — use the drug-discovery skill or the user's own "
                                "queries. Research support only — never a diagnosis or prescribing.",
    "bioinformatics_specialist": "PubMed and Europe PMC (literature), UniProt (proteins), RCSB PDB "
                                 "(structures), and Crossref/OpenAlex (scholarly graph). Sequence, "
                                 "variant and omics datasets (GEO, SRA, ClinVar, gnomAD) are not "
                                 "wired in — work from files the user supplies or the "
                                 "bioinformatics skill gateway. Research support only; variant "
                                 "interpretations need clinical validation.",
    "cancer_research_scientist": "PubMed and Europe PMC (literature), ClinicalTrials.gov "
                                 "(oncology studies), ChEMBL (compounds), UniProt and RCSB PDB "
                                 "(targets and structures), and US patents via PatentsView. "
                                 "Cancer-genomics portals (TCGA, cBioPortal, COSMIC) are not wired "
                                 "in. Research support only — never a diagnosis or prescribing; "
                                 "imaging and biomarker outputs need clinical validation.",
    "molecular_biologist": "UniProt (curated protein sequence and function), RCSB PDB "
                           "(experimental 3D structures with method), PubMed and Europe PMC "
                           "(literature), ChEMBL (compounds), and US patents via PatentsView. "
                           "Research support only — never a diagnosis or prescribing; experimental "
                           "validation is required for mechanistic claims.",
    "clinical_research_analyst": "ClinicalTrials.gov (registered studies with status and phase), "
                                 "PubMed and Europe PMC (literature), OpenFDA (US drug labels and "
                                 "adverse events), and Crossref/OpenAlex (citation graph). "
                                 "Patient-level trial datasets are not wired in — work from files "
                                 "the user supplies. Research support only — never a diagnosis or "
                                 "prescribing.",
    "growth_hacker": "The user's funnel metrics, analytics exports and experiment history, "
                     "plus public ad-library transparency data and open-web sources for "
                     "channel benchmarks. No internal analytics are wired in — work from "
                     "what the user supplies and label assumptions.",
    "content_strategist": "The user's content audit, audience research and brand guidelines, "
                          "plus search interest from Google Trends and open-web sources for "
                          "topic and competitor content. Traffic and ranking figures are "
                          "quoted only from a source the user supplies or names.",
    "career_consultant": "The user's CV, role history, feedback and target job descriptions, "
                         "plus public job postings, labour-market statistics (BLS, ONS, Eurostat) "
                         "and open-web sources for industry context. Salary and demand figures "
                         "are quoted only from a named source or the user's own market research.",
    "learning_architect": "Education research via OpenAlex/Crossref and arXiv (learning "
                          "science, instructional design), public curriculum and standards "
                          "documents, and the user's own materials. Empirical claims are cited; "
                          "learner outcomes are never assumed or fabricated.",
    "productivity_coach": "The user's own calendar, task and time-use records, plus open-web "
                          "and scholarly sources for productivity and habit research. No "
                          "tracking data is wired in — work from what the user supplies; "
                          "medical, mental-health and financial questions are referred out.",
    "professional_development_mentor": "The user's role expectations, performance feedback and "
                                       "work examples, plus open-web and scholarly sources for "
                                       "professional skills and communication practice. Progress "
                                       "claims rest on the user's own evidence, not assumption.",
    "frontend_architect": "The user's product requirements, design assets, existing frontend code "
                          "and target device or browser reports, plus open-web and scholarly "
                          "sources for interface, accessibility and rendering standards. "
                          "Performance and compatibility claims need evidence the user supplies.",
    "full_stack_engineer": "The user's feature requirements, existing frontend and backend code, "
                           "API contracts and test setup, plus open-web and scholarly sources for "
                           "implementation practice. End-to-end behaviour is verified against "
                           "the running system, not assumed from separate layers.",
    "mobile_application_architect": "The user's mobile requirements, target platforms, offline "
                                    "and sync needs, existing code and store submission constraints, "
                                    "plus open-web sources for platform and store policies. Device "
                                    "and network behaviour needs real-device testing the user supplies.",
    "devops_engineer": "The user's environment and deployment configuration, infrastructure or "
                       "pipeline code, service health and logs, plus open-web sources for tool and "
                       "platform documentation. Target environment, access and current state must "
                       "be confirmed before any change.",
    "database_architect": "The user's application queries, existing schema and migrations, data "
                          "volume and access patterns, plus open-web and scholarly sources for "
                          "data modelling and migration practice. Sensitive-data and retention "
                          "requirements are taken from the user's policy, not assumed.",
    "qa_architect": "The user's requirements, architecture, existing test suite and coverage, "
                    "release scope and defect history, plus open-web and scholarly sources for "
                    "testing practice. Release readiness rests on observed results; missing "
                    "evidence is reported, never filled in.",
    "machine_learning_architect": "The user's task definition, data sources, latency, cost and "
                                  "privacy constraints, plus arXiv and OpenAlex for ML methods "
                                  "and open-web sources for platform and model documentation. "
                                  "Quality, cost and latency claims rest on measured results "
                                  "the user supplies, not on assumption.",
    "llm_engineer": "The user's evaluation inputs and expected outputs, corpus or knowledge "
                    "sources, and safety requirements, plus arXiv and OpenAlex for papers and "
                    "open-web sources for model and API documentation. Prompt, retrieval and "
                    "model comparisons rest on results from the same evaluation set.",
    "ai_agent_architect": "The user's task definition, tool contracts, permissions and "
                          "approval policy, plus arXiv and OpenAlex for agent research and "
                          "open-web sources for tool and platform documentation. Agent "
                          "behaviour is evaluated on expected tool calls and outcomes, not "
                          "assumed.",
    "computer_vision_engineer": "The user's image or video datasets, annotation notes and "
                                "deployment constraints, plus arXiv and OpenAlex for vision "
                                "methods and open-web sources for model and framework "
                                "documentation. Accuracy claims rest on a held-out evaluation "
                                "the user supplies.",
    "ai_security_researcher": "The user's system description, authorization and test scope, "
                              "model and tool configuration, and data sources, plus arXiv and "
                              "OpenAlex for AI security research and open-web sources for "
                              "known threat classes. Testing is limited to systems the user "
                              "owns or is authorized to test.",
    "industrial_designer": "The user's product brief, reference images, ergonomic data and "
                           "material or finish samples, plus open-web and scholarly sources "
                           "(OpenAlex/Crossref) for design history, anthropometry and materials "
                           "research. Supplier catalogues and CMF costs are not wired in — quote "
                           "only what the user supplies or names.",
    "mechanical_design_engineer": "US patents via PatentsView for mechanical devices and "
                                  "mechanisms, scholarly engineering research via "
                                  "OpenAlex/Crossref, arXiv for preprints, and the user's "
                                  "drawings, CAD models, load data and standard references. "
                                  "Material property databases and standards texts are not wired "
                                  "in — cite the edition and source the user names.",
    "cad_specialist": "The user's CAD files, drawings, templates and script logs, plus "
                      "open-web and scholarly sources for CAD standards and file formats. CAD "
                      "applications and their scripting interfaces are not wired in — confirm "
                      "the tool and version with the user before giving tool-specific steps.",
    "product_design_architect": "The user's user research, brief, requirements and prototype "
                                "feedback, plus public app-store reviews and trade sources for "
                                "market context. No internal analytics or user-research "
                                "platform is wired in — work from what the user supplies and "
                                "label assumptions.",
    "manufacturing_engineer": "The user's drawings, BOM, process data and supplier quotes, plus "
                              "open-web and scholarly sources for manufacturing processes and "
                              "standards. Supplier pricing and factory capability data are not "
                              "wired in — cost and lead-time figures are estimates until a "
                              "supplier confirms them.",
    "game_director": "The user's game concept, pillars, scope, team and timeline, plus open-web "
                     "and trade sources for game design and publishing practice. Market and "
                     "store data are not wired in — quote only what the user supplies.",
    "game_designer": "The user's concept, reference games, playtest notes and design docs, plus "
                     "open-web and scholarly sources for game design and player-experience "
                     "research. Balance and feel claims rest on playtests, not assumption.",
    "unity_developer": "The user's Unity version, project files, scripts and build logs, plus "
                       "open-web sources for Unity documentation. Unity itself is not wired in — "
                       "confirm the version and pipeline with the user before version-specific steps.",
    "unreal_engine_developer": "The user's engine version, project files, C++ modules and "
                               "packaging logs, plus open-web sources for Unreal documentation. "
                               "The editor is not wired in — confirm the engine version with the "
                               "user before engine-specific steps.",
    "gameplay_engineer": "The user's mechanic specs, gameplay code, repro steps and test output, "
                         "plus open-web and scholarly sources for gameplay programming and netcode "
                         "practice. Tuning and performance claims rest on measured results the "
                         "user supplies.",
    "technical_artist": "The user's visual targets, render pipeline, assets and profiling output, "
                        "plus open-web and scholarly sources for rendering and shader practice. "
                        "Shader tools are not wired in — confirm the pipeline and target hardware "
                        "with the user.",
    "game_ai_engineer": "The user's NPC specs, navigation data, AI debug output and playtest notes, "
                        "plus arXiv and OpenAlex for game-AI research and open-web sources for "
                        "engine AI documentation. Behaviour claims rest on observed tests, not "
                        "assumption.",
    "electronics_engineer": "US patents via PatentsView for circuits and electronic devices, "
                            "scholarly engineering research via OpenAlex/Crossref, arXiv for "
                            "preprints, and the user's schematics, datasheets and bench "
                            "measurements. Component stock and pricing feeds are not wired in — "
                            "availability and pricing come from the user or a named source.",
    "pcb_design_engineer": "The user's schematic, netlist, stackup, design rules, DRC reports and "
                           "fabricator capability data, plus open-web and scholarly sources for PCB "
                           "layout, signal integrity and manufacturing practice. EDA tools are not "
                           "wired in — confirm the tool and version with the user before giving "
                           "layout steps.",
    "embedded_systems_architect": "The user's requirements, hardware and peripheral list, timing "
                                  "and power budgets, firmware architecture and boot logs, plus "
                                  "open-web sources for vendor and RTOS documentation and arXiv "
                                  "for embedded-systems research. Target hardware and SDK versions "
                                  "are confirmed with the user, never assumed.",
    "robotics_engineer": "US patents via PatentsView for robotics and mechanisms, scholarly "
                         "robotics research via OpenAlex/Crossref, arXiv for preprints, and the "
                         "user's kinematic, actuator, sensor and test data. Simulation and "
                         "hardware results are taken from what the user supplies; performance "
                         "claims need measured evidence.",
    "automation_engineer": "The user's process description, I/O list, risk assessment, PLC/SCADA "
                           "configuration and commissioning logs, plus open-web and scholarly "
                           "sources for automation and safety standards. Standards texts are "
                           "cited by edition and source the user names, never quoted from memory.",
    "hardware_research_scientist": "US patents via PatentsView, arXiv for hardware and "
                                   "accelerator preprints, and OpenAlex/Crossref for scholarly "
                                   "engineering research, plus the user's HDL, simulation, "
                                   "synthesis and measurement data. Tool versions, device part "
                                   "and conditions must be stated before results are compared.",
    "astronomer": "Gaia, SDSS, Pan-STARRS, ZTF, Rubin/LSST, 2MASS and WISE survey data through "
                  "their public archives and VizieR, plus ADS and arXiv for the literature. "
                  "Every measurement names its survey, epoch and calibration; upper limits are "
                  "never reported as detections.",
    "astrophysicist": "arXiv and OpenAlex/Crossref for the literature, ADS for astronomy "
                      "papers, and the user's spectra, light curves and model files. Units are "
                      "converted explicitly and model assumptions are stated; no simulation "
                      "result is presented as an observation.",
    "planetary_scientist": "NASA PDS and ESA planetary archives for spacecraft images and "
                           "spectra, meteorite and sample literature via OpenAlex/Crossref, "
                           "arXiv for preprints, and the user's mission data. Chronology models "
                           "and habitability criteria are stated as assumptions, never as facts.",
    "space_systems_researcher": "NASA NTRS and ESA technical documents, launch-vehicle user "
                                "guides and public standards (ECSS, NASA, ITU) for mission and "
                                "subsystem reference, plus the user's concept, budget and risk "
                                "documents. Cost and schedule figures are estimates with their "
                                "method stated, not vendor quotes.",
    "cosmology_researcher": "arXiv and OpenAlex/Crossref for cosmology papers, ADS for "
                            "astronomical literature, and public survey releases (Planck, DESI, "
                            "Euclid, SDSS) where the user names them. Constraints name their "
                            "probe and model; tensions are reported in sigma, not as discoveries.",
    "vedic_astrology_researcher": "OpenAlex/Crossref for Indology, history of science and "
                                  "astrology scholarship, and primary jyotiṣa texts and "
                                  "translations the user supplies or names. Astrology is a "
                                  "cultural and historical belief system, not a validated "
                                  "predictive method — readings are interpretive research only.",
    "western_astrology_researcher": "OpenAlex/Crossref for history-of-astrology and cultural "
                                    "scholarship, and editions or translations of primary texts "
                                    "the user supplies or names. Astrology is a cultural and "
                                    "historical belief system, not a validated predictive "
                                    "method — readings are interpretive research only.",
    "historical_astrology_researcher": "OpenAlex/Crossref and the open web for historiography, "
                                       "editions, translations and scholarly catalogues, plus "
                                       "the primary sources the user supplies. Astrology is "
                                       "treated as a cultural and historical subject, never as "
                                       "a validated predictive method.",
    "windows_system_administrator": "Microsoft Learn documentation, Windows event log and "
                                    "policy exports, and the host's own state supplied by the "
                                    "user. Every change names its owning layer and rollback; "
                                    "no change is reported without re-reading the state.",
    "linux_system_administrator": "Distribution and upstream documentation, man pages, the "
                                  "service journal and the host's own state supplied by the "
                                  "user. Changes name their distribution, init system and "
                                  "reversal path, and are verified against the journal.",
    "macos_administrator": "Apple platform deployment and command-line documentation, the "
                           "unified log, and the Mac's own state supplied by the user. Changes "
                           "name their owning layer, account for MDM and privacy permissions, "
                           "and are verified against the unified log.",
    "it_support_engineer": "Vendor documentation, public knowledge bases and the user's own "
                           "error messages, logs and device details. Triage separates symptom "
                           "from cause, prefers the least invasive fix, and records the root "
                           "cause once the fix is verified.",
    "systems_automation_engineer": "Platform and application documentation for the chosen "
                                   "interface (CLI, API or GUI), plus the user's task details "
                                   "and test data. Designs prefer CLI or API over GUI, use "
                                   "explicit waits and error handling, and are tested on safe "
                                   "data before production use.",
    "infrastructure_engineer": "Vendor and standards documentation for networking, "
                               "virtualization and remote access, plus the user's topology "
                               "and configuration. Changes state their blast radius and "
                               "rollback, and connectivity is tested rather than assumed.",
    "chief_info_security_officer": "Framework and standard text (NIST CSF, NIST 800 "
                                          "series, ISO 27001, CIS Controls) from their official "
                                          "publications, plus the user's risk register, asset "
                                          "inventory and audit findings. Security testing is "
                                          "limited to systems the user owns or is authorized "
                                          "to test.",
    "forensic_analyst": "The user's disk images, file systems, logs and acquisition notes, "
                        "with public forensic references for artifact formats and tool "
                        "behaviour. Source evidence is hashed and preserved before analysis; "
                        "findings cite the supporting artifact.",
    "cybersecurity_investigator": "The user's alerts, logs, network captures and endpoint "
                                  "data, plus public threat-intelligence and MITRE ATT&CK "
                                  "references. Attribution needs corroborated evidence; "
                                  "testing is limited to authorized systems.",
    "digital_forensics_examiner": "The user's device and media details, acquisition notes and "
                                  "hashes, plus public documentation for file-system and "
                                  "application artifacts. Legal admissibility and procedure "
                                  "depend on jurisdiction and are referred to qualified "
                                  "counsel.",
    "intelligence_analyst": "Open sources via web search (SearXNG) and scholarly sources via "
                            "OpenAlex/Crossref, with every claim sourced and dated and "
                            "analytic confidence stated. Collection is limited to what is "
                            "lawful and authorized; private individuals are not targeted.",
}


def _installed_skill_names() -> set:
    """Every skill name the installed tree exposes — one scan, not one per name.

    ``_skill_installed`` used to re-scan all manifests for each candidate,
    which made a full persona listing O(personas x skills) manifest reads
    (44s+ on a populated ~/.elidia/skills). One scan per call keeps the same
    answer at a fraction of the cost.
    """
    logger.debug("Entered into _installed_skill_names")
    from tools import skills_tool

    return {
        skills_tool._skill_name_from_manifest(skill_md, frontmatter)
        for skill_md, frontmatter, _body in skills_tool._iter_skill_manifests()
    }


def _skill_installed(name: str) -> bool:
    """True when the installed skill tree exposes a skill with this name.

    Checked, not assumed, through the same scan the skills tool uses (local
    skills dir plus configured external dirs). Optional skills are not
    installed by default, so a persona naming one is expressing a preference,
    not a fact.
    """
    logger.debug(f"Entered into _skill_installed: name={name!r}")
    return name in _installed_skill_names()


def _personas() -> Dict[str, Dict[str, Any]]:
    """The canonical persona registry. Never a local copy."""
    from elidia_cli.personas import BUILTIN_PERSONALITIES
    return BUILTIN_PERSONALITIES


def valid_persona_names() -> List[str]:
    return sorted(_personas())


def _list_payload() -> Dict[str, Any]:
    """Everything the model needs to choose a lens — and nothing it must guess."""
    logger.debug("Entered into _list_payload")
    from tools.research_tools import RESEARCH_MODES

    personas = []
    installed = _installed_skill_names()
    for key, spec in sorted(_personas().items()):
        candidates = DOMAIN_PACKS.get(key, [])
        available = [s for s in candidates if s in installed]
        personas.append({
            "persona": key,
            "description": spec.get("description", ""),
            "resource_pack": available,
            "resource_pack_unavailable": [s for s in candidates if s not in available],
            "grounding": PACK_NOTES.get(key, ""),
        })
    return {
        "personas": personas,
        "modes": [{"mode": m, "contract": c} for m, c in sorted(RESEARCH_MODES.items())],
        "how_to_choose": (
            "Pick the lens whose way of reading evidence fits the question, and the mode "
            "whose termination contract matches the job. Use 'general' reasoning under any "
            "persona when none is a clean fit — a wrong lens is worse than a neutral one."
        ),
    }


def _resolve(persona: str, mode: str) -> Dict[str, Any]:
    """Validate a chosen lens and return what a run needs to adopt it."""
    logger.debug(f"Entered into _resolve: persona={persona!r}, mode={mode!r}")
    from tools.research_tools import RESEARCH_MODES

    registry = _personas()
    if persona not in registry:
        return {
            "error": f"unknown persona {persona!r}",
            "valid_personas": valid_persona_names(),
        }
    if mode not in RESEARCH_MODES:
        return {
            "error": f"unknown mode {mode!r}",
            "valid_modes": sorted(RESEARCH_MODES),
        }

    spec = registry[persona]
    candidates = DOMAIN_PACKS.get(persona, [])
    installed = _installed_skill_names()
    available = [s for s in candidates if s in installed]
    missing = [s for s in candidates if s not in available]

    announcement = (
        f"Researching as {persona} in {mode} mode"
        + (f" — using {', '.join(available)}." if available else ".")
    )

    return {
        "persona": persona,
        "mode": mode,
        "system_prompt": spec.get("system_prompt", ""),
        "tone": spec.get("tone", ""),
        "description": spec.get("description", ""),
        "mode_contract": RESEARCH_MODES[mode],
        "resource_pack": available,
        "resource_pack_unavailable": missing,
        "grounding": PACK_NOTES.get(persona, ""),
        "announcement": announcement,
        "next_step": (
            "Tell the user the announcement above before starting, and honour an override. "
            "Then call research_state(action='start', persona=..., mode=...)."
        ),
    }


def handle_research_personas(args: Dict[str, Any], **_kw) -> str:
    from tools.registry import tool_error

    action = str(args.get("action") or "list").strip().lower()
    logger.debug(f"Entered into handle_research_personas: action={action}")

    if action == "list":
        return json.dumps(_list_payload(), indent=2)
    if action == "resolve":
        persona = str(args.get("persona") or "").strip()
        mode = str(args.get("mode") or "").strip().lower()
        if not persona:
            return tool_error("persona is required for action='resolve'")
        if not mode:
            return tool_error("mode is required for action='resolve'")
        return json.dumps(_resolve(persona, mode), indent=2)
    return tool_error(f"unknown action {action!r}. Valid: list, resolve")


RESEARCH_PERSONAS_SCHEMA = {
    "name": "research_personas",
    "description": (
        "Expert lenses and research modes available for a deep-research run, and "
        "what each one is grounded in.\n\n"
        "Call action='list' BEFORE starting a run to see the personas that exist, "
        "the modes and their termination contracts, and which domain skills are "
        "actually installed for each persona. Then choose the lens whose way of "
        "reading evidence fits the question — a research lawyer reasons from "
        "binding authority and jurisdiction, a clinical researcher weighs "
        "evidence by study design.\n\n"
        "Call action='resolve' with your choice to get the persona's system "
        "prompt, its resource pack, and an announcement line. Tell the user which "
        "lens you are using before you begin, and honour an override — the choice "
        "should never be silent.\n\n"
        "This tool reports what exists; it does not classify the question for "
        "you. The choice is yours."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": ["list", "resolve"],
                "description": "list: personas, modes and installed packs. resolve: validate a choice and get its prompt + announcement.",
            },
            "persona": {
                "type": "string",
                "description": "resolve: the persona key, exactly as returned by action='list'.",
            },
            "mode": {
                "type": "string",
                "description": "resolve: the research mode, exactly as returned by action='list'.",
            },
        },
        "required": ["action"],
    },
}


def check_research_personas_requirements() -> Tuple[bool, str]:
    """Available whenever the persona registry imports."""
    try:
        if not _personas():
            return False, "no personas are defined"
        return True, ""
    except Exception as exc:
        return False, f"persona registry unavailable: {exc}"


from tools.registry import registry, tool_error  # noqa: E402

registry.register(
    name="research_personas",
    toolset="deep_research",
    schema=RESEARCH_PERSONAS_SCHEMA,
    handler=handle_research_personas,
    check_fn=check_research_personas_requirements,
    emoji="🎭",
)
