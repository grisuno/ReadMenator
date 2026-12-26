"""AnalyzerFactory (lazy component construction) and DeepAnalysisRunner.

Decouples the application orchestrator from concrete analyzers and runs
the v2 analyses (taint, cycles, impact, hotspots, rules, layers, dataflow).
"""

from __future__ import annotations

from typing import Dict, List, Optional

from readmenator._agent_injector import AgentInjector
from readmenator._agent_output import AgentOutputGenerator
from readmenator._analytics import AnalyticsBuilder
from readmenator._apidocs import ApiReferenceBuilder
from readmenator._apidocs_render import ApiDocsWriter
from readmenator._analyzer import GraphAnalyzer
from readmenator._components import ComponentDiagramBuilder
from readmenator._folder_readme import FolderReadmeWriter
from readmenator._category import Category, TypedGraph, build_category_from_edges
from readmenator._concepts import ConceptExtractor
from readmenator._config import Config
from readmenator._cpg import CodePropertyGraph
from readmenator._dataflow import DataflowAnalyzer
from readmenator._bundlegraph import BundleGraphRenderer
from readmenator._diagrams import DocsSitePublisher, InteractiveMapRenderer, SystemMapBuilder, SystemMapValidator, VisNetworkRenderer
from readmenator._docbranch import DocsBranchPublisher
from readmenator._docmigrate import DocsMigrator
from readmenator._docscheck import DocsQualityChecker
from readmenator._pages import PagesPublisher
from readmenator._documentation import DocumentationGenerator
from readmenator._embed import Embedder
from readmenator._exclusions import ExclusionList
from readmenator._exporter import GraphExporter
from readmenator._forcegraph import ForceGraphRenderer
from readmenator._provenance import ProvenanceAuditor
from readmenator._scantext import ScanTextBuilder
from readmenator._gh_wiki import GitHubWikiPublisher
from readmenator._graphrag import GraphRagBuilder, GraphRagStore
from readmenator._hebbian import HebbianMemory
from readmenator._memory import ProjectMemory
from readmenator._ollama import OllamaClient
from readmenator._skill_installer import SkillInstaller
from readmenator._hotspots import HotspotAnalyzer
from readmenator._layer_rules import LayerRuleEngine
from readmenator._layers import LayerDetector
from readmenator._models import (
    AnalysisResult,
    AnalysisResultV2,
    Edge,
    Node,
    SecurityFinding,
    TaintAnalysisResult,
)
from readmenator._rank import (
    CompositeRanker,
    RankConfig,
    RankedResult,
)
from readmenator._progress import ProgressReporter
from readmenator._readme_injector import ReadmeInjector
from readmenator._rule_gen import RuleGenerator
from readmenator._sarif import SarifExporter
from readmenator._scanner import PolyglotScanner
from readmenator._security import SecurityAnalyzer
from readmenator._sourceview import SourceViewBuilder
from readmenator._symindex import SymbolIndex
from readmenator._taint import TaintAnalyzer
from readmenator._uml import UmlGenerator
from readmenator._video import CinematicVideoRenderer
from readmenator._wiki import WikiGenerator


