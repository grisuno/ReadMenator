# readmenator: _pipeline

readmenator: _pipeline groups 25 files (py) around ReadmeInjector, __init__, inject, _extract_current_injection, _remove_old_injection. Injects KNOWLEDGE_BASE.md references into AI agent instruction files.

```mermaid
graph LR
    readmenator["readmenator"]
    tests["tests"]
    tests -- "calls into" --> readmenator
```

## readmenator (3.1)

readmenator groups 13 files (py) around ReadmeInjector, __init__, inject, _extract_current_injection, _remove_old_injection. Injects KNOWLEDGE_BASE.md references into AI agent instruction files.

## tests (3.2)

tests groups 12 files (py) around TestAgentInjectorInjectBehavior, setUp, tearDown, test_inject_into_agents_md_adds_kb_link, test_inject_into_claude_md_adds_kb_link. Contract tests for AI agent file injection.

**Files**:

- readmenator/_agent_injector.py
- readmenator/_analyzer.py
- readmenator/_hebbian.py
- readmenator/_memory.py
- readmenator/_pipeline.py
- readmenator/_progress.py
- readmenator/_readme_injector.py
- readmenator/_scanner.py
- readmenator/_security.py
- readmenator/_skill_installer.py
- readmenator/_taint.py
- readmenator/_walk.py
- readmenator/_wiki.py
- tests/test_agent_injector.py
- tests/test_agent_output.py
- tests/test_analyzer.py
- tests/test_hebbian.py
- tests/test_memory.py
- tests/test_progress.py
- tests/test_readme_injector.py
- tests/test_scanner.py
- tests/test_security.py
- tests/test_taint.py
- tests/test_taint_bdd.py
- tests/test_wiki.py
