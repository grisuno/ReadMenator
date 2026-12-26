# API (page 3 of 3)
Previous: [API_p2.md](API_p2.md)

## readmenator/_taint.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_taint.py`, `tests/test_taint_bdd.py`
- `TaintAnalyzer.__init__` (method) `readmenator/_taint.py:73` `def __init__(self, config)`
- `TaintAnalyzer.analyze` (method) `readmenator/_taint.py:77` `def analyze(self, nodes, edges, resolved_edges)` -- Run taint propagation analysis on the codebase.

## readmenator/_uml.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/__init__.py`, `readmenator/_documentation.py`, `readmenator/_pipeline.py`, `tests/test_uml.py`
- `UmlGenerator.__init__` (method) `readmenator/_uml.py:36` `def __init__(self, config)`
- `UmlGenerator.render_mermaid_class_diagram` (method) `readmenator/_uml.py:39` `def render_mermaid_class_diagram(self, nodes, edges)`
- `UmlGenerator.generate_code` (method) `readmenator/_uml.py:129` `def generate_code(self, nodes, edges, target_language)`

## readmenator/_uncertainty.py
Depends on: `readmenator/_config.py`, `readmenator/_receipts.py`
Imported by: `readmenator/_app.py`, `tests/test_receipts.py`
- `featurize` (function) `readmenator/_uncertainty.py:83` `def featurize(edge, known_observed)`
- `HeuristicScorer.score` (method) `readmenator/_uncertainty.py:129` `def score(self, features)`
- `RandomForestScorer.__init__` (method) `readmenator/_uncertainty.py:143` `def __init__(self, n_estimators, random_state)`
- `RandomForestScorer.available` (method) `readmenator/_uncertainty.py:149` `def available()`
- `RandomForestScorer.fit` (method) `readmenator/_uncertainty.py:156` `def fit(self, x, y)`
- `RandomForestScorer.score` (method) `readmenator/_uncertainty.py:171` `def score(self, features)`
- `predict_uncertain_edges` (function) `readmenator/_uncertainty.py:187` `def predict_uncertain_edges(candidate_edges, known_observed, config, min_confidence, scorer)` -- Predict outcome probabilities for candidate edges.
- `prediction_edges` (function) `readmenator/_uncertainty.py:214` `def prediction_edges(predictions, provenance_version)` -- Convert predictions into EdgeInfo records (kind=predicted).

## readmenator/_vendor/force-graph.min.js
- `t` (function) `readmenator/_vendor/force-graph.min.js:2` -- Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- `n` (function) `readmenator/_vendor/force-graph.min.js:2` -- Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- `cr` (function) `readmenator/_vendor/force-graph.min.js:2` -- Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- `y` (function) `readmenator/_vendor/force-graph.min.js:2` -- Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- `Sr` (function) `readmenator/_vendor/force-graph.min.js:2` -- Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- `e` (function) `readmenator/_vendor/force-graph.min.js:2` -- Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- `e` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `h` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `s` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `l` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `Lo` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `b` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `h` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `u` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `f` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `i` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `Ha` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `o` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `e` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `n` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `n` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `xo` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `r` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `n` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `Ia` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `La` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `i` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...
- `s` (function) `readmenator/_vendor/force-graph.min.js:5` -- <http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef (WCAG Version 2) Analyze the 2 colors and returns...