class AnalyzerFactory:
    """Lazy factory for all readmenator analyzer and generator instances.

    Decouples the application orchestrator from the concrete
    instantiation of analysis modules. Each component is created
    on first access and cached for the lifetime of the factory.
    """

    def __init__(self, config: Config) -> None:
        self._config = config
        self._scanner: PolyglotScanner | None = None
        self._generator: DocumentationGenerator | None = None
        self._analyzer: GraphAnalyzer | None = None
        self._security: SecurityAnalyzer | None = None
        self._exporter: GraphExporter | None = None
        self._taint: TaintAnalyzer | None = None
        self._dataflow: DataflowAnalyzer | None = None
        self._hotspots: HotspotAnalyzer | None = None
        self._layer_rules: LayerRuleEngine | None = None
        self._rule_gen: RuleGenerator | None = None
        self._sarif: SarifExporter | None = None
        self._cpg: CodePropertyGraph | None = None
        self._layer_detector: LayerDetector | None = None
        self._uml: UmlGenerator | None = None
        self._wiki: WikiGenerator | None = None
        self._readme_injector: ReadmeInjector | None = None
        self._agent_injector: AgentInjector | None = None
        self._agent_output: AgentOutputGenerator | None = None
        self._gh_wiki: GitHubWikiPublisher | None = None
        self._diagram_builder: SystemMapBuilder | None = None
        self._diagram_renderer: InteractiveMapRenderer | None = None
        self._diagram_validator: SystemMapValidator | None = None
        self._diagram_publisher: DocsSitePublisher | None = None
        self._vis_renderer: VisNetworkRenderer | None = None
        self._video: CinematicVideoRenderer | None = None
        self._concepts: ConceptExtractor | None = None
        self._forcegraph: ForceGraphRenderer | None = None
        self._bundlegraph: BundleGraphRenderer | None = None
        self._analytics: AnalyticsBuilder | None = None
        self._scantext: ScanTextBuilder | None = None
        self._provenance: ProvenanceAuditor | None = None
        self._exclusions: ExclusionList | None = None
        self._embedder: Embedder | None = None
        self._graphrag: GraphRagBuilder | None = None
        self._graphrag_store: GraphRagStore | None = None
        self._memory: ProjectMemory | None = None
        self._hebbian: HebbianMemory | None = None
        self._docbranch: DocsBranchPublisher | None = None
        self._docmigrate: DocsMigrator | None = None
        self._pages: PagesPublisher | None = None
        self._docscheck: DocsQualityChecker | None = None
        self._skills: SkillInstaller | None = None
        self._sourceview: SourceViewBuilder | None = None
        self._symindex: SymbolIndex | None = None
        self._components: ComponentDiagramBuilder | None = None
        self._folder_readme: FolderReadmeWriter | None = None
        self._ollama: OllamaClient | None = None
        self._apidocs: ApiReferenceBuilder | None = None
        self._apidocs_writer: ApiDocsWriter | None = None
        self._last_category: Category | None = None
        self._last_typed_graph: TypedGraph | None = None

    @property
    def scanner(self) -> PolyglotScanner:
        if self._scanner is None:
            self._scanner = PolyglotScanner(self._config)
        return self._scanner

    @property
    def generator(self) -> DocumentationGenerator:
        if self._generator is None:
            self._generator = DocumentationGenerator(self._config)
        return self._generator

    @property
    def analyzer(self) -> GraphAnalyzer:
        if self._analyzer is None:
            self._analyzer = GraphAnalyzer(self._config)
        return self._analyzer

    @property
    def security(self) -> SecurityAnalyzer:
        if self._security is None:
            self._security = SecurityAnalyzer(self._config)
        return self._security

    @property
    def exporter(self) -> GraphExporter:
        if self._exporter is None:
            self._exporter = GraphExporter(self._config)
        return self._exporter

    @property
    def taint(self) -> TaintAnalyzer:
        if self._taint is None:
            self._taint = TaintAnalyzer(self._config)
        return self._taint

    @property
    def dataflow(self) -> DataflowAnalyzer:
        """Return the lazily initialised dataflow analyzer."""
        if self._dataflow is None:
            self._dataflow = DataflowAnalyzer(self._config)
        return self._dataflow

    @property
    def hotspots(self) -> HotspotAnalyzer:
        if self._hotspots is None:
            self._hotspots = HotspotAnalyzer(self._config)
        return self._hotspots

    @property
    def layer_rules(self) -> LayerRuleEngine:
        if self._layer_rules is None:
            self._layer_rules = LayerRuleEngine(self._config)
        return self._layer_rules

    @property
    def rule_gen(self) -> RuleGenerator:
        if self._rule_gen is None:
            self._rule_gen = RuleGenerator(self._config)
        return self._rule_gen

    @property
    def sarif(self) -> SarifExporter:
        if self._sarif is None:
            self._sarif = SarifExporter(privacy_mode=self._config.PRIVACY_MODE)
        return self._sarif

    @property
    def cpg(self) -> CodePropertyGraph:
        if self._cpg is None:
            self._cpg = CodePropertyGraph(
                privacy_mode=self._config.PRIVACY_MODE,
                cpg_context=self._config.CPG_CONTEXT,
            )
        return self._cpg

    @property
    def layer_detector(self) -> LayerDetector:
        if self._layer_detector is None:
            self._layer_detector = LayerDetector()
        return self._layer_detector

    @property
    def uml(self) -> UmlGenerator:
        if self._uml is None:
            self._uml = UmlGenerator(self._config)
        return self._uml

    @property
    def wiki(self) -> WikiGenerator:
        """Return the lazily initialised agent wiki generator."""
        if self._wiki is None:
            self._wiki = WikiGenerator(self._config)
        return self._wiki

    @property
    def readme_injector(self) -> ReadmeInjector:
        if self._readme_injector is None:
            self._readme_injector = ReadmeInjector(
                kb_filename=self._config.OUTPUT_FILENAME,
                agent_output_dir=self._config.AGENT_OUTPUT_DIR,
                wiki_output_dir=self._config.WIKI_OUTPUT_DIR,
                graphrag_output_dir=self._config.GRAPHRAG_OUTPUT_DIR,
                maps_output_dir=self._config.DIAGRAM_OUTPUT_DIR,
                pages_dir=self._config.DIAGRAM_PAGES_DIR,
                components_output_dir=self._config.COMPONENTS_OUTPUT_DIR,
                rules_output_dir=self._config.RULE_GEN_OUTPUT_DIR,
                video_output=self._config.VIDEO_OUTPUT,
                cursorrules_output=self._config.CURSORRULES_OUTPUT,
                sarif_output=self._config.SARIF_OUTPUT,
                cache_dir=self._config.CACHE_DIR,
                skills_dir=self._config.SKILLS_TARGET_DIR,
                llms_txt=self._config.SITE_LLMS_TXT_FILENAME,
                forcegraph_output=self._config.FORCEGRAPH_OUTPUT,
                bundlegraph_output=self._config.BUNDLEGRAPH_OUTPUT,
                apidocs_output_dir=self._config.APIDOCS_OUTPUT_DIR,
                readme_heading=self._config.MSG_README_HEADING,
                readme_intro=self._config.MSG_README_INTRO,
                readme_agents_line=self._config.MSG_README_AGENTS_LINE,
                readme_developers_line=self._config.MSG_README_DEVELOPERS_LINE,
                readme_regen_command=self._config.MSG_README_REGEN_COMMAND,
                docs_branch=self._config.DOC_BRANCH_NAME,
                flows_output=self._config.FLOWS_OUTPUT,
                maps_subdir=self._config.DIAGRAM_MAPS_SUBDIR,
                site_video=self._config.SITE_VIDEO_FILENAME,
            )
        return self._readme_injector

    @property
    def agent_injector(self) -> AgentInjector:
        if self._agent_injector is None:
            self._agent_injector = AgentInjector(
                kb_filename=self._config.AGENT_INJECTION_KB_FILENAME,
                agent_output_dir=self._config.AGENT_OUTPUT_DIR,
                wiki_output_dir=self._config.WIKI_OUTPUT_DIR,
                agent_heading=self._config.MSG_AGENT_HEADING,
                agent_intro=self._config.MSG_AGENT_INTRO,
                agent_extra=self._config.MSG_AGENT_EXTRA,
            )
        return self._agent_injector

    @property
    def gh_wiki(self) -> GitHubWikiPublisher:
        """Return the lazily initialised GitHub wiki publisher."""
        if self._gh_wiki is None:
            self._gh_wiki = GitHubWikiPublisher(self._config)
        return self._gh_wiki

    @property
    def agent_output(self) -> AgentOutputGenerator:
        if self._agent_output is None:
            self._agent_output = AgentOutputGenerator(self._config)
        return self._agent_output

    @property
    def diagram_builder(self) -> SystemMapBuilder:
        """Return the lazily initialised system map builder."""
        if self._diagram_builder is None:
            self._diagram_builder = SystemMapBuilder(self._config)
        return self._diagram_builder

    @property
    def diagram_renderer(self) -> InteractiveMapRenderer:
        """Return the lazily initialised interactive map renderer."""
        if self._diagram_renderer is None:
            self._diagram_renderer = InteractiveMapRenderer(self._config)
        return self._diagram_renderer

    @property
    def diagram_validator(self) -> SystemMapValidator:
        """Return the lazily initialised system map validator."""
        if self._diagram_validator is None:
            self._diagram_validator = SystemMapValidator(self._config)
        return self._diagram_validator

    @property
    def diagram_publisher(self) -> DocsSitePublisher:
        """Return the lazily initialised documentation site publisher."""
        if self._diagram_publisher is None:
            self._diagram_publisher = DocsSitePublisher(self._config)
        return self._diagram_publisher

    @property
    def vis_renderer(self) -> VisNetworkRenderer:
        """Return the lazily initialised vis.js network renderer."""
        if self._vis_renderer is None:
            self._vis_renderer = VisNetworkRenderer(self._config)
        return self._vis_renderer

    @property
    def video(self) -> CinematicVideoRenderer:
        """Return the lazily initialised cinematic video renderer."""
        if self._video is None:
            self._video = CinematicVideoRenderer(self._config)
        return self._video

    @property
    def concepts(self) -> ConceptExtractor:
        """Return the lazily initialised semantic concept extractor."""
        if self._concepts is None:
            self._concepts = ConceptExtractor(self._config)
        return self._concepts

    @property
    def forcegraph(self) -> ForceGraphRenderer:
        """Return the lazily initialised force-graph renderer."""
        if self._forcegraph is None:
            self._forcegraph = ForceGraphRenderer(self._config)
        return self._forcegraph

    @property
    def bundlegraph(self) -> BundleGraphRenderer:
        """Return the lazily initialised edge bundle explorer renderer."""
        if self._bundlegraph is None:
            self._bundlegraph = BundleGraphRenderer(self._config)
        return self._bundlegraph

    @property
    def analytics(self) -> AnalyticsBuilder:
        """Return the lazily initialised corpus analytics builder."""
        if self._analytics is None:
            self._analytics = AnalyticsBuilder(self._config)
        return self._analytics

    @property
    def scantext(self) -> ScanTextBuilder:
        """Return the lazily initialised scan-text builder."""
        if self._scantext is None:
            self._scantext = ScanTextBuilder(self._config)
        return self._scantext

    @property
    def provenance(self) -> ProvenanceAuditor:
        """Return the lazily initialised provenance auditor."""
        if self._provenance is None:
            self._provenance = ProvenanceAuditor(self._config)
        return self._provenance

    @property
    def exclusions(self) -> ExclusionList:
        """Return the lazily initialised FP exclusion list."""
        if self._exclusions is None:
            self._exclusions = ExclusionList(self._config)
        return self._exclusions

    @property
    def embedder(self) -> Embedder:
        """Return the lazily initialised semantic embedder."""
        if self._embedder is None:
            self._embedder = Embedder(self._config)
        return self._embedder

    @property
    def graphrag(self) -> GraphRagBuilder:
        """Return the lazily initialised GraphRAG index builder."""
        if self._graphrag is None:
            self._graphrag = GraphRagBuilder(self._config)
        return self._graphrag

    @property
    def graphrag_store(self) -> GraphRagStore:
        """Return the lazily initialised GraphRAG index store."""
        if self._graphrag_store is None:
            self._graphrag_store = GraphRagStore(self._config)
        return self._graphrag_store

    @property
    def memory(self) -> ProjectMemory:
        """Return the lazily initialised project memory."""
        if self._memory is None:
            self._memory = ProjectMemory(self._config)
        return self._memory

    @property
    def hebbian(self) -> HebbianMemory:
        """Return the lazily initialised zero-inference recall engine."""
        if self._hebbian is None:
            self._hebbian = HebbianMemory(self._config, self.memory)
        return self._hebbian

    @property
    def docbranch(self) -> DocsBranchPublisher:
        """Return the lazily initialised documentation branch publisher."""
        if self._docbranch is None:
            self._docbranch = DocsBranchPublisher(self._config)
        return self._docbranch

    @property
    def docmigrate(self) -> DocsMigrator:
        """Return the lazily initialised docs migration helper."""
        if self._docmigrate is None:
            self._docmigrate = DocsMigrator(self._config)
        return self._docmigrate

    @property
    def pages(self) -> PagesPublisher:
        """Return the lazily initialised GitHub Pages publisher."""
        if self._pages is None:
            self._pages = PagesPublisher(self._config)
        return self._pages

    @property
    def docscheck(self) -> DocsQualityChecker:
        """Return the lazily initialised documentation quality checker."""
        if self._docscheck is None:
            self._docscheck = DocsQualityChecker(self._config)
        return self._docscheck

    @property
    def skills(self) -> SkillInstaller:
        """Return the lazily initialised agent skill installer."""
        if self._skills is None:
            self._skills = SkillInstaller(self._config)
        return self._skills

    @property
    def sourceview(self) -> SourceViewBuilder:
        """Return the lazily initialised source viewer builder."""
        if self._sourceview is None:
            self._sourceview = SourceViewBuilder(self._config)
        return self._sourceview

    @property
    def symindex(self) -> SymbolIndex:
        """Return the lazily initialised symbol index."""
        if self._symindex is None:
            self._symindex = SymbolIndex(self._config)
        return self._symindex

    @property
    def components(self) -> ComponentDiagramBuilder:
        """Return the lazily initialised component diagram builder."""
        if self._components is None:
            self._components = ComponentDiagramBuilder(self._config)
        return self._components

    @property
    def folder_readme(self) -> FolderReadmeWriter:
        """Return the lazily initialised per-folder README writer."""
        if self._folder_readme is None:
            self._folder_readme = FolderReadmeWriter(self._config)
        return self._folder_readme

    @property
    def apidocs(self) -> ApiReferenceBuilder:
        """Return the lazily initialised API reference builder."""
        if self._apidocs is None:
            self._apidocs = ApiReferenceBuilder(self._config)
        return self._apidocs

    @property
    def apidocs_writer(self) -> ApiDocsWriter:
        """Return the lazily initialised API reference writer."""
        if self._apidocs_writer is None:
            self._apidocs_writer = ApiDocsWriter(self._config)
        return self._apidocs_writer

    @property
    def ollama(self) -> OllamaClient:
        """Return the lazily initialised local Ollama client."""
        if self._ollama is None:
            self._ollama = OllamaClient(self._config)
        return self._ollama

    def build_typed_graph(
        self, nodes: List[Node], edges: List[Edge],
        resolved_edges: Optional[List[Edge]] = None,
    ) -> Category:
        node_ids = {n.node_id for n in nodes}
        cat = build_category_from_edges(edges, resolved_edges, node_ids)
        self._last_category = cat
        self._last_typed_graph = TypedGraph(cat)
        return cat

    def make_ranker(self, typed_graph: TypedGraph) -> CompositeRanker:
        """Create a CompositeRanker for the given typed graph."""
        cfg = RankConfig(
            alpha=self._config.RANKING_ALPHA,
            max_iter=self._config.RANKING_MAX_ITER,
            tolerance=self._config.RANKING_TOLERANCE,
            top_n=self._config.RANKING_TOP_N,
            noise_penalty=self._config.RANKING_NOISE_PENALTY,
            composite_ppr_weight=self._config.RANKING_PPR_WEIGHT,
            composite_authority_weight=self._config.RANKING_AUTHORITY_WEIGHT,
            composite_test_weight=self._config.RANKING_TEST_WEIGHT,
            composite_doc_weight=self._config.RANKING_DOC_WEIGHT,
            composite_freshness_weight=self._config.RANKING_FRESHNESS_WEIGHT,
        )
        return CompositeRanker(typed_graph, config=cfg)

    @property
    def last_category(self) -> Optional[Category]:
        return self._last_category

    @property
    def last_typed_graph(self) -> Optional[TypedGraph]:
        return self._last_typed_graph


