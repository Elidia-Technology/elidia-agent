"""Quality gate for the new skills (Phase 2, Plane AIUT-4510).

The 35 skills of batch 1 (filmmaking and advertising, D01/D02) and the 19
skills of batch 2 (D03 music, singing and audio production) live in the
``media`` category — bundled method skills under ``skills/media/`` and
software-driven skills under ``optional-skills/media/``. Batch 3 (D04
enterprise and business management) adds 24 skills in the ``business``
category under ``skills/business/`` and ``optional-skills/business/``.
Batch 4 (D05 legal, regulatory and compliance) adds 19 skills in the
``legal`` category under ``skills/legal/`` and ``optional-skills/legal/``.
Batch 5 (D06 medical, healthcare and biomedical research) adds 25 skills in
the ``medical`` category under ``skills/medical/`` and
``optional-skills/medical/``. Batch 6 (D07 sales, marketing, SEO and content)
adds 24 skills in the ``marketing`` category under ``skills/marketing/`` and
``optional-skills/marketing/``. Batch 7 (D08 career, education, learning and
lifestyle) adds 18 skills in the ``education`` category under
``skills/education/`` and ``optional-skills/education/``. Batch 8 (D09
software, web and mobile development) adds 21 skills in the
``software-development`` category under ``skills/software-development/`` and
``optional-skills/software-development/``. Batch 9 (D10 artificial
intelligence and machine learning) adds 11 skills in the ``ai`` category under
``skills/ai/`` and ``optional-skills/ai/``. Batch 10 (D11 AutoCAD, CAD and
industrial design) adds 14 skills in the ``engineering`` category under
``skills/engineering/`` and ``optional-skills/engineering/``. Batch 11 (D12 game
development, Unity and Unreal Engine) adds 18 skills in the ``gaming`` category
under ``skills/gaming/`` and ``optional-skills/gaming/``. Batch 12 (D13 electronics,
embedded systems and robotics) adds 18 skills in the ``engineering`` category
under ``skills/engineering/`` and ``optional-skills/engineering/``. Batch 13 (D14 accounting,
finance and taxation) adds 13 skills in the ``finance`` category under ``skills/finance/`` and
``optional-skills/finance/``. Batch 14 (D15 astronomy, astrophysics and space science) adds 13
skills in the ``space`` category under ``skills/space/`` and ``optional-skills/space/``. Batch 15
(D16 astrology and historical systems) adds 8 skills in the ``astrology`` category under
``skills/astrology/`` and ``optional-skills/astrology/``. Batch 16 (D17 operating systems,
desktop and application automation) adds 18 skills in the ``system`` category under
``skills/system/`` and ``optional-skills/system/``. The tests
enforce the batch contract:

* valid, unique kebab-case names (directory name == frontmatter name);
* bounded, non-empty descriptions (<= 160 chars for new skills);
* the four required body sections;
* ``metadata.elidia.category`` equal to the path category (``media``,
  ``business``, ``legal``, ``medical``, ``marketing``, ``education``,
  ``software-development``, ``ai``, ``engineering``, ``gaming``, ``finance``, ``space``,
  ``astrology`` or ``system``);
* honest tool declarations — ``prerequisites.commands`` entries are plain
  binary names, and optional skills declare at least one of commands or
  ``requires_toolsets``;
* ``related_skills`` point at real skills in either tree;
* no placeholder text;
* a clean ``skills_guard.scan_skill`` result (no dangerous findings).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from agent.skill_utils import is_excluded_skill_path, parse_frontmatter
from tools.skills_guard import scan_skill

ROOT = Path(__file__).resolve().parents[2]
MEDIA_DIRS = (ROOT / "skills" / "media", ROOT / "optional-skills" / "media")
BUSINESS_DIRS = (ROOT / "skills" / "business", ROOT / "optional-skills" / "business")
LEGAL_DIRS = (ROOT / "skills" / "legal", ROOT / "optional-skills" / "legal")
MEDICAL_DIRS = (ROOT / "skills" / "medical", ROOT / "optional-skills" / "medical")
MARKETING_DIRS = (ROOT / "skills" / "marketing", ROOT / "optional-skills" / "marketing")
EDUCATION_DIRS = (ROOT / "skills" / "education", ROOT / "optional-skills" / "education")
SOFTWARE_DEVELOPMENT_DIRS = (
    ROOT / "skills" / "software-development",
    ROOT / "optional-skills" / "software-development",
)
AI_DIRS = (ROOT / "skills" / "ai", ROOT / "optional-skills" / "ai")
ENGINEERING_DIRS = (ROOT / "skills" / "engineering", ROOT / "optional-skills" / "engineering")
GAMING_DIRS = (ROOT / "skills" / "gaming", ROOT / "optional-skills" / "gaming")
FINANCE_DIRS = (ROOT / "skills" / "finance", ROOT / "optional-skills" / "finance")
SPACE_DIRS = (ROOT / "skills" / "space", ROOT / "optional-skills" / "space")
ASTROLOGY_DIRS = (ROOT / "skills" / "astrology", ROOT / "optional-skills" / "astrology")
SYSTEM_DIRS = (ROOT / "skills" / "system", ROOT / "optional-skills" / "system")
NEW_SKILL_DIRS = (
    MEDIA_DIRS
    + BUSINESS_DIRS
    + LEGAL_DIRS
    + MEDICAL_DIRS
    + MARKETING_DIRS
    + EDUCATION_DIRS
    + SOFTWARE_DEVELOPMENT_DIRS
    + AI_DIRS
    + ENGINEERING_DIRS
    + GAMING_DIRS
    + FINANCE_DIRS
    + SPACE_DIRS
    + ASTROLOGY_DIRS
    + SYSTEM_DIRS
)

NEW_SKILLS = {
    # D01 filmmaking
    "film-direction", "cinematography", "screenwriting", "story-development",
    "storyboarding", "shot-composition", "camera-operation", "lighting-design",
    "production-design", "art-direction", "film-editing", "color-grading",
    "visual-effects", "cgi-production", "3d-animation", "character-development",
    "dialogue-writing", "film-budgeting", "production-management", "film-distribution",
    # D02 advertising
    "advertising-strategy", "commercial-scriptwriting", "ad-storyboarding",
    "creative-concept-development", "brand-campaign-development", "product-ad-creation",
    "video-ad-production", "social-ad-creation", "advertising-psychology",
    "creative-copywriting", "commercial-photography", "product-photography",
    "motion-graphics", "promo-video-production", "ad-performance-analysis",
    # D03 music, singing & audio production
    "music-composition", "singing-technique", "vocal-training", "music-arrangement",
    "music-theory", "music-production", "audio-engineering", "sound-design",
    "mixing", "mastering", "instrumentation", "background-score-composition",
    "film-scoring", "podcast-production", "voiceover-production", "audio-restoration",
    "music-analysis", "rhythm-and-melody-development", "music-publishing-research",
    # D04 enterprise & business management
    "business-strategy", "business-planning", "business-model-development",
    "market-research", "competitive-intelligence", "enterprise-architecture",
    "business-process-optimization", "operations-management", "project-management",
    "product-management", "risk-management", "corporate-governance",
    "strategic-planning", "business-intelligence", "business-development",
    "financial-planning", "procurement-management", "vendor-management",
    "startup-development", "investor-relations", "grant-research",
    "grant-application-preparation", "enterprise-digital-transformation",
    "organizational-development",
    # D05 legal, regulatory & compliance
    "legal-research", "indian-law-research", "international-law-research",
    "corporate-law-research", "contract-drafting-assistance",
    "data-protection-compliance", "intellectual-property-research",
    "patent-research", "trademark-research", "copyright-research",
    "employment-law-research", "tax-law-research", "cyber-law-research",
    "case-law-research", "litigation-research-support", "compliance-auditing",
    "legal-risk-assessment", "policy-analysis", "regulatory-change-monitoring",
    # D06 medical, healthcare & biomedical research
    "clinical-research-analysis", "medical-data-analysis", "disease-research",
    "disease-mechanism-analysis", "medical-imaging-analysis",
    "medical-diagnosis-research-support", "differential-diagnosis-research-support",
    "drug-target-identification", "drug-repurposing-research",
    "molecular-biology-research", "proteomics-research", "biotechnology-research",
    "biomedical-engineering", "clinical-trial-research", "pharmacology-research",
    "toxicology-research", "cancer-biology-research", "oncology-research",
    "cancer-detection-research", "biomarker-discovery", "immunology-research",
    "neuroscience-research", "epidemiology-research",
    "medical-literature-systematic-review", "therapeutic-candidate-evaluation",
    # D07 sales, marketing, SEO & content
    "sales-strategy", "lead-generation", "sales-prospecting", "sales-negotiation",
    "sales-funnel-optimization", "digital-marketing", "seo-strategy", "off-page-seo",
    "competitor-seo-analysis", "content-strategy", "content-writing",
    "technical-writing", "copywriting", "social-media-strategy", "brand-management",
    "reputation-management", "crm-management", "email-marketing",
    "marketing-automation", "social-media-management", "local-seo",
    "conversion-rate-optimization", "marketing-analytics",
    "campaign-performance-analysis",
    # D08 career, education, learning & lifestyle
    "career-planning", "resume-development", "interview-preparation",
    "professional-development", "skill-gap-analysis", "personalized-learning",
    "curriculum-development", "educational-research", "technical-tutoring",
    "learning-path-creation", "productivity-optimization", "time-management",
    "personal-goal-management", "lifestyle-planning",
    "professional-communication", "public-speaking", "critical-thinking",
    "knowledge-management",
    # D09 software, web & mobile development
    "software-architecture", "backend-development", "frontend-development",
    "full-stack-development", "website-development",
    "web-application-development", "mobile-application-development",
    "api-development", "database-architecture", "software-testing",
    "quality-assurance", "distributed-systems-engineering",
    "microservices-architecture", "system-integration",
    "technical-documentation",
    "database-optimization", "devops-engineering", "cloud-architecture",
    "ci-cd-engineering", "performance-optimization", "application-security",
    # D10 artificial intelligence & machine learning
    "ai-architecture", "deep-learning", "llm-application-development",
    "agent-development", "prompt-engineering", "natural-language-processing",
    "machine-learning-engineering", "model-optimization", "quantization",
    "ai-security", "synthetic-data-generation",
    # D11 AutoCAD, CAD & industrial design
    "2d-cad-design", "3d-cad-modeling", "mechanical-design", "product-design",
    "industrial-design", "architectural-drafting", "engineering-drawing",
    "design-for-manufacturing", "structural-design-research",
    "technical-drawing-documentation",
    "autocad-drafting", "parametric-modeling", "3d-printing-design",
    "cad-automation",
    # D12 game development, Unity & Unreal Engine
    "game-design", "game-mechanics-design", "game-development",
    "gameplay-programming", "game-ai", "character-design", "environment-design",
    "level-design", "game-physics", "multiplayer-architecture", "game-testing",
    "game-publishing",
    # D13 electronics, embedded systems & robotics
    "electronic-circuit-design", "schematic-design", "embedded-systems",
    "robotics-engineering", "robot-motion-planning", "control-systems",
    "sensor-integration", "hardware-prototyping", "digital-electronics",
    "analog-electronics", "hardware-testing", "industrial-automation",
    # D14 accounting, finance & taxation
    "financial-accounting", "management-accounting", "financial-statement-analysis",
    "budgeting", "cost-accounting", "tax-research", "gst-compliance-research",
    "financial-auditing-support", "cash-flow-analysis", "corporate-finance",
    "financial-forecasting", "payroll-management", "financial-risk-analysis",
    # D15 astronomy, astrophysics & space science
    "astronomy-research", "astrophysics-research", "celestial-mechanics",
    "orbital-mechanics", "cosmology-research", "planetary-science",
    "stellar-evolution-research", "exoplanet-research", "space-mission-research",
    "space-technology-research", "astronomical-data-analysis",
    "telescope-data-interpretation", "astrophotography",
    # D16 astrology & historical systems
    "vedic-astrology", "western-astrology", "birth-chart-interpretation",
    "historical-astrology-research", "comparative-astrology",
    "astrological-text-research", "planetary-position-calculation",
    "astrological-compatibility-analysis",
    # D17 operating systems, desktop & application automation
    "windows-administration", "linux-administration", "macos-administration",
    "operating-system-troubleshooting", "desktop-application-automation",
    "gui-interaction", "file-system-management", "software-installation",
    "application-configuration", "system-diagnostics", "log-analysis",
    "endpoint-security-management",
    "powershell-automation", "bash-automation",
    "system-performance-optimization", "network-configuration",
    "virtual-machine-management", "remote-system-administration",
}

OPTIONAL_SKILLS = {
    "film-editing", "color-grading", "visual-effects", "cgi-production", "3d-animation",
    "commercial-photography", "product-photography", "motion-graphics",
    "video-ad-production", "promo-video-production",
    "music-production", "audio-engineering", "mixing", "mastering",
    "film-scoring", "podcast-production", "voiceover-production", "audio-restoration",
    "business-intelligence", "enterprise-architecture", "financial-planning",
    "procurement-management",
    "patent-research", "trademark-research", "case-law-research",
    "litigation-research-support", "regulatory-change-monitoring",
    "medical-data-analysis", "medical-imaging-analysis", "proteomics-research",
    "drug-target-identification", "drug-repurposing-research",
    "clinical-trial-research", "cancer-detection-research", "biomarker-discovery",
    "epidemiology-research",
    "crm-management", "email-marketing", "marketing-automation",
    "social-media-management", "local-seo", "conversion-rate-optimization",
    "marketing-analytics", "campaign-performance-analysis",
    "knowledge-management",
    "database-optimization", "devops-engineering", "cloud-architecture",
    "ci-cd-engineering", "performance-optimization", "application-security",
    "machine-learning-engineering", "model-optimization", "quantization",
    "ai-security", "synthetic-data-generation",
    "autocad-drafting", "parametric-modeling", "3d-printing-design",
    "cad-automation",
    "unity-development", "unreal-engine-development", "csharp-game-programming",
    "cpp-game-programming", "shader-development", "game-optimization",
    "pcb-design", "firmware-development", "microcontroller-programming",
    "iot-development", "fpga-research", "electronic-simulation",
    "financial-forecasting", "payroll-management", "financial-risk-analysis",
    "astronomical-data-analysis", "telescope-data-interpretation", "astrophotography",
    "planetary-position-calculation", "astrological-compatibility-analysis",
    "powershell-automation", "bash-automation",
    "system-performance-optimization", "network-configuration",
    "virtual-machine-management", "remote-system-administration",
}

REQUIRED_SECTIONS = ("## When to Use", "## Procedure", "## Pitfalls", "## Verification")

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
COMMAND_RE = re.compile(r"^[A-Za-z0-9._-]+$")
PLACEHOLDER_RE = re.compile(
    r"\b(TODO|FIXME|TBD|lorem ipsum|coming soon|placeholder|dummy data|mock data)\b",
    re.IGNORECASE,
)


def _new_skill_paths() -> list[Path]:
    """The SKILL.md files for the new media, business, legal, medical and marketing skills, in both trees."""
    paths: list[Path] = []
    for base in NEW_SKILL_DIRS:
        if not base.is_dir():
            continue
        for skill_md in sorted(base.rglob("SKILL.md")):
            if is_excluded_skill_path(skill_md):
                continue
            if skill_md.parent.name in NEW_SKILLS:
                paths.append(skill_md)
    return paths


def _all_skill_names() -> set[str]:
    names: set[str] = set()
    for base in ("skills", "optional-skills"):
        for skill_md in (ROOT / base).rglob("SKILL.md"):
            if is_excluded_skill_path(skill_md):
                continue
            frontmatter, _body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            if frontmatter.get("name"):
                names.add(str(frontmatter["name"]))
    return names


SKILL_PATHS = _new_skill_paths()


def test_every_new_skill_is_present():
    found = {path.parent.name for path in SKILL_PATHS}
    assert found == NEW_SKILLS, f"missing: {sorted(NEW_SKILLS - found)}; extra: {sorted(found - NEW_SKILLS)}"


@pytest.mark.parametrize("path", SKILL_PATHS, ids=lambda p: p.parent.name)
class TestNewSkillQuality:
    def test_name_is_valid_kebab_case_and_matches_directory(self, path):
        frontmatter, _body = parse_frontmatter(path.read_text(encoding="utf-8"))
        name = str(frontmatter.get("name") or "")
        assert NAME_RE.match(name), f"{path.parent.name}: invalid name {name!r}"
        assert len(name) <= 64, f"{name!r} is longer than 64 characters"
        assert name == path.parent.name, f"name {name!r} does not match directory {path.parent.name!r}"

    def test_description_is_bounded(self, path):
        frontmatter, _body = parse_frontmatter(path.read_text(encoding="utf-8"))
        description = str(frontmatter.get("description") or "").strip()
        assert description, f"{path.parent.name} has no description"
        assert len(description) <= 160, f"{path.parent.name} description is {len(description)} chars (max 160)"

    def test_body_has_the_four_required_sections(self, path):
        text = path.read_text(encoding="utf-8")
        for section in REQUIRED_SECTIONS:
            assert section in text, f"{path.parent.name} is missing {section!r}"

    def test_category_metadata_matches_path(self, path):
        frontmatter, _body = parse_frontmatter(path.read_text(encoding="utf-8"))
        metadata = frontmatter.get("metadata") or {}
        elidia = metadata.get("elidia") or {}
        expected = path.parent.parent.name
        assert expected in {"media", "business", "legal", "medical", "marketing", "education", "software-development", "ai", "engineering", "gaming", "finance", "space", "astrology", "system"}, f"{path.parent.name} sits under unexpected category {expected!r}"
        assert elidia.get("category") == expected, (
            f"{path.parent.name} category is {elidia.get('category')!r}, expected {expected!r}"
        )

    def test_prerequisite_commands_are_plain_binaries(self, path):
        frontmatter, _body = parse_frontmatter(path.read_text(encoding="utf-8"))
        commands = (frontmatter.get("prerequisites") or {}).get("commands") or []
        for command in commands:
            assert COMMAND_RE.match(str(command)), f"{path.parent.name}: bad command {command!r}"

    def test_optional_skills_declare_honest_tool_requirements(self, path):
        if path.parent.name not in OPTIONAL_SKILLS:
            pytest.skip("bundled skill")
        frontmatter, _body = parse_frontmatter(path.read_text(encoding="utf-8"))
        metadata = frontmatter.get("metadata") or {}
        elidia = metadata.get("elidia") or {}
        commands = (frontmatter.get("prerequisites") or {}).get("commands") or []
        toolsets = elidia.get("requires_toolsets") or []
        assert commands or toolsets, (
            f"{path.parent.name} declares neither prerequisites.commands nor requires_toolsets"
        )

    def test_related_skills_point_at_real_skills(self, path):
        frontmatter, _body = parse_frontmatter(path.read_text(encoding="utf-8"))
        metadata = frontmatter.get("metadata") or {}
        elidia = metadata.get("elidia") or {}
        known = _all_skill_names()
        for related in elidia.get("related_skills") or []:
            assert related in known, f"{path.parent.name} references unknown skill {related!r}"

    def test_no_placeholder_text(self, path):
        text = path.read_text(encoding="utf-8")
        match = PLACEHOLDER_RE.search(text)
        assert match is None, f"{path.parent.name} contains placeholder text: {match.group(0)!r}"

    def test_skills_guard_reports_no_dangerous_findings(self, path):
        result = scan_skill(path.parent, source="official")
        assert result.verdict != "dangerous", f"{path.parent.name}: {result.summary}"
        assert not [f for f in result.findings if f.severity == "critical"], (
            f"{path.parent.name}: {result.summary}"
        )


def test_names_are_unique_across_both_trees():
    seen: dict[str, Path] = {}
    for path in SKILL_PATHS:
        frontmatter, _body = parse_frontmatter(path.read_text(encoding="utf-8"))
        name = str(frontmatter.get("name") or path.parent.name)
        assert name not in seen, f"duplicate skill name {name!r}: {seen[name]} and {path}"
        seen[name] = path
    assert len(seen) == len(NEW_SKILLS)

    # A new skill must not shadow an existing skill from any other category.
    counts: dict[str, list[str]] = {}
    for base in ("skills", "optional-skills"):
        for skill_md in (ROOT / base).rglob("SKILL.md"):
            if is_excluded_skill_path(skill_md):
                continue
            frontmatter, _body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            name = str(frontmatter.get("name") or skill_md.parent.name)
            counts.setdefault(name, []).append(str(skill_md.relative_to(ROOT)))
    for name in NEW_SKILLS:
        assert len(counts.get(name, [])) == 1, f"{name!r} appears in {counts.get(name)}"
