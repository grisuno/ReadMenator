```mermaid
graph LR
    readmenator__app["readmenator: _app"]
    readmenator_parsers["readmenator/parsers"]
    readmenator__pipeline["readmenator: _pipeline"]
    readmenator__diagrams["readmenator: _diagrams"]
    readmenator__graphrag["readmenator: _graphrag"]
    readmenator__flowcharts["readmenator: _flowcharts"]
    readmenator__video["readmenator: _video"]
    readmenator__app -- "calls into" --> readmenator_parsers
    readmenator__app -- "calls into" --> readmenator__pipeline
    readmenator__app -- "calls into" --> readmenator__diagrams
    readmenator__app -- "calls into" --> readmenator__graphrag
    readmenator__app -- "calls into" --> readmenator__flowcharts
    readmenator__app -- "calls into" --> readmenator__video
    readmenator_parsers -- "calls into" --> readmenator__app
    readmenator_parsers -- "depends on" --> readmenator__graphrag
    readmenator_parsers -- "calls into" --> readmenator__flowcharts
    readmenator_parsers -- "calls into" --> readmenator__video
    readmenator__pipeline -- "calls into" --> readmenator__app
    readmenator__pipeline -- "calls into" --> readmenator_parsers
    readmenator__pipeline -- "calls into" --> readmenator__diagrams
    readmenator__pipeline -- "calls into" --> readmenator__graphrag
    readmenator__pipeline -- "calls into" --> readmenator__flowcharts
    readmenator__pipeline -- "calls into" --> readmenator__video
    readmenator__diagrams -- "calls into" --> readmenator__app
    readmenator__diagrams -- "calls into" --> readmenator_parsers
    readmenator__diagrams -- "calls into" --> readmenator__pipeline
    readmenator__diagrams -- "calls into" --> readmenator__graphrag
    readmenator__diagrams -- "calls into" --> readmenator__flowcharts
    readmenator__diagrams -- "calls into" --> readmenator__video
    readmenator__graphrag -- "calls into" --> readmenator__app
    readmenator__graphrag -- "calls into" --> readmenator_parsers
    readmenator__graphrag -- "calls into" --> readmenator__pipeline
    readmenator__graphrag -- "calls into" --> readmenator__diagrams
    readmenator__graphrag -- "calls into" --> readmenator__flowcharts
    readmenator__graphrag -- "calls into" --> readmenator__video
    readmenator__flowcharts -- "calls into" --> readmenator__app
    readmenator__flowcharts -- "calls into" --> readmenator_parsers
    readmenator__flowcharts -- "calls into" --> readmenator__pipeline
    readmenator__flowcharts -- "calls into" --> readmenator__diagrams
    readmenator__flowcharts -- "calls into" --> readmenator__graphrag
    readmenator__flowcharts -- "calls into" --> readmenator__video
    readmenator__video -- "calls into" --> readmenator__app
    readmenator__video -- "calls into" --> readmenator_parsers
    readmenator__video -- "calls into" --> readmenator__pipeline
    readmenator__video -- "calls into" --> readmenator__diagrams
    readmenator__video -- "calls into" --> readmenator__graphrag
    readmenator__video -- "calls into" --> readmenator__flowcharts
    click readmenator__app href "./readmenator__app.md" "Details"
    click readmenator_parsers href "./readmenator_parsers.md" "Details"
    click readmenator__pipeline href "./readmenator__pipeline.md" "Details"
    click readmenator__diagrams href "./readmenator__diagrams.md" "Details"
    click readmenator__graphrag href "./readmenator__graphrag.md" "Details"
    click readmenator__flowcharts href "./readmenator__flowcharts.md" "Details"
    click readmenator__video href "./readmenator__video.md" "Details"
```

## Details

Static architecture map of 181 files (js, py, sh) in 7 components: readmenator: _app, readmenator/parsers, readmenator: _pipeline, readmenator: _diagrams, readmenator: _graphrag, readmenator: _flowcharts, readmenator: _video. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### readmenator: _app (1)