## readmenator/_video.py
Depends on: `readmenator/_config.py`, `readmenator/_flowcharts.py`, `readmenator/_githistory.py`, `readmenator/_gpu.py`, `readmenator/_graphlayout.py`, `readmenator/_models.py`, `readmenator/_rank.py`, `readmenator/_soundtrack.py`
Imported by: `readmenator/_app.py`, `readmenator/_pipeline.py`, `tests/test_gpu.py`, `tests/test_soundtrack.py`, `tests/test_video.py`
- `ease` (function) `readmenator/_video.py:112` `def ease(x)` -- Quintic smootherstep clamped to [0, 1].
- `fmt_int` (function) `readmenator/_video.py:123` `def fmt_int(n)` -- Group thousands with commas.
- `mix` (function) `readmenator/_video.py:128` `def mix(a, b, t)` -- Linear blend of two RGB colors.
- `alpha` (function) `readmenator/_video.py:133` `def alpha(c, a)` -- RGB color plus an alpha in [0, 1] as an RGBA tuple.
- `hash_color` (function) `readmenator/_video.py:138` `def hash_color(digest)` -- Neon color derived from a digest: the file fingerprint.
- `short_label` (function) `readmenator/_video.py:147` `def short_label(text, limit)` -- Truncate a label to a character budget without newlines.
- `community_color` (function) `readmenator/_video.py:192` `def community_color(index)` -- Neon color for a community index (grey for unassigned).
- `project3d` (function) `readmenator/_video.py:210` `def project3d(p, yaw, pitch, target, scale, center, perspective)` -- Project a 3D point through an orbiting perspective camera.
- `mode_color` (function) `readmenator/_video.py:249` `def mode_color(data, nid, mode)` -- Node color under an explorer color mode (community, layer, language).
- `emit_orb` (function) `readmenator/_video.py:289` `def emit_orb(x, y, r, col, a, fog)` -- Record a light source for the glow pass of the surface being painted.
- `emit_beam` (function) `readmenator/_video.py:304` `def emit_beam(points, col, a, width)` -- Record a glowing polyline for the glow pass of the surface being painted.
- `draw_orb` (function) `readmenator/_video.py:310` `def draw_orb(d, x, y, r, col, a, glow)` -- Draw a luminous node: colored body, lighter heart, white-hot core, emitted light.
- `apply_glow` (function) `readmenator/_video.py:331` `def apply_glow(img, emitters, cfg)` -- Add the light of every recorded emitter to *img* (additive bloom).
- `draw_cloud3d` (function) `readmenator/_video.py:396` `def draw_cloud3d(img, data, box, cfg, yaw, pitch, target, zoom, mode, lit_nodes, edge_lit, gt, fonts, appear, labels)` -- Draw the 3D force graph (graph-force 3D view) through an orbiting camera.
- `draw_sphere3d` (function) `readmenator/_video.py:612` `def draw_sphere3d(img, data, box, cfg, yaw, pitch, morph, reveal, spot, gt, fonts, group_labels, zoom)` -- Draw the bundled sphere, optionally morphing out of the 3D force layout.
- `pr` (function) `readmenator/_video.py:682` `def pr(p)` -- Project a layout point through the scene camera.
- `dependencies_available` (function) `readmenator/_video.py:794` `def dependencies_available()` -- Check that PIL and ffmpeg exist for video rendering.
- `resolve_fonts` (function) `readmenator/_video.py:803` `def resolve_fonts()` -- Resolve monospace fonts through fontconfig with PIL fallback.
- `Backdrop.__init__` (method) `readmenator/_video.py:845` `def __init__(self, width, height)` -- Build the gradient sky, star field, sun and CRT mask.
- `draw_grid` (function) `readmenator/_video.py:905` `def draw_grid(img, t, strength, bd)` -- Draw the scrolling perspective grid below the horizon.
- `draw_sun` (function) `readmenator/_video.py:925` `def draw_sun(img, a, bd, cy)` -- Paste the striped synthwave sun behind the horizon.
- `post` (function) `readmenator/_video.py:942` `def post(img, glitch, seed, boost)` -- Apply bloom (lifted by *boost* on the beat), scanlines, vignette and optional glitch.
- `glitch_fx` (function) `readmenator/_video.py:961` `def glitch_fx(img, amount, seed)` -- RGB split plus horizontal slice displacement.
- `chroma_text` (function) `readmenator/_video.py:984` `def chroma_text(img, xy, text, font, col, spread, anchor)` -- Draw text with red/cyan CRT chromatic aberration.
- `kinetic_text` (function) `readmenator/_video.py:995` `def kinetic_text(img, xy, text, font, col, spread, progress)` -- Draw centred text revealed character by character with chromatic edges.
- `hud_panel` (function) `readmenator/_video.py:1027` `def hud_panel(d, box, title, fonts, col)` -- Draw a translucent HUD panel with neon edge and corner brackets.
- `draw_header` (function) `readmenator/_video.py:1040` `def draw_header(img, d, gt, total, project, act_label, fonts, width)` -- Draw the top strip with project title, act label and progress.
- `draw_caption` (function) `readmenator/_video.py:1054` `def draw_caption(d, text, lt, dur, fonts, width, y)` -- Draw the lower-third narration line with typing effect.
- `CinematicVideoRenderer.collect` (method) `readmenator/_video.py:1075` `def collect(self, nodes, edges, resolved_edges, analysis, layers, findings, analysis_v2, project_name, content_map...` -- Collect every number each scene draws, from real scan data.
- `CinematicVideoRenderer.build_scenes` (method) `readmenator/_video.py:1374` `def build_scenes(self, data)` -- Lay every scene on the global clock.
- `CinematicVideoRenderer.graph_positions` (method) `readmenator/_video.py:1412` `def graph_positions(self, data, box)` -- Compute deterministic positions for graph nodes inside a box.
- `CinematicVideoRenderer.tree_positions` (method) `readmenator/_video.py:1459` `def tree_positions(self, data, box)` -- Place the full BFS tree radially: root in the center, one ring per depth.
- `CinematicVideoRenderer.emergence_frames` (method) `readmenator/_video.py:1502` `def emergence_frames(self, data, box)` -- ForceAtlas2 snapshots of the resolved import graph fitted to a pixel box.
- `CinematicVideoRenderer.bundle_groups` (method) `readmenator/_video.py:1513` `def bundle_groups(self, data)` -- Group graph files by community (hubs first), unassigned files last.
- `CinematicVideoRenderer.ordered_groups` (method) `readmenator/_video.py:1528` `def ordered_groups(self, data)` -- Bundle groups reordered to shorten bundled edges (same optimizer as the explorer).
- `CinematicVideoRenderer.bundle_layout` (method) `readmenator/_video.py:1538` `def bundle_layout(self, data, box)` -- Hierarchical edge bundling of resolved imports grouped by community.
- `CinematicVideoRenderer.orbit_positions` (method) `readmenator/_video.py:1547` `def orbit_positions(self, data)` -- 3D ForceAtlas2 layout of the graph, centered and scaled to the unit sphere.
- `CinematicVideoRenderer.sphere_layout` (method) `readmenator/_video.py:1558` `def sphere_layout(self, data)` -- Spherical edge bundling of resolved imports on community caps.
- `CinematicVideoRenderer.orbit_stops` (method) `readmenator/_video.py:1567` `def orbit_stops(self, data, positions)` -- Camera tour stops: the largest communities with their 3D centroid.
- `CinematicVideoRenderer.render_single_frame` (method) `readmenator/_video.py:1651` `def render_single_frame(self, data, frame_index)` -- Render one frame to raw RGB bytes without touching ffmpeg.
- `CinematicVideoRenderer.render` (method) `readmenator/_video.py:1666` `def render(self, data, output_path)` -- Render all frames and encode to mp4, muxing music if configured.
- `CinematicVideoRenderer.fingerprint` (method) `readmenator/_video.py:1789` `def fingerprint(self, data)` -- Digest everything the rendered video depends on.
- `plain` (function) `readmenator/_video.py:1801` `def plain(value)` -- Convert payload objects to canonical JSON values.
- `CinematicVideoRenderer.audio_track` (method) `readmenator/_video.py:1827` `def audio_track(self, data, scenes, total, workdir)` -- Return the audio file to mux, or "" for a silent video.
- `hook_lines` (function) `readmenator/_video.py:1851` `def hook_lines(data)` -- Cold-open statements: the most striking measured facts of the project.
- `score_ping_times` (function) `readmenator/_video.py:1874` `def score_ping_times(scenes, data, cfg)` -- Video-clock seconds of every pinged moment: cold-open lines, then releases.
- `growth_release_times` (function) `readmenator/_video.py:1884` `def growth_release_times(scenes, data, cfg)` -- Video-clock seconds at which each release lands in the growth act.
- `chapter_metadata` (function) `readmenator/_video.py:1910` `def chapter_metadata(scenes, total, cfg, project)` -- Render ffmetadata chapters, one per act, starting at its title card.
- `score_sync` (function) `readmenator/_video.py:2007` `def score_sync(scenes, index, lt, cfg, composer)` -- Return (beat, punch) in [0, 1] for a frame, matching the generated score.
- `impact_punch` (function) `readmenator/_video.py:2036` `def impact_punch(img, punch, cfg)` -- Zoom-punch and flash a frame on a cut (punch in [0, 1]).
- `draw_stars` (function) `readmenator/_video.py:2048` `def draw_stars(d, box, yaw, pitch, gt, count)` -- Draw a deterministic star field that turns with the 3D camera.
- `factor` (function) `readmenator/_video.py:2768` `def factor(born)` -- Birth weight of an element that entered the repository at *born*.
- `tf` (function) `readmenator/_video.py:3131` `def tf(x, y)` -- Diagram to frame coordinates.
- `tf` (function) `readmenator/_video.py:3229` `def tf(x, y)` -- Diagram to frame coordinates around the moving focus.

