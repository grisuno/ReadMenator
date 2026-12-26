"""Immutable configuration dataclass for readmenator.

All tuneable parameters live here as frozen dataclass fields. No magic
numbers or hardcoded paths exist elsewhere in the codebase. Derived
consumers import Config and read values from an instance.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Config:
    """Single source of truth for all readmenator settings.

    Every tuneable constant -- file-size limits, directory depth,
    supported extensions, symbol pluralisation map, Mermaid style
    tokens, graph analysis thresholds, and export settings -- is
    defined here and consumed by reference elsewhere.
    """

    IGNORE_DIRS: Tuple[str, ...] = (
        ".git", "__pycache__", "venv", ".venv", "env", ".env", "node_modules",
        ".tox", ".eggs", ".pytest_cache", "build", "dist", ".idea", ".vscode",
        "target", "bin", "obj", "out", "vendor", "third_party", "deps",
        "third-party", "thirdparty", ".m2", ".gradle", ".nuget", "packages",
        "Pods", ".dart_tool", ".pub-cache", "bower_components", ".yarn",
        "Carthage", "node_packages", ".meteor", ".gitlab", ".github",
        "htmlcov", ".coverage", "__pycache__",
    )

    OUTPUT_FILENAME: str = "KNOWLEDGE_BASE.md"

    MAX_FILE_SIZE_MB: float = 10.0

    MAX_DIRECTORY_DEPTH: int = 20

    GPU_ENABLED: bool = True

    GPU_DEVICE: str = "auto"

    GPU_PROBE_TIMEOUT_S: int = 10

    GPU_LAYOUT_MIN_NODES: int = 200

    DOCSTRING_LOOKBACK_LINES: int = 15

    FILE_HEADER_MAX_LINES: int = 30

    MERMAID_MAX_NODES: int = 300

    MERMAID_MAX_SYMBOLS_PER_FILE: int = 5

    MERMAID_MAX_EDGES: int = 480

    MERMAID_MAX_INTERNAL_EDGES: int = 100

    MERMAID_GRID_COLUMNS: int = 6

    MERMAID_MAX_EXTERNALS: int = 24

    MERMAID_DIRECTION: str = "LR"

    UML_CLASSES_PER_DIAGRAM: int = 6

    MERMAID_MODULE_STYLE: str = "fill:#1e1e1e,stroke:#ff6666,stroke-width:2px,color:#fff"

    MERMAID_CLASS_STYLE: str = "fill:#2d2d2d,stroke:#4ec9b0,stroke-width:2px,color:#fff"

    MERMAID_FUNCTION_STYLE: str = "fill:#333,stroke:#dcdcaa,stroke-width:1px,color:#dcdcaa"

    MERMAID_EXTERNAL_STYLE: str = "fill:#111,stroke:#666,stroke-dasharray:5 5,color:#aaa"

    MERMAID_INTERNAL_EDGE_STYLE: str = "stroke:#88aaff,stroke-width:1px"

    SUPPORTED_EXTENSIONS: Tuple[str, ...] = (
        ".c", ".cpp", ".cc", ".cxx", ".h", ".hpp", ".hxx",
        ".hh", ".h++", ".tcc", ".inl", ".inc", ".i", ".C",
        ".py", ".go", ".rs",
        ".js", ".ts", ".jsx", ".tsx",
        ".java", ".cs",
        ".sh", ".bash", ".zsh",
        ".php", ".dart", ".gd", ".nim",
        ".asm", ".s", ".S",
        ".rb", ".swift", ".kt", ".kts", ".scala", ".sc",
        ".lua", ".ex", ".exs",
    )

    SCAN_MODE: str = "default"

    SCAN_INCLUDE_DIRS: Tuple[str, ...] = ()

    SCAN_EXCLUDE_PATTERNS: Tuple[str, ...] = ()

    KB_TITLE: str = "Polyglot Codebase Knowledge Graph"

    KB_HERO_ENABLED: bool = True

    KB_MERMAID_THEME: str = "dark"

    SITE_ENABLED: bool = True

    SITE_DIR: str = "readmenator-site"

    SITE_VIDEO_ENABLED: bool = True

    SITE_VIDEO_FILENAME: str = "readmenator.mp4"

    SITE_DOCS_ENABLED: bool = True

    SITE_DOCS_SUBDIR: str = "md"

    SITE_MAX_DOCS: int = 60

    SITE_MD_PREVIEW_CHARS: int = 160

    SITE_MD_PREVIEW_MIN_CHARS: int = 24

    SITE_VIDEO_POSTER_FILENAME: str = "readmenator-poster.jpg"

    SITE_VIDEO_POSTER_AT_S: float = 6.0

    SITE_VIDEO_POSTER_QUALITY: int = 3

    SITE_VIDEO_POSTER_TIMEOUT_S: int = 60

    SITE_LLMS_TXT_ENABLED: bool = True

    SITE_LLMS_FULL_ENABLED: bool = True

    SITE_LLMS_FULL_FILENAME: str = "llms-full.txt"

    SITE_LLMS_FULL_MAX_CHARS: int = 2000000

    SITE_REFRESH_ON_REBUILD: bool = True

    SITE_LLMS_TXT_FILENAME: str = "llms.txt"

    SITE_GITHUB_URL: str = "https://github.com/grisuno/ReadMenator"

    SITE_PYPI_URL: str = "https://pypi.org/project/readmenator/"

    SITE_DEPLOYNATOR_URL: str = "https://github.com/grisuno/deploynator"

    GENERATED_FILE_PREFIXES: Tuple[str, ...] = (".refactor_",)

    SKIP_GENERATED_OUTPUTS: bool = True

    SYMBOL_TYPE_PLURALS: Tuple[Tuple[str, str], ...] = (
        ("class", "classes"),
        ("struct", "structs"),
        ("function", "functions"),
        ("method", "methods"),
        ("macro", "macros"),
        ("trait", "traits"),
        ("enum", "enums"),
        ("interface", "interfaces"),
        ("record", "records"),
        ("variable", "variables"),
        ("constant", "constants"),
        ("type_alias", "type_aliases"),
        ("module", "modules"),
        ("protocol", "protocols"),
        ("extension", "extensions"),
    )

    COMMUNITY_MIN_SIZE: int = 2

    COMMUNITY_MAX_SIZE_RATIO: float = 0.25

    GOD_NODE_TOP_N: int = 10

    COMMUNITY_HUB_DAMPING: bool = True

    COMMUNITY_VOTE_EPSILON: float = 1e-9

    COMMUNITY_MERGE_BELOW: int = 3

    COMMUNITY_ALGORITHM: str = "louvain"

    COMMUNITY_RESOLUTION: float = 1.0

    COMMUNITY_MAX_LEVELS: int = 10

    COMMUNITY_MAX_SWEEPS: int = 50

    SURPRISING_CONNECTION_HOP_THRESHOLD: int = 3

    SURPRISING_CONNECTION_TOP_N: int = 5

    SUGGESTED_QUESTIONS_COUNT: int = 5

    CACHE_DIR: str = ".readmenator_cache"

    HTML_TEMPLATE_STYLE: str = "dark"

    SVG_DPI: int = 150

    SVG_MAX_NODES: int = 200

    PROGRESS_ENABLED: bool = True

    PROGRESS_REPORT_BATCH: int = 50

    PROGRESS_BAR_WIDTH: int = 28

    PROGRESS_LINE_WIDTH: int = 100

    PROGRESS_MIN_INTERVAL: float = 0.08

    PROGRESS_ETA_MIN_FRACTION: float = 0.02

    PROGRESS_ETA_SMOOTHING: float = 0.35

    PROGRESS_HEARTBEAT_INTERVAL: float = 1.0

    PROGRESS_SPINNER_FRAMES: Tuple[str, ...] = ("|", "/", "-", "\\")

    PROGRESS_STAGES: Tuple[Tuple[str, float], ...] = (
        ("Scan", 0.30),
        ("Resolve", 0.03),
        ("Analyze", 0.05),
        ("Deep analysis", 0.22),
        ("Outputs", 0.40),
    )

    SECURITY_ENABLED: bool = False

    SECURITY_SEVERITY_THRESHOLD: str = "medium"

    SECURITY_OUTPUT: str = "KNOWLEDGE_BASE.md"

    CPG_ENABLED: bool = True

    CPG_CONTEXT: str = ""

    CPG_EMBED_IN_KNOWLEDGE_BASE: bool = True

    TAINT_ENABLED: bool = True

    TAINT_MAX_DEPTH: int = 10

    TAINT_MAX_PATHS: int = 20

    SARIF_ENABLED: bool = False

    SARIF_OUTPUT: str = "readmenator_audit.sarif"

    HOTSPOTS_ENABLED: bool = True

    HOTSPOT_COMPLEXITY_WEIGHT: float = 0.4

    HOTSPOT_CENTRALITY_WEIGHT: float = 0.6

    CYCLE_DETECTION_ENABLED: bool = True

    CHANGE_IMPACT_MAX_DEPTH: int = 10

    CHANGE_IMPACT_MAX_FILES: int = 50

    RULE_GEN_ENABLED: bool = True

    RULE_GEN_MIN_PATTERN_COUNT: int = 3

    RULE_GEN_OUTPUT_DIR: str = "readmenator-rules"

    LAYER_VIOLATION_ENABLED: bool = True

    LAYER_VIOLATION_STRICT_MODE: bool = False

    PRIVACY_MODE: bool = False

    GITIGNORE_AWARE: bool = True

    CONTEXT_BUDGET: int = 0

    RANKING_ENABLED: bool = True

    RANKING_ALPHA: float = 0.85

    RANKING_MAX_ITER: int = 100

    RANKING_TOLERANCE: float = 1e-6

    RANKING_TOP_N: int = 10

    RANKING_NOISE_PENALTY: float = 0.7

    RANKING_PPR_WEIGHT: float = 0.45

    RANKING_AUTHORITY_WEIGHT: float = 0.20

    RANKING_TEST_WEIGHT: float = 0.15

    RANKING_DOC_WEIGHT: float = 0.10

    RANKING_FRESHNESS_WEIGHT: float = 0.10

    UML_ENABLED: bool = True

    UML_MAX_CLASSES: int = 50

    UML_GENERATED_LANGUAGES: Tuple[str, ...] = (
        "cpp", "java", "csharp", "python", "go", "rust",
        "php", "kotlin", "scala", "swift", "dart", "ruby",
    )

    README_INJECTION_ENABLED: bool = True

    LINTER_ENABLED: bool = True

    LINTER_MAX_LINES: int = 300

    LINTER_CROSS_LAYER_VIOLATIONS: bool = True

    DEAD_CODE_ENABLED: bool = True

    DEAD_CODE_ENTRY_POINTS: Tuple[str, ...] = ("main", "app", "index", "__init__")

    DEAD_CODE_QUARANTINE_DIR: str = ".readmenator_trash"

    CURSORRULES_ENABLED: bool = True

    CURSORRULES_OUTPUT: str = ".cursorrules"

    REFACTORIZER_ENABLED: bool = True

    REFACTORIZER_MIN_LINES: int = 300

    REFACTORIZER_MAX_FILES: int = 10

    REFACTORIZER_SCRIPT_PREFIX: str = ".refactor_"

    AGENT_INJECTION_ENABLED: bool = True

    AGENT_INJECTION_KB_FILENAME: str = "KNOWLEDGE_BASE.md"

    AGENT_OUTPUT_ENABLED: bool = True

    AGENT_OUTPUT_DIR: str = "readmenator-agent"

    AGENT_OUTPUT_MIN_SUBSYSTEM_FILES: int = 2

    AGENT_OUTPUT_MAX_LINES: int = 500

    AGENT_PURPOSE_MAX_CHARS: int = 100

    AGENT_DOC_MAX_CHARS: int = 120

    AGENT_SIGNATURE_MAX_CHARS: int = 120

    AGENT_GOTCHAS_TOP_N: int = 10

    AGENT_GOTCHAS_EXCLUDE_LAYERS: Tuple[str, ...] = ("testing",)

    AGENT_API_PUBLIC_ONLY: bool = True

    AGENT_API_EXCLUDE_LAYERS: Tuple[str, ...] = ("testing",)

    AGENT_CHARS_PER_TOKEN: int = 4

    AGENT_ENTRYPOINT_FILENAMES: Tuple[str, ...] = (
        "__main__.py", "main.py", "cli.py", "app.py", "manage.py",
        "main.c", "main.cpp", "main.cc", "kernel.c", "main.go", "main.rs",
        "lib.rs", "index.js", "index.ts", "server.js", "server.ts",
        "Main.java", "Program.cs", "main.dart", "main.swift", "Main.kt",
    )

    WIKI_ENABLED: bool = True

    WIKI_OUTPUT_DIR: str = "readmenator-wiki"

    WIKI_MAX_FILES_PER_PAGE: int = 20

    WIKI_MAX_SYMBOLS_PER_PAGE: int = 30

    WIKI_MAX_CONNECTIONS: int = 20

    GH_WIKI_ENABLED: bool = True

    GH_WIKI_REMOTE: str = ""

    GH_WIKI_GIT_REMOTE_NAME: str = "origin"

    GH_WIKI_HOME_PAGE: str = "Home"

    GH_WIKI_KB_PAGE: str = "Knowledge-Base"

    GH_WIKI_AGENT_PREFIX: str = "Agent-"

    GH_WIKI_RECIPE_PREFIX: str = "Recipe-"

    GH_WIKI_INCLUDE_KB: bool = True

    GH_WIKI_PERMALINKS: bool = True

    GH_WIKI_STATE_FILE: str = ".readmenator-pages"

    GH_WIKI_DRY_RUN_DIR: str = "readmenator-ghwiki"

    GH_WIKI_TIMEOUT_S: int = 120

    GH_WIKI_COMMIT_MESSAGE: str = "docs(wiki): regenerate from readmenator"

    RELEASES_DIR: str = "readmenator-releases"

    RECEIPTS_SCAN_DIR: str = "release-receipts"

    RECEIPTS_MAX_HISTORICAL: int = 200

    WIKI_LARGE_FILE_KB: int = 256

    DATAFLOW_ENABLED: bool = True

    DATAFLOW_MAX_ISSUES: int = 50

    DIAGRAM_ENABLED: bool = True

    DIAGRAM_FULL_MODE: bool = False

    DIAGRAM_MAX_NODES: int = 60

    DIAGRAM_MAX_EDGES: int = 120

    DIAGRAM_NODE_WIDTH: int = 190

    DIAGRAM_NODE_HEIGHT: int = 64

    DIAGRAM_COLUMN_GAP: int = 90

    DIAGRAM_ROW_GAP: int = 48

    DIAGRAM_CANVAS_WIDTH: int = 1280

    DIAGRAM_CANVAS_HEIGHT: int = 760

    DIAGRAM_PRESET: str = "classic"

    DIAGRAM_THEME: str = "dark"

    DIAGRAM_OUTPUT_DIR: str = "readmenator-maps"

    DIAGRAM_PAGES_DIR: str = "docs"

    DIAGRAM_MAPS_SUBDIR: str = "maps"

    DIAGRAM_VIS_ENABLED: bool = True

    DIAGRAM_VIS_CDN_JS: str = "https://unpkg.com/vis-network@9/standalone/umd/vis-network.min.js"

    DIAGRAM_VIS_CDN_CSS: str = "https://unpkg.com/vis-network@9/styles/vis-network.min.css"

    DIAGRAM_VIS_PHYSICS_ENABLED: bool = True

    DIAGRAM_VIS_STABILIZE_ITERATIONS: int = 250

    DIAGRAM_VIS_GRAVITY: float = -90.0

    DIAGRAM_VIS_CENTRAL_GRAVITY: float = 0.012

    DIAGRAM_VIS_SPRING_LENGTH: float = 120.0

    DIAGRAM_VIS_SPRING_CONSTANT: float = 0.06

    DIAGRAM_VIS_DAMPING: float = 0.55

    DIAGRAM_VIS_AVOID_OVERLAP: float = 0.6

    DIAGRAM_VIS_LABEL_TOP_N: int = 25

    DIAGRAM_MOTION_ENABLED: bool = True

    DIAGRAM_SHARE_WIDTH: int = 1200

    DIAGRAM_SHARE_HEIGHT: int = 630

    DIAGRAM_MAX_VIEWS: int = 5

    DIAGRAM_MAX_LABEL_CHARS: int = 28

    DIAGRAM_MARGIN_X: int = 40

    DIAGRAM_MARGIN_Y: int = 40

    DIAGRAM_MIN_GAP: int = 12

    DIAGRAM_LANE_TOP: int = 90

    DIAGRAM_SEQUENCE_TOP: int = 110

    DIAGRAM_SEQUENCE_MAX_PARTICIPANTS: int = 8

    DIAGRAM_WORKFLOW_FALLBACK_NODES: int = 4

    DIAGRAM_CHAPTER_FOCUS: int = 6

    DIAGRAM_MAP_SYMBOLS_PER_NODE: int = 25

    DIAGRAM_TOOLTIP_DOC_CHARS: int = 160

    DIAGRAM_NEIGHBOR_NAMES: int = 8

    DIAGRAM_PRESETS: Tuple[str, ...] = (
        "classic", "flow", "blueprint", "editorial",
    )

    DIAGRAM_KINDS: Tuple[str, ...] = (
        "architecture", "workflow", "sequence", "dataflow", "lifecycle",
    )

    DIAGRAM_ROLES: Tuple[str, ...] = (
        "frontend", "backend", "database", "cloud",
        "security", "messagebus", "external", "core", "test",
    )

    DIAGRAM_ROLE_COLORS: Tuple[Tuple[str, str], ...] = (
        ("frontend", "#22d3ee"),
        ("backend", "#34d399"),
        ("database", "#a78bfa"),
        ("cloud", "#fbbf24"),
        ("security", "#fb7185"),
        ("messagebus", "#fb923c"),
        ("external", "#94a3b8"),
        ("core", "#38bdf8"),
        ("test", "#64748b"),
    )

    DIAGRAM_COMMUNITY_COLORS: Tuple[str, ...] = (
        "#22d3ee", "#f472b6", "#a3e635", "#fbbf24", "#a78bfa",
        "#fb923c", "#34d399", "#f87171", "#60a5fa", "#e879f9",
    )

    VIDEO_ENABLED: bool = True

    VIDEO_OUTPUT: str = "readmenator.mp4"
    """Reuse the existing video on a rebuild when nothing it shows changed."""
    VIDEO_REUSE_UNCHANGED: bool = True
    """Cache record holding the fingerprint of the last rendered video."""
    VIDEO_STATE_FILENAME: str = "video.json"

    VIDEO_WIDTH: int = 1280

    VIDEO_HEIGHT: int = 720

    VIDEO_FPS: int = 24

    VIDEO_CRF: str = "20"

    VIDEO_ENCODER: str = "auto"

    VIDEO_NVENC_PRESET: str = "p4"

    VIDEO_JOBS: int = 0

    VIDEO_TITLE_S: float = 5.0

    VIDEO_CARD_S: float = 2.2

    VIDEO_LAYER_S: float = 8.0

    VIDEO_GOD_S: float = 8.0

    VIDEO_TREE_S: float = 10.0

    VIDEO_PREVIEW_LINES: int = 24

    VIDEO_TREE_MAX_NODES: int = 0

    VIDEO_TREE_RING_MARGIN: int = 40

    VIDEO_TREE_LABEL_GAP: int = 6

    VIDEO_TREE_CHAR_PX: int = 9

    VIDEO_DNA_MAX_CELL: int = 64

    VIDEO_GRAPH_TRIM_FRACTION: float = 0.05

    VIDEO_GRAPH_SPREAD: float = 2.2

    VIDEO_GRAPH_LOOSE_STRIP: int = 60

    VIDEO_COMM_S: float = 9.0

    VIDEO_GRAPH_S: float = 12.0

    VIDEO_DNA_S: float = 10.0

    VIDEO_OUTRO_S: float = 7.0

    VIDEO_MAX_GRAPH_NODES: int = 0

    VIDEO_MAX_LABEL_CHARS: int = 28

    VIDEO_MUSIC_PATH: str = ""

    CONCEPT_ENABLED: bool = True

    CONCEPT_MIN_FILES: int = 2

    CONCEPT_MAX_CONCEPTS: int = 50

    CONCEPT_MAX_RELATIONS: int = 100

    CONCEPT_MIN_TOKEN_LEN: int = 3

    CONCEPT_MAX_FILES_PER_CONCEPT: int = 50

    CONCEPT_DIALECTIC_MAX: int = 10

    CONCEPT_STOPWORDS: Tuple[str, ...] = (
        "the", "and", "for", "with", "from", "that", "this",
        "with", "into", "your", "you", "are", "was", "were",
        "has", "have", "had", "will", "would", "could", "should",
        "py", "c", "h", "js", "ts", "src", "lib", "test", "tests",
        "init", "main", "utils", "util", "core", "base", "impl",
    )

    FORCEGRAPH_ENABLED: bool = True

    FORCEGRAPH_MODE: str = "2d"

    FORCEGRAPH_OUTPUT: str = "graph-force.html"

    FORCEGRAPH_CDN_JS_2D: str = "https://cdn.jsdelivr.net/npm/force-graph@1/dist/force-graph.min.js"

    FORCEGRAPH_CDN_JS_3D: str = "https://cdn.jsdelivr.net/npm/3d-force-graph@1.77.0/dist/3d-force-graph.min.js"

    FORCEGRAPH_VENDOR_SUBDIR: str = "vendor"

    FORCEGRAPH_VENDOR_JS_2D: str = "force-graph.min.js"

    FORCEGRAPH_BG: str = "#0d0f14"

    FORCEGRAPH_CHARGE: int = -300

    FORCEGRAPH_LINK_DISTANCE: int = 120

    FORCEGRAPH_LINK_STRENGTH: float = 0.3

    FORCEGRAPH_NODE_REL_SIZE: int = 4

    FORCEGRAPH_HULLS_ENABLED: bool = True

    FORCEGRAPH_HULL_FILL_ALPHA: float = 0.07

    FORCEGRAPH_HULL_STROKE_ALPHA: float = 0.5

    FORCEGRAPH_HULL_PAD: int = 18

    FORCEGRAPH_PARTICLES_ON_HIGHLIGHT: int = 4

    FORCEGRAPH_DIM_NODE: str = "rgba(80,85,110,.4)"

    FORCEGRAPH_DIM_LINK: str = "rgba(255,255,255,.04)"

    FORCEGRAPH_NODE_COLORS: Tuple[Tuple[str, str], ...] = (
        ("file", "#4f8ef7"),
        ("community", "#7c5aef"),
        ("layer", "#4fef8e"),
        ("external", "#efb84f"),
        ("security", "#ef5a5a"),
        ("hotspot", "#ef8e4f"),
    )

    FORCEGRAPH_EDGE_COLORS: Tuple[Tuple[str, str], ...] = (
        ("imports", "rgba(79,142,247,.45)"),
        ("resolved_imports", "rgba(79,239,142,.35)"),
        ("calls", "rgba(239,184,79,.4)"),
        ("inherits", "rgba(124,90,239,.45)"),
        ("external", "rgba(255,255,255,.15)"),
        ("member_of", "rgba(167,139,250,.22)"),
        ("layered_as", "rgba(52,211,153,.16)"),
    )

    FORCEGRAPH_FAMILY_SAT_BASE: int = 55

    FORCEGRAPH_FAMILY_SAT_SPAN: int = 12

    FORCEGRAPH_FAMILY_LIGHT_BASE: int = 58

    FORCEGRAPH_FAMILY_LIGHT_SPAN: int = 10

    ANALYTICS_ENABLED: bool = True

    SCANTEXT_ENABLED: bool = True

    SCANTEXT_MAX_SYMBOLS: int = 80

    SCANTEXT_MAX_IMPORTS: int = 80

    SCANTEXT_SNIPPET_CHARS: int = 4000

    YARALITE_ENABLED: bool = True

    YARALITE_RULES_FILE: str = "readmenator-rules/yara_rules.yar"

    YARALITE_MAX_HITS_PER_ID: int = 50

    PROVENANCE_ENABLED: bool = True

    EXCLUSIONS_ENABLED: bool = True

    EXCLUSIONS_FILE: str = "readmenator-rules/exclusions.yaml"

    EXPLORER_ENABLED: bool = True

    EXPLORER_HOST: str = "127.0.0.1"

    EXPLORER_PORT: int = 8421

    EMBED_ENABLED: bool = True

    EMBED_MODEL: str = "all-MiniLM-L6-v2"

    EMBED_BATCH_SIZE: int = 32

    EMBED_MIN_CLUSTER_SIZE: int = 3

    EMBED_MAX_NEIGHBORS: int = 10

    GRAPHRAG_ENABLED: bool = True

    GRAPHRAG_OUTPUT_DIR: str = "readmenator-graphrag"

    GRAPHRAG_INCLUDE_SYMBOLS: bool = True

    GRAPHRAG_INCLUDE_CONCEPTS: bool = True

    GRAPHRAG_INCLUDE_EXTERNALS: bool = True

    GRAPHRAG_TEXT_UNIT_MAX_LINES: int = 40

    GRAPHRAG_TEXT_UNIT_MAX_CHARS: int = 1600

    GRAPHRAG_DESCRIPTION_MAX_CHARS: int = 240

    GRAPHRAG_MIN_TOKEN_LEN: int = 2

    GRAPHRAG_BM25_K1: float = 1.2

    GRAPHRAG_BM25_B: float = 0.75

    GRAPHRAG_PPR_ALPHA: float = 0.5

    GRAPHRAG_PPR_MAX_ITER: int = 50

    GRAPHRAG_PPR_TOLERANCE: float = 1e-6

    GRAPHRAG_SEED_TOP_K: int = 8

    GRAPHRAG_LOCAL_TOP_ENTITIES: int = 15

    GRAPHRAG_LOCAL_TOP_RELATIONS: int = 20

    GRAPHRAG_LOCAL_TOP_TEXT_UNITS: int = 6

    GRAPHRAG_LOCAL_TOP_REPORTS: int = 3

    GRAPHRAG_GLOBAL_TOP_REPORTS: int = 6

    GRAPHRAG_REPORT_MAX_FINDINGS: int = 8

    GRAPHRAG_REPORT_KEY_ENTITIES: int = 8

    GRAPHRAG_REPORT_KEY_RELATIONS: int = 8

    GRAPHRAG_CONTEXT_BUDGET_TOKENS: int = 4000

    GRAPHRAG_RATING_CENTRALITY_WEIGHT: float = 7.0

    GRAPHRAG_RATING_RISK_WEIGHT: float = 3.0

    GRAPHRAG_RATING_RISK_CAP: float = 10.0

    GRAPHRAG_SEVERITY_WEIGHTS: Tuple[Tuple[str, float], ...] = (
        ("critical", 4.0),
        ("high", 2.0),
        ("medium", 1.0),
        ("low", 0.25),
        ("info", 0.1),
    )

    GRAPHRAG_GLOBAL_HINTS: Tuple[str, ...] = (
        "architecture", "overview", "overall", "themes", "theme",
        "structure", "design", "summary", "summarize", "landscape",
        "communities", "subsystems", "modules", "big", "picture",
        "main", "risks", "everything", "whole", "project",
    )

    GRAPHRAG_STOPWORDS: Tuple[str, ...] = (
        "the", "and", "for", "with", "from", "that", "this", "what",
        "how", "does", "where", "which", "who", "why", "when", "are",
        "is", "of", "to", "in", "on", "a", "an", "it", "be", "do",
        "can", "should", "i", "me", "my", "we", "our", "you", "your",
        "use", "used", "uses", "using", "about", "into", "there",
    )

    FORCEGRAPH_LABEL_TOP_N: int = 30

    FORCEGRAPH_LABEL_ZOOM: float = 1.6

    FORCEGRAPH_LABEL_MAX_CHARS: int = 28

    FORCEGRAPH_SYMBOLS_PER_NODE: int = 40

    FORCEGRAPH_DOC_MAX_CHARS: int = 280

    FORCEGRAPH_SIGNATURE_MAX_CHARS: int = 90

    FORCEGRAPH_CLUSTER_STRENGTH: float = 0.6

    FORCEGRAPH_COLLIDE_PADDING: int = 4

    FORCEGRAPH_DAG_LEVEL_DISTANCE: int = 60

    FORCEGRAPH_FLY_MS: int = 700

    FORCEGRAPH_FLY_ZOOM: float = 3.0

    FORCEGRAPH_SEARCH_RESULTS: int = 8

    VIDEO_BUNDLE_S: float = 11.0

    VIDEO_FA2_ITERATIONS: int = 300

    VIDEO_FA2_SNAPSHOTS: int = 60

    VIDEO_FA2_SCALING: float = 2.0

    VIDEO_FA2_GRAVITY: float = 1.0

    VIDEO_FA2_LINLOG: bool = True

    VIDEO_BUNDLE_BETA: float = 0.85

    VIDEO_BUNDLE_SAMPLES: int = 24

    VIDEO_SURFERS: int = 48

    VIDEO_RANK_LABELS: int = 8

    VIDEO_ORBIT_S: float = 16.0

    VIDEO_SPHERE_S: float = 13.0

    VIDEO_INVITE_S: float = 7.0

    VIDEO_ORBIT_FA2_ITERATIONS: int = 220

    VIDEO_ORBIT_TOUR_STOPS: int = 4

    VIDEO_ORBIT_TURNS: float = 0.85

    VIDEO_ORBIT_PITCH_DEG: float = 18.0

    VIDEO_ORBIT_PERSPECTIVE: float = 3.2

    VIDEO_ORBIT_ZOOM: float = 1.5

    VIDEO_ORBIT_DEPTH_FADE: float = 0.6

    VIDEO_ORBIT_LABELS: int = 6

    VIDEO_SPHERE_TURNS: float = 0.6

    VIDEO_SPHERE_SAMPLES: int = 18

    VIDEO_TIERS_S: float = 12.0

    VIDEO_FLOW_S: float = 16.0

    VIDEO_FLOW_VIEW_WIDTH: int = 1100

    VIDEO_TRANSITION_S: float = 0.45

    VIDEO_TRANSITION_GLITCH: float = 0.35

    VIDEO_KINETIC_REVEAL_S: float = 0.8

    VIDEO_MOTION_BLUR_SAMPLES: int = 3

    VIDEO_MOTION_BLUR_SHUTTER: float = 0.5

    VIDEO_MOTION_BLUR_ACTS: Tuple[str, ...] = ("orbit", "sphere", "growth", "invite")

    VIDEO_GROWTH_S: float = 20.0

    VIDEO_HISTORY_ENABLED: bool = True

    VIDEO_HISTORY_MAX_SNAPSHOTS: int = 50

    VIDEO_HISTORY_MAX_FILES: int = 500

    VIDEO_HISTORY_TIMEOUT_S: int = 30
    """Cache record of parsed historical file versions (empty = no cache)."""
    VIDEO_HISTORY_CACHE_FILENAME: str = "history.json"

    VIDEO_GROWTH_BIRTH_S: float = 0.9

    VIDEO_GROWTH_PULSES: int = 4

    VIDEO_GROWTH_GHOST: float = 0.14

    VIDEO_GROWTH_GROW_FRACTION: float = 0.72

    VIDEO_GROWTH_FOLD_FRACTION: float = 0.92

    VIDEO_AUDIO_ENABLED: bool = True

    VIDEO_AUDIO_SAMPLE_RATE: int = 32000

    VIDEO_AUDIO_BITRATE: str = "160k"

    VIDEO_AUDIO_BPM: float = 100.0

    VIDEO_AUDIO_SEED: int = 7

    VIDEO_AUDIO_ROOT_HZ: float = 55.0

    VIDEO_AUDIO_PROGRESSION: Tuple[Tuple[int, str], ...] = (
        (0, "minor"), (-4, "major"), (3, "major"), (-2, "major"),
    )

    VIDEO_AUDIO_MASTER_GAIN: float = 0.8

    VIDEO_AUDIO_STEM_GAINS: Tuple[Tuple[str, float], ...] = (
        ("pad", 0.22), ("bass", 0.30), ("drums", 0.34), ("arp", 0.20),
    )

    VIDEO_AUDIO_STEM_THRESHOLDS: Tuple[Tuple[str, float], ...] = (
        ("pad", -1.0), ("bass", 0.2), ("drums", 0.45), ("arp", 0.6),
    )

    VIDEO_AUDIO_STEM_RAMP: float = 0.25

    VIDEO_AUDIO_DEFAULT_LEVEL: float = 1.0

    VIDEO_AUDIO_SCENE_LEVELS: Tuple[Tuple[str, float], ...] = (
        ("hook", 0.3), ("title", 0.45), ("card", 0.1), ("layers", 0.7), ("gods", 0.7),
        ("invite", 0.7), ("outro", 0.45),
    )

    VIDEO_AUDIO_CONTINUE_KINDS: Tuple[str, ...] = ("card",)

    VIDEO_AUDIO_CROSSFADE_S: float = 0.4

    VIDEO_AUDIO_FADE_IN_S: float = 0.8

    VIDEO_AUDIO_FADE_OUT_S: float = 2.5

    VIDEO_AUDIO_STEREO_DELAY_MS: float = 11.0

    VIDEO_AUDIO_IMPACT_S: float = 1.1

    VIDEO_AUDIO_IMPACT_GAIN: float = 0.5

    VIDEO_AUDIO_RISER_S: float = 1.4

    VIDEO_AUDIO_RISER_GAIN: float = 0.22

    VIDEO_AUDIO_PING_S: float = 0.6

    VIDEO_AUDIO_PING_GAIN: float = 0.2

    VIDEO_AUDIO_PING_SCALE: Tuple[int, ...] = (0, 3, 5, 7, 10)

    VIDEO_HOOK_S: float = 4.0

    VIDEO_HOOK_LEAD: float = 0.08

    VIDEO_HOOK_SPAN: float = 0.8

    VIDEO_HOOK_GLITCH_S: float = 0.2

    VIDEO_BEAT_BLOOM: float = 0.4

    VIDEO_BEAT_DECAY: float = 5.0

    VIDEO_IMPACT_VISUAL_S: float = 0.4

    VIDEO_IMPACT_ZOOM: float = 0.035

    VIDEO_IMPACT_FLASH: float = 0.12

    VIDEO_STARS: int = 260

    VIDEO_GLOW_ENABLED: bool = True

    VIDEO_GLOW_SPREAD: float = 2.6

    VIDEO_GLOW_BLUR: float = 6.0

    VIDEO_GLOW_GAIN: float = 0.8

    VIDEO_NEBULA_ALPHA: float = 0.13

    VIDEO_NEBULA_RADIUS: float = 0.34

    VIDEO_LEAD_IN_KINDS: Tuple[str, ...] = ("card", "hook")

    VIDEO_CHAPTERS_ENABLED: bool = True

    VIDEO_CHAPTER_TITLES: Tuple[Tuple[str, str], ...] = (
        ("title", "Overview"), ("layers", "Layers"), ("gods", "God Nodes"),
        ("tree", "The Blast Radius"), ("communities", "Communities"),
        ("graph", "Emergence"), ("orbit", "Orbit"), ("bundle", "The Wiring"),
        ("sphere", "The Sphere"), ("dna", "Code DNA"), ("tiers", "The Tiers"),
        ("flow", "Execution"), ("growth", "The Organism"),
        ("invite", "Explore"), ("outro", "Telemetry"),
    )

    BUNDLEGRAPH_ENABLED: bool = True

    BUNDLEGRAPH_GLOW_ENABLED: bool = True

    BUNDLEGRAPH_GLOW_SPREAD: float = 3.8

    BUNDLEGRAPH_GLOW_ALPHA: float = 0.55

    BUNDLEGRAPH_GLOW_CURVES: int = 300

    BUNDLEGRAPH_HALO_ALPHA: float = 0.22

    BUNDLEGRAPH_STARS: int = 500

    BUNDLEGRAPH_AMBIENT_PARTICLES: int = 160

    BUNDLEGRAPH_OUTPUT: str = "graph-bundle.html"

    BUNDLEGRAPH_MODE: str = "2d"

    BUNDLEGRAPH_BETA: float = 0.85

    BUNDLEGRAPH_SAMPLES: int = 20

    BUNDLEGRAPH_INNER_RATIO: float = 0.55

    BUNDLEGRAPH_GROUP_GAP: float = 0.04

    BUNDLEGRAPH_EDGE_ALPHA: float = 0.30

    BUNDLEGRAPH_DIM_ALPHA: float = 0.035

    BUNDLEGRAPH_LABEL_ALL_MAX: int = 140

    BUNDLEGRAPH_LABEL_TOP_N: int = 24

    BUNDLEGRAPH_LABEL_MAX_CHARS: int = 26

    BUNDLEGRAPH_NODE_MIN_PX: float = 2.0

    BUNDLEGRAPH_NODE_MAX_PX: float = 7.0

    BUNDLEGRAPH_HIT_PX: float = 9.0

    BUNDLEGRAPH_ROTATE_SPEED: float = 0.12

    BUNDLEGRAPH_PERSPECTIVE: float = 3.0

    BUNDLEGRAPH_DEPTH_FADE: float = 0.7

    BUNDLEGRAPH_PARTICLES: int = 3

    BUNDLEGRAPH_REVEAL_MS: int = 1400

    BUNDLEGRAPH_FLOW_TOP_N: int = 8

    BUNDLEGRAPH_LIST_MAX: int = 40

    BUNDLEGRAPH_THUMB_EDGES: int = 200

    BUNDLEGRAPH_THUMB_SAMPLES: int = 8

    BUNDLEGRAPH_ORDER_OPTIMIZE: bool = True

    BUNDLEGRAPH_ORDER_SWEEPS: int = 6

    BUNDLEGRAPH_ORDER_PASSES: int = 8

    BUNDLEGRAPH_SPHERE_REFINE_SWEEPS: int = 4

    BUNDLEGRAPH_FOCUS_PULSE_MS: int = 900

    BUNDLEGRAPH_RING_DASH: bool = True

    FORCEGRAPH_THUMB_WIDTH: int = 320

    FORCEGRAPH_THUMB_HEIGHT: int = 150

    FORCEGRAPH_THUMB_ITERATIONS: int = 150

    FORCEGRAPH_SEED_LAYOUT: bool = True

    FORCEGRAPH_SEED_ITERATIONS: int = 220

    FORCEGRAPH_SEED_GRAVITY: float = 1.0

    FORCEGRAPH_SEED_MAX_NODES: int = 3000

    FORCEGRAPH_SEED_VELOCITY_DECAY: float = 0.55

    FORCEGRAPH_LAYER_COLORS: Tuple[Tuple[str, str], ...] = (
        ("presentation", "#22d3ee"),
        ("business_logic", "#34d399"),
        ("data_access", "#a78bfa"),
        ("infrastructure", "#fbbf24"),
        ("utility", "#94a3b8"),
        ("testing", "#fb923c"),
        ("unknown", "#64748b"),
    )

    FORCEGRAPH_HIT_PADDING_PX: float = 3.0

    FORCEGRAPH_MIN_HIT_PX: float = 7.0

    FORCEGRAPH_EDGE_HIT_PX: float = 5.0

    FORCEGRAPH_DRAG_THRESHOLD_PX: float = 4.0

    FORCEGRAPH_CURVE_STEP: float = 0.18

    FORCEGRAPH_CURVE_SAMPLES: int = 16

    FORCEGRAPH_ARROW_LENGTH: float = 4.0

    FORCEGRAPH_ARROW_ZOOM: float = 2.2

    FORCEGRAPH_COOLDOWN_TICKS: int = 400

    FORCEGRAPH_COOLDOWN_TICKS_REDUCED: int = 60

    FORCEGRAPH_COLLIDE_MAX_NODES: int = 1500

    FORCEGRAPH_LABEL_HIGHLIGHT_MAX: int = 60

    FORCEGRAPH_DOC_LINES_PX: float = 9.0

    FORCEGRAPH_TIP_DOC_CHARS: int = 200

    FORCEGRAPH_HUB_TOP_N: int = 10

    FORCEGRAPH_FIT_PADDING_PX: int = 48

    FORCEGRAPH_FIT_MAX_ZOOM: float = 2.5

    FORCEGRAPH_FIT_LEGEND_MIN_WIDTH: int = 700

    FORCEGRAPH_3D_LINK_OPACITY: float = 0.5

    FORCEGRAPH_3D_LINK_WIDTH_HIGHLIGHT: float = 0.7

    FORCEGRAPH_3D_LINK_WIDTH_ACTIVE: float = 1.4

    FORCEGRAPH_3D_PARTICLE_WIDTH: float = 1.3

    FORCEGRAPH_3D_DEPTH_FADE: float = 0.3

    FORCEGRAPH_3D_MIN_GLYPH_PX: float = 2.5

    FORCEGRAPH_3D_LABEL_PX: float = 9.0

    FORCEGRAPH_3D_ORBIT_SPEED: float = 0.6

    FORCEGRAPH_CINEMA_ENABLED: bool = True

    FORCEGRAPH_CINEMA_DEFAULT: bool = True

    FORCEGRAPH_GLOW_ENABLED: bool = True

    FORCEGRAPH_GLOW_SPREAD: float = 4.2

    FORCEGRAPH_GLOW_ALPHA: float = 0.55

    FORCEGRAPH_GLOW_MAX_NODES: int = 2500

    FORCEGRAPH_AMBIENT_EDGES: int = 80

    FORCEGRAPH_CINEMA_BLOOM_CDN_JS: str = (
        "https://cdn.jsdelivr.net/npm/three@0.174.0/examples/jsm/postprocessing/UnrealBloomPass.js/+esm"
    )

    FORCEGRAPH_CINEMA_BLOOM_STRENGTH: float = 0.8

    FORCEGRAPH_CINEMA_BLOOM_RADIUS: float = 0.7

    FORCEGRAPH_CINEMA_BLOOM_THRESHOLD: float = 0.2

    FORCEGRAPH_CINEMA_STARS: int = 600

    FORCEGRAPH_CINEMA_STAR_COLOR: str = "#e2e8f0"

    FORCEGRAPH_CINEMA_NODE_OPACITY: float = 0.95

    FORCEGRAPH_CINEMA_NODE_RESOLUTION: int = 12

    FORCEGRAPH_CINEMA_LINK_OPACITY: float = 0.12

    FORCEGRAPH_INTRO_MS: int = 1600

    FORCEGRAPH_INTRO_FADE_MS: int = 320

    FORCEGRAPH_INTRO_REFRESH_MS: int = 150

    FORCEGRAPH_PULSE_MS: int = 900

    FORCEGRAPH_PULSE_PX: int = 90

    FORCEGRAPH_WAVE_MS: int = 360

    FORCEGRAPH_WAVE_HOP_MS: int = 140

    FORCEGRAPH_WAVE_GAIN: float = 0.45

    FORCEGRAPH_TOUR_ENABLED: bool = True

    FORCEGRAPH_TOUR_STEP_MS: int = 6000

    FORCEGRAPH_TOUR_FLY_MS: int = 1800

    FORCEGRAPH_TOUR_COMMUNITIES: int = 3

    FORCEGRAPH_TOUR_PATH_CANDIDATES: int = 24

    FORCEGRAPH_TOUR_ORBIT_SPEED: float = 1.2

    FORCEGRAPH_TOUR_CHIPS: bool = True

    FORCEGRAPH_LAYOUT_MORPH_MS: int = 650

    FORCEGRAPH_MINIMAP_ENABLED: bool = True

    FORCEGRAPH_MINIMAP_WIDTH: int = 160

    FORCEGRAPH_MINIMAP_HEIGHT: int = 110

    FORCEGRAPH_MINIMAP_PAD: int = 6

    FORCEGRAPH_MINIMAP_MAX_NODES: int = 4000

    FORCEGRAPH_PARTICLE_SPEED: float = 0.006

    FORCEGRAPH_PARTICLE_SPEED_WEIGHT: float = 0.004

    FORCEGRAPH_3D_FLY_DISTANCE: int = 320

    MEMORY_ENABLED: bool = True

    MEMORY_FILENAME: str = "MEMORY.md"

    MEMORY_NOTE_MAX_CHARS: int = 500

    MEMORY_NOTE_KINDS: Tuple[str, ...] = (
        "business", "decision", "rule", "workflow", "style", "deliverable", "gotcha", "todo", "note",
    )

    MEMORY_RULE_SOURCES: Tuple[str, ...] = (
        "AGENTS.md", "CLAUDE.md", "GEMINI.md", "CONVENTIONS.md", "CONTRIBUTING.md",
        "RULES.md", "PROJECT_RULES.md", ".cursorrules", ".windsurfrules",
        ".github/copilot-instructions.md", "SECURITY.md", "STYLEGUIDE.md", "docs/CONTRIBUTING.md",
    )

    MEMORY_CONSTRAINT_KEYWORDS: Tuple[str, ...] = (
        "rule", "constraint", "principle", "security", "must", "never", "forbidden",
        "restriction", "policy", "boy scout", "invariant", "dry", "solid",
    )

    MEMORY_STYLE_KEYWORDS: Tuple[str, ...] = (
        "style", "convention", "naming", "format", "lint", "code quality", "structured output",
    )

    MEMORY_DELIVERABLE_KEYWORDS: Tuple[str, ...] = (
        "definition of done", "done", "checklist", "deliverable", "testing", "test", "review",
        "pull request", "release", "acceptance",
    )

    MEMORY_HEADING_EXCLUDE: Tuple[str, ...] = ("contract", "project structure", "knowledge base")

    MEMORY_MAX_RULES_PER_FILE: int = 40

    MEMORY_MAX_RULES_PER_CATEGORY: int = 60

    MEMORY_MIN_RULE_CHARS: int = 12

    MEMORY_MAX_COMMANDS: int = 12

    MEMORY_VOCABULARY_TOP_N: int = 15

    MEMORY_SUBSYSTEMS_TOP_N: int = 8

    MEMORY_STYLE_LANGUAGES: int = 4

    MEMORY_RISKS_TOP_N: int = 5

    SKILLS_ENABLED: bool = True

    SKILLS_TARGET_DIR: str = ".claude/skills"

    SKILLS_INSTALL_ON_RUN: bool = True

    MEMORY_VOCABULARY_STOPWORDS: Tuple[str, ...] = (
        "returns", "return", "when", "empty", "none", "true", "false", "given", "value",
        "values", "args", "raises", "list", "dict", "string", "str", "int", "each", "every",
        "into", "used", "uses", "only", "also", "must", "never", "then", "than", "contract",
    )

    GRAPHRAG_LOCAL_SECTION_SHARES: Tuple[float, ...] = (0.35, 0.15, 0.2, 0.3)

    GRAPHRAG_GLOBAL_SECTION_SHARES: Tuple[float, ...] = (0.3, 0.7)

    SYMINDEX_MAX_CALL_SITES: int = 2000

    SYMINDEX_BUILTINS: Tuple[str, ...] = (
        "print", "len", "range", "str", "int", "float", "bool", "list",
        "dict", "set", "tuple", "open", "super", "self", "cls", "isinstance",
        "issubclass", "hasattr", "getattr", "setattr", "enumerate", "zip",
        "map", "filter", "sorted", "reversed", "min", "max", "sum", "abs",
        "round", "repr", "type", "id", "hash", "iter", "next", "all", "any",
        "exit", "quit", "input", "format", "vars", "dir", "globals", "locals",
        "callable", "ord", "chr", "hex", "oct", "bin", "pow", "divmod",
        "console", "require", "module", "exports", "window", "document",
        "parseInt", "parseFloat", "isNaN", "setTimeout", "setInterval",
        "fetch", "assert", "expect", "describe", "it", "test",
    )

    LINTER_UNRESOLVED_CALLS: bool = True

    SYMINDEX_RECEIVER_WINDOW: int = 160

    COMPONENTS_ENABLED: bool = True

    COMPONENTS_OUTPUT_DIR: str = "readmenator-diagrams"

    COMPONENTS_MAX_KEY_ENTITIES: int = 8

    COMPONENTS_MAX_KEY_EDGES: int = 8

    COMPONENTS_MAX_ALL_EDGES: int = 50

    COMPONENTS_EXPAND_MIN_FILES: int = 6

    COMPONENTS_DEPTH_CAP: int = 3

    COMPONENTS_NODE_SYMBOLS: int = 3

    OLLAMA_ENABLED: bool = False

    OLLAMA_HOST: str = "http://localhost:11434"

    OLLAMA_MODEL: str = "deepseek-r1:1.5b"

    OLLAMA_TIMEOUT_S: int = 120

    OLLAMA_MAX_PROMPT_CHARS: int = 2000

    OLLAMA_MAX_CHARS: int = 600

    SOURCEVIEW_ENABLED: bool = True

    SOURCEVIEW_MAX_FILES: int = 2500

    SOURCEVIEW_MAX_CHARS_PER_FILE: int = 60000

    SOURCEVIEW_MAX_LINES_PER_FILE: int = 2000

    SOURCEVIEW_MAX_TOTAL_CHARS: int = 20000000

    SOURCEVIEW_CHUNK_LINES: int = 300

    SOURCEVIEW_CONTEXT_LINES: int = 3

    APIDOCS_ENABLED: bool = True

    APIDOCS_OUTPUT_DIR: str = "readmenator-apidocs"

    APIDOCS_MODULES_SUBDIR: str = "modules"

    APIDOCS_INCLUDE_PRIVATE: bool = False

    APIDOCS_INCLUDE_TESTS: bool = False

    APIDOCS_TEST_PATH_TOKENS: Tuple[str, ...] = (
        "test", "tests", "spec", "specs", "__tests__", "testing", "conftest",
    )

    APIDOCS_SKIP_SUFFIXES: Tuple[str, ...] = (".min.js", ".min.mjs", ".bundle.js", ".min.css")

    APIDOCS_EXCLUDE_DIRS: Tuple[str, ...] = (
        "vendor", "_vendor", "third_party", "thirdparty", "external", "node_modules",
    )

    APIDOCS_MAX_ENTITIES: int = 20000

    APIDOCS_DOC_LOOKBACK_LINES: int = 80

    APIDOCS_BRACE_SCAN_LINES: int = 12

    APIDOCS_MAX_CALL_REFS: int = 12

    APIDOCS_CALLGRAPH_MAX_EDGES: int = 24

    APIDOCS_SUMMARY_MAX_CHARS: int = 160

    APIDOCS_HTML_ENABLED: bool = True

    APIDOCS_HTML_FILENAME: str = "index.html"

    APIDOCS_JSON_FILENAME: str = "api.json"

    APIDOCS_JSON_MONOLITH: bool = False

    APIDOCS_JSONL_DIR: str = "api"

    APIDOCS_JSONL_MODULES_SUBDIR: str = "modules"

    APIDOCS_JSONL_INDEX: str = "index.json"

    APIDOCS_JSONL_WARNINGS: str = "warnings.jsonl"

    APIDOCS_ARCHITECTURE_FILENAME: str = "architecture.md"

    APIDOCS_SCHEMA_VERSION: int = 1

    APIDOCS_MERMAID_CDN_JS: str = "https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"

    APIDOCS_COVERAGE_FAIL_UNDER: float = 0.0

    APIDOCS_MAX_WARNINGS_LISTED: int = 500

    PAYLOAD_COMPRESSION_ENABLED: bool = True

    PAYLOAD_COMPRESSION_MIN_BYTES: int = 262144

    PAYLOAD_COMPRESSION_LEVEL: int = 9

    FOLDER_README_ENABLED: bool = True

    FOLDER_README_FILENAME: str = "README.md"

    FOLDER_README_MARKER: str = "<!-- readmenator:folder-readme -->"

    ARCH_DIAGRAM_ENABLED: bool = True

    ARCH_DIAGRAM_INCLUDE_TESTS: bool = False

    ARCH_DIAGRAM_MAX_COMPONENTS: int = 40

    ARCH_DIAGRAM_LABEL_CHARS: int = 36

    FLOW_ENABLED: bool = True

    FLOW_MAX_ENTRYPOINTS: int = 3

    FLOW_MIN_ENTRY_SCORE: int = 3

    FLOW_SOURCE_MIN_CALLS: int = 3

    FLOW_MAX_DEPTH: int = 4

    FLOW_MAX_STEPS: int = 40

    FLOW_LABEL_CHARS: int = 48

    FLOW_SEQUENCE_MAX_MESSAGES: int = 30

    FLOW_CFG_MAX_NODES: int = 160

    FLOW_SWITCH_MIN_CASES: int = 3

    FLOW_NODE_MAX_CHARS: int = 38

    FLOW_NODE_MAX_LINES: int = 3

    FLOW_MAX_PER_ROW: int = 5

    ARCH_DIAGRAM_MAX_PER_ROW: int = 4

    ARCH_DIAGRAM_PANEL_FILES: int = 40

    FLOWS_OUTPUT: str = "flows.html"

    PROJECT_NAME: str = ""

    PROJECT_AUTHOR: str = ""

    PROJECT_DESCRIPTION: str = ""

    PROJECT_GITHUB_URL: str = ""

    PROJECT_PAGES_URL: str = ""

    PROJECT_HOME_URL: str = ""

    PROJECT_LOGO_URL: str = ""

    PROJECT_ACCENT: str = "#22d3ee"

    PROJECT_ACCENT2: str = "#f472b6"

    MSG_README_HEADING: str = ""

    MSG_README_INTRO: str = ""

    MSG_README_AGENTS_LINE: str = ""

    MSG_README_DEVELOPERS_LINE: str = ""

    MSG_README_REGEN_COMMAND: str = ""

    MSG_AGENT_HEADING: str = ""

    MSG_AGENT_INTRO: str = ""

    MSG_AGENT_EXTRA: str = ""

    MSG_FOLDER_NOTICE: str = ""

    PROJECT_CONFIG_FILENAME: str = "readmenator.toml"

    PROJECT_CONFIG_ENABLED: bool = True

    VIEWER_CONFIG_FILENAME: str = "config.json"

    MEMORY_SEM_MAX_TERMS: int = 5

    MEMORY_SEM_MAX_CHARS: int = 200

    MEMORY_SEM_WEIGHT: float = 0.8

    MEMORY_STATE_FILENAME: str = "MEMORY_STATE.json"

    MEMORY_RECALL_TOP_K: int = 5

    HEBBIAN_MAX_PAIRS: int = 4000

    HEBBIAN_MAX_PAIR_WEIGHT: int = 100

    HEBBIAN_BOOST: float = 2.0

    HEBBIAN_SATURATION: float = 4.0

    HEBBIAN_FIRE_CAP: int = 1000

    FORCEGRAPH_THUMB_MAX_NODES: int = 120

    FORCEGRAPH_THUMB_MAX_EDGES: int = 180

    BUNDLEGRAPH_THUMB_NODES: int = 120

    COMPONENTS_THUMB_MAX_RELATIONS: int = 60

    DOC_BRANCH_ENABLED: bool = True

    DOC_BRANCH_NAME: str = "docs"

    DOC_BRANCH_TIMEOUT_S: int = 120

    DOC_BRANCH_COMMIT_MESSAGE: str = "readmenator: publish documentation site"

    """Commit the documentation to DOC_BRANCH_NAME on every rebuild of a git checkout."""
    DOC_BRANCH_ON_REBUILD: bool = True

    """On rebuild, push the branch once it exists on the remote (the first push is explicit)."""
    DOC_BRANCH_AUTO_PUSH: bool = True

    """Stop tracking generated documentation in the code branch (files stay on disk)."""
    DOC_BRANCH_MIGRATE: bool = True

    """Output folders published beside the site: (Config field, folder in the branch)."""
    DOC_BRANCH_FOLDERS: Tuple[Tuple[str, str], ...] = (
        ("APIDOCS_OUTPUT_DIR", "apidocs"),
        ("COMPONENTS_OUTPUT_DIR", "diagrams"),
        ("GRAPHRAG_OUTPUT_DIR", "graphrag"),
    )

    """Config fields naming the outputs that leave the code branch on migration."""
    DOC_BRANCH_MOVED_OUTPUTS: Tuple[str, ...] = (
        "APIDOCS_OUTPUT_DIR", "COMPONENTS_OUTPUT_DIR", "GRAPHRAG_OUTPUT_DIR",
        "DIAGRAM_OUTPUT_DIR", "SITE_DIR", "CACHE_DIR", "DOC_DRY_RUN_DIR",
        "GH_WIKI_DRY_RUN_DIR", "VIDEO_OUTPUT", "SITE_VIDEO_POSTER_FILENAME",
    )

    GITIGNORE_FILENAME: str = ".gitignore"

    DOC_PAGES_URL: str = ""

    DOC_DRY_RUN_DIR: str = "readmenator-doc-branch"

    GITATTRIBUTES_ENABLED: bool = True

    GITATTRIBUTES_FILENAME: str = ".gitattributes"

    PAGES_ENABLED: bool = True

    PAGES_WORKFLOW_DIR: str = ".github/workflows"

    PAGES_WORKFLOW_FILENAME: str = "pages.yml"

    PAGES_NOJEKYLL_FILENAME: str = ".nojekyll"

    PAGES_WORKFLOW_NAME: str = "Deploy documentation to Pages"

    PAGES_BRANCH: str = "main"

    PAGES_PATH: str = "docs"

    PAGES_TIMEOUT_S: int = 180

    PAGES_CUSTOM_DOMAIN: str = ""

    PAGES_ARTIFACT_RETENTION_DAYS: int = 14

    PAGES_ROBOTS_FILENAME: str = "robots.txt"

    PAGES_SITEMAP_FILENAME: str = "sitemap.xml"

    PAGES_404_FILENAME: str = "404.html"

    PAGES_CNAME_FILENAME: str = "CNAME"

    DOCS_CHECK_HANDBOOK_DIR: str = "handbook"

    DOCS_CHECK_MAX_LINES: int = 2500

    DOCS_CHECK_LINT_SITE_MIRROR: bool = False

    DOCS_MANIFEST_FILENAME: str = "DOCS.json"