readmenator: _app groups 49 files (py) around Config, readmenatorApplication, __init__, ingest_receipts, _scan. Launcher shim that runs the readmenator CLI from a source checkout.

**Related Classes/Methods**:

- <a href="../readmenator/_config.py#L15-L1629">readmenator/_config.py::Config</a>
- <a href="../readmenator/_app.py">readmenator/_app.py::readmenatorApplication</a>
- <a href="../readmenator/_app.py#L61-L69">readmenator/_app.py::__init__</a>
- <a href="../readmenator/_app.py#L70-L98">readmenator/_app.py::ingest_receipts</a>
- <a href="../readmenator/_app.py#L99-L106">readmenator/_app.py::_scan</a>
- <a href="../readmenator/_app.py#L107-L130">readmenator/_app.py::_scan_with_content</a>
- <a href="../readmenator/_app.py#L131-L149">readmenator/_app.py::_analyze_graph</a>
- <a href="../readmenator/_app.py#L150-L161">readmenator/_app.py::_detect_layers</a>

### readmenator/parsers (2)

readmenator/parsers groups 38 files (py) around Symbol, Node, Edge, SecurityFinding, pluralize_symbol_kind. Code Property Graph (CPG) generator emitting JSON-LD for AI agents.

**Related Classes/Methods**:

- <a href="../readmenator/_models.py#L18-L36">readmenator/_models.py::Symbol</a>
- <a href="../readmenator/_models.py#L37-L57">readmenator/_models.py::Node</a>
- <a href="../readmenator/_models.py#L58-L76">readmenator/_models.py::Edge</a>
- <a href="../readmenator/_models.py#L77-L100">readmenator/_models.py::SecurityFinding</a>
- <a href="../readmenator/_models.py#L101-L110">readmenator/_models.py::pluralize_symbol_kind</a>
- <a href="../readmenator/_models.py#L111-L129">readmenator/_models.py::CommunityResult</a>
- <a href="../readmenator/_models.py#L130-L150">readmenator/_models.py::AnalysisResult</a>
- <a href="../readmenator/_models.py#L151-L171">readmenator/_models.py::TaintPath</a>

### readmenator: _pipeline (3)

readmenator: _pipeline groups 25 files (py) around ReadmeInjector, __init__, inject, _extract_current_injection, _remove_old_injection. Injects KNOWLEDGE_BASE.md references into AI agent instruction files.

**Related Classes/Methods**:

- <a href="../readmenator/_readme_injector.py#L134-L144">readmenator/_readme_injector.py::ReadmeInjector</a>
- <a href="../readmenator/_readme_injector.py#L145-L230">readmenator/_readme_injector.py::__init__</a>
- <a href="../readmenator/_readme_injector.py#L231-L275">readmenator/_readme_injector.py::inject</a>
- <a href="../readmenator/_readme_injector.py#L276-L292">readmenator/_readme_injector.py::_extract_current_injection</a>
- <a href="../readmenator/_readme_injector.py#L293-L311">readmenator/_readme_injector.py::_remove_old_injection</a>
- <a href="../readmenator/_readme_injector.py#L312-L326">readmenator/_readme_injector.py::_strip_partial_anchor</a>
- <a href="../readmenator/_readme_injector.py#L327-L363">readmenator/_readme_injector.py::remove</a>
- <a href="../readmenator/_readme_injector.py#L364-L378">readmenator/_readme_injector.py::_find_readme</a>

### readmenator: _diagrams (4)

readmenator: _diagrams groups 24 files (py) around _toml_str, _toml_value, template_text, config_path, ensure_project_config. Corpus analytics aggregations for the readmenator knowledge graph.

**Related Classes/Methods**:

- <a href="../readmenator/_project_config.py#L145-L156">readmenator/_project_config.py::_toml_str</a>
- <a href="../readmenator/_project_config.py#L157-L167">readmenator/_project_config.py::_toml_value</a>
- <a href="../readmenator/_project_config.py#L168-L308">readmenator/_project_config.py::template_text</a>
- <a href="../readmenator/_project_config.py#L309-L322">readmenator/_project_config.py::config_path</a>
- <a href="../readmenator/_project_config.py#L323-L355">readmenator/_project_config.py::ensure_project_config</a>
- <a href="../readmenator/_project_config.py#L356-L389">readmenator/_project_config.py::_mini_toml_parse</a>
- <a href="../readmenator/_project_config.py#L390-L417">readmenator/_project_config.py::_strip_toml_comment</a>
- <a href="../readmenator/_project_config.py#L418-L472">readmenator/_project_config.py::_mini_toml_value</a>

### readmenator: _graphrag (5)

readmenator: _graphrag groups 17 files (py) around EdgeKind, __str__, Morphism, weight, Category. ReadMenator -- Zero-token polyglot codebase knowledge graph generator.

**Related Classes/Methods**:

- <a href="../readmenator/_category.py#L24-L37">readmenator/_category.py::EdgeKind</a>
- <a href="../readmenator/_category.py#L38-L56">readmenator/_category.py::__str__</a>
- <a href="../readmenator/_category.py#L57-L72">readmenator/_category.py::Morphism</a>
- <a href="../readmenator/_category.py#L73-L77">readmenator/_category.py::weight</a>
- <a href="../readmenator/_category.py#L78-L85">readmenator/_category.py::Category</a>
- <a href="../readmenator/_category.py#L86-L91">readmenator/_category.py::__init__</a>
- <a href="../readmenator/_category.py#L92-L94">readmenator/_category.py::add_object</a>
- <a href="../readmenator/_category.py#L95-L102">readmenator/_category.py::add_morphism</a>

### readmenator: _flowcharts (6)

readmenator: _flowcharts groups 17 files (py) around _receiver_text, SymbolDef, CallSite, ResolvedCall, _kind_to_node_type. Deterministic API reference model: extraction, cross-references, coverage.

**Related Classes/Methods**:

- <a href="../readmenator/_symindex.py#L43-L56">readmenator/_symindex.py::_receiver_text</a>
- <a href="../readmenator/_symindex.py#L57-L81">readmenator/_symindex.py::SymbolDef</a>
- <a href="../readmenator/_symindex.py#L82-L102">readmenator/_symindex.py::CallSite</a>
- <a href="../readmenator/_symindex.py#L103-L122">readmenator/_symindex.py::ResolvedCall</a>
- <a href="../readmenator/_symindex.py#L123-L132">readmenator/_symindex.py::_kind_to_node_type</a>
- <a href="../readmenator/_symindex.py#L133-L135">readmenator/_symindex.py::SymbolIndex</a>
- <a href="../readmenator/_symindex.py#L136-L144">readmenator/_symindex.py::__init__</a>
- <a href="../readmenator/_symindex.py#L145-L184">readmenator/_symindex.py::build</a>

### readmenator: _video (7)

readmenator: _video groups 7 files (py) around ease, fmt_int, mix, alpha, hash_color. Optional semantic embeddings for the readmenator knowledge graph.

**Related Classes/Methods**:

- <a href="../readmenator/_video.py#L112-L122">readmenator/_video.py::ease</a>
- <a href="../readmenator/_video.py#L123-L127">readmenator/_video.py::fmt_int</a>
- <a href="../readmenator/_video.py#L128-L132">readmenator/_video.py::mix</a>
- <a href="../readmenator/_video.py#L133-L137">readmenator/_video.py::alpha</a>
- <a href="../readmenator/_video.py#L138-L146">readmenator/_video.py::hash_color</a>
- <a href="../readmenator/_video.py#L147-L154">readmenator/_video.py::short_label</a>
- <a href="../readmenator/_video.py#L155-L159">readmenator/_video.py::_panel</a>
- <a href="../readmenator/_video.py#L160-L164">readmenator/_video.py::_caption_y</a>