## readmenator/_viewer_ui.py
Depends on: `readmenator/_project_config.py`
Imported by: `readmenator/_bundlegraph.py`, `readmenator/_diagrams.py`, `readmenator/_flowpage.py`, `readmenator/_forcegraph.py`, `tests/test_project_config.py`
- `viewer_json` (function) `readmenator/_viewer_ui.py:272` `def viewer_json(config)` -- Serialize the viewer + branding subset of Config for embedding in pages.
- `branding_style` (function) `readmenator/_viewer_ui.py:318` `def branding_style(config)` -- Return a style element overriding accent colors from branding.
- `home_anchor` (function) `readmenator/_viewer_ui.py:333` `def home_anchor(config)` -- Return a home icon link to the configured maps home URL.
- `project_links` (function) `readmenator/_viewer_ui.py:356` `def project_links(config)` -- Return validated project link pills for footers and heroes.
- `modal_html` (function) `readmenator/_viewer_ui.py:380` `def modal_html()` -- Return the Config modal + scrim markup shared by every page.
- `modal_script` (function) `readmenator/_viewer_ui.py:403` `def modal_script(config)` -- Return the modal boot script with schema + viewer defaults injected.
- `config_button_markup` (function) `readmenator/_viewer_ui.py:419` `def config_button_markup()` -- Return the native Config toolbar button opening the shared modal.