class DeepAnalysisRunner:
    """Orchestrates the extended V2 analysis pipeline.

    Runs taint propagation, hotspot detection, cycle detection,
    change impact, layer violations, and rule generation as a
    coordinated batch. Isolated from the main app to reduce
    coupling in the primary orchestration layer.
    """

    def __init__(self, factory: AnalyzerFactory) -> None:
        self._factory = factory

    def run(
        self,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]] = None,
        layers: Optional[Dict[str, str]] = None,
        content_map: Optional[Dict[str, str]] = None,
        progress: Optional[ProgressReporter] = None,
    ) -> AnalysisResultV2:
        """Run every deep analyzer, reporting sub-steps when progress is active."""
        config = self._factory._config

        def _step(fraction: float, label: str) -> None:
            """Advance the deep analysis stage with an activity label."""
            if progress is not None:
                progress.advance("Deep analysis", fraction, label)

        taint_result: Optional[TaintAnalysisResult] = None
        if config.TAINT_ENABLED:
            taint_result = self._factory.taint.analyze(nodes, edges, resolved_edges)
        _step(0.12, "Deep analysis: taint")

        hotspots = (
            self._factory.hotspots.analyze_hotspots(nodes, edges, resolved_edges)
            if config.HOTSPOTS_ENABLED
            else []
        )
        _step(0.28, "Deep analysis: hotspots")

        cycles = (
            self._factory.hotspots.detect_cycles(nodes, resolved_edges)
            if config.CYCLE_DETECTION_ENABLED
            else []
        )
        _step(0.42, "Deep analysis: cycles")

        change_impacts = (
            self._factory.hotspots.analyze_change_impact(nodes, resolved_edges)
            if config.HOTSPOTS_ENABLED
            else []
        )
        _step(0.52, "Deep analysis: change impact")

        layer_violations = (
            self._factory.layer_rules.detect_violations(
                nodes, edges, resolved_edges, layers
            )
            if config.LAYER_VIOLATION_ENABLED
            else []
        )
        _step(0.62, "Deep analysis: layers")

        suggested_rules = (
            self._factory.rule_gen.generate(nodes, content_map)
            if config.RULE_GEN_ENABLED
            else []
        )
        _step(0.72, "Deep analysis: rules")

        dataflow_issues = (
            self._factory.dataflow.analyze(nodes, content_map)
            if config.DATAFLOW_ENABLED
            else []
        )
        _step(0.82, "Deep analysis: dataflow")

        concept_graph = (
            self._factory.concepts.extract(nodes, edges, resolved_edges)
            if config.CONCEPT_ENABLED
            else None
        )
        _step(0.95, "Deep analysis: concepts")

        return AnalysisResultV2(
            taint=taint_result,
            cycles=cycles,
            change_impacts=change_impacts,
            hotspots=hotspots,
            suggested_rules=suggested_rules,
            layer_violations=layer_violations,
            dataflow_issues=dataflow_issues,
            concept_graph=concept_graph,
        )