## readmenator/_walk.py
Imported by: `readmenator/_scanner.py`, `readmenator/_security.py`
- `walk_files` (function) `readmenator/_walk.py:16` `def walk_files(root, ignored_names, skip_directory)` -- List the files under *root* without entering ignored directories.

## readmenator/_watcher.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_app.py`
- `DirectoryWatcher.__init__` (method) `readmenator/_watcher.py:29` `def __init__(self, root, config, callback, interval_seconds)` -- Initialise the watcher for a project root.
- `DirectoryWatcher.start` (method) `readmenator/_watcher.py:80` `def start(self)` -- Start watching the directory (blocking).
- `DirectoryWatcher.stop` (method) `readmenator/_watcher.py:97` `def stop(self)` -- Stop watching.

## readmenator/_wiki.py
Depends on: `readmenator/_analyzer.py`, `readmenator/_config.py`, `readmenator/_models.py`, `readmenator/_purpose.py`, `readmenator/_security.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_wiki.py`
- `existing_ids` (function) `readmenator/_wiki.py:62` `def existing_ids(connections)` -- Return community id pairs already linked, to avoid duplicate edges.
- `WikiGenerator.__init__` (method) `readmenator/_wiki.py:89` `def __init__(self, config)` -- Store configuration for wiki output limits and paths.
- `WikiGenerator.generate` (method) `readmenator/_wiki.py:94` `def generate(self, nodes, edges, resolved_edges, analysis, layers, findings, analysis_v2, project_root)` -- Write all wiki files and return the output directory path.
- `WikiGenerator.lint` (method) `readmenator/_wiki.py:219` `def lint(self, project_root)` -- Check wiki health and return a list of issue descriptions.
- `dominant` (function) `readmenator/_wiki.py:428` `def dominant(ids, key)`

## readmenator/_yaralite.py
Imported by: `readmenator/_app.py`, `tests/test_interactive_graph.py`
- `YaraLiteRule.tier` (method) `readmenator/_yaralite.py:42` `def tier(self)` -- Return the rule tier from meta or name prefix.
- `parse_yaralite_rules` (function) `readmenator/_yaralite.py:76` `def parse_yaralite_rules(rules_text)` -- Parse YARA-lite rules text into rules and error messages.
- `run_yaralite_rules` (function) `readmenator/_yaralite.py:112` `def run_yaralite_rules(text, rules)` -- Run parsed rules against a scan-text blob.
- `validate_yaralite_rules` (function) `readmenator/_yaralite.py:139` `def validate_yaralite_rules(rules_text)` -- Validate rules text and summarize tier counts.
- `replace_group` (function) `readmenator/_yaralite.py:270` `def replace_group(match)` -- Replace an N-of group with its boolean outcome.
- `replace_identifier` (function) `readmenator/_yaralite.py:292` `def replace_identifier(match)` -- Replace a string identifier with its hit boolean.

## readmenator/parsers/__init__.py
Depends on: `readmenator/_config.py`, `readmenator/parsers/_assembly.py`, `readmenator/parsers/_base.py`, `readmenator/parsers/_c.py`, `readmenator/parsers/_csharp.py`, `readmenator/parsers/_dart.py`, `readmenator/parsers/_elixir.py`, `readmenator/parsers/_gdscript.py`, `readmenator/parsers/_go.py`, `readmenator/parsers/_java.py`, `readmenator/parsers/_javascript.py`, `readmenator/parsers/_kotlin.py`, `readmenator/parsers/_lua.py`, `readmenator/parsers/_nim.py`, `readmenator/parsers/_php.py`, `readmenator/parsers/_python.py`, `readmenator/parsers/_ruby.py`, `readmenator/parsers/_rust.py`, `readmenator/parsers/_scala.py`, `readmenator/parsers/_shell.py`, `readmenator/parsers/_swift.py`
Imported by: `readmenator/_scanner.py`, `tests/test_parsers.py`, `tests/test_parsers_new.py`
- `create_parser` (function) `readmenator/parsers/__init__.py:70` `def create_parser(extension, filename, config)` -- Factory: return a parser instance for the given file extension.

## readmenator/parsers/_base.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/parsers/__init__.py`, `readmenator/parsers/_assembly.py`, `readmenator/parsers/_c.py`, `readmenator/parsers/_csharp.py`, `readmenator/parsers/_dart.py`, `readmenator/parsers/_elixir.py`, `readmenator/parsers/_gdscript.py`, `readmenator/parsers/_go.py`, `readmenator/parsers/_java.py`, `readmenator/parsers/_javascript.py`, `readmenator/parsers/_kotlin.py`, `readmenator/parsers/_lua.py`, `readmenator/parsers/_nim.py`, `readmenator/parsers/_php.py`, `readmenator/parsers/_python.py`, `readmenator/parsers/_ruby.py`, `readmenator/parsers/_rust.py`, `readmenator/parsers/_scala.py`, `readmenator/parsers/_shell.py`, `readmenator/parsers/_swift.py`
- `LanguageParser.__init__` (method) `readmenator/parsers/_base.py:21` `def __init__(self, filename, config)` -- Initialise the parser with a file path and application config.
- `LanguageParser.parse` (method) `readmenator/parsers/_base.py:36` `def parse(self, content)` -- Parse *content* and populate symbol/import lists.

## readmenator_orchestrator.py
- `GitHubClient.__init__` (method) `readmenator_orchestrator.py:84` `def __init__(self, config)`
- `GitHubClient.list_repos` (method) `readmenator_orchestrator.py:124` `def list_repos(self)`
- `GitHubClient.close_existing_prs` (method) `readmenator_orchestrator.py:136` `def close_existing_prs(self, repo)`
- `GitHubClient.delete_remote_branch` (method) `readmenator_orchestrator.py:164` `def delete_remote_branch(self, repo)`
- `GitHubClient.create_pr` (method) `readmenator_orchestrator.py:176` `def create_pr(self, repo, default_branch, timestamp)`
- `RepositoryProcessor.__init__` (method) `readmenator_orchestrator.py:198` `def __init__(self, config, github_client)`
- `RepositoryProcessor.process` (method) `readmenator_orchestrator.py:202` `def process(self, repo)`
- `Orchestrator.__init__` (method) `readmenator_orchestrator.py:367` `def __init__(self, config)`
- `Orchestrator.run` (method) `readmenator_orchestrator.py:372` `def run(self, dry_run, only_repo)`
- `TestOrchestrator.setUp` (method) `readmenator_orchestrator.py:422` `def setUp(self)`
- `TestOrchestrator.tearDown` (method) `readmenator_orchestrator.py:426` `def tearDown(self)`
- `TestOrchestrator.test_config_immutability` (method) `readmenator_orchestrator.py:429` `def test_config_immutability(self)`
- `TestOrchestrator.test_config_defaults` (method) `readmenator_orchestrator.py:433` `def test_config_defaults(self)`
- `TestOrchestrator.test_rebuild_command_includes_full_concept_layer` (method) `readmenator_orchestrator.py:441` `def test_rebuild_command_includes_full_concept_layer(self)` -- The orchestrator must force a full rebuild with all improvements.
- `TestOrchestrator.test_pr_body_mentions_concept_layer` (method) `readmenator_orchestrator.py:452` `def test_pr_body_mentions_concept_layer(self)`
- `TestOrchestrator.test_skip_repos_logic` (method) `readmenator_orchestrator.py:458` `def test_skip_repos_logic(self)`
- `TestOrchestrator.test_repo_name_validation` (method) `readmenator_orchestrator.py:462` `def test_repo_name_validation(self)`
- `TestOrchestrator.test_branch_name_validation` (method) `readmenator_orchestrator.py:472` `def test_branch_name_validation(self)`
- `parse_arguments` (function) `readmenator_orchestrator.py:481` `def parse_arguments()`
- `main` (function) `readmenator_orchestrator.py:498` `def main()`

