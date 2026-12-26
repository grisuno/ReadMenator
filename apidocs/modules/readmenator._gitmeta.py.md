# `readmenator._gitmeta`

> Source: [readmenator/_gitmeta.py:1](../../readmenator/_gitmeta.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Read-only git metadata for freshness stamps on generated documents.

Reads ``.git`` plumbing files directly (no subprocess, no network) so
agents can compare a generated MANIFEST against ``git rev-parse HEAD``
and know whether the knowledge base is stale before trusting it.

## Contents

- **Functions:** [`clean_git_env`](#clean_git_env), [`read_git_head`](#read_git_head)

## Functions

<a id="clean_git_env"></a>

### `clean_git_env`

`function` | [readmenator/_gitmeta.py:24](../../readmenator/_gitmeta.py#L24)

```python
def clean_git_env() -> Dict[str, str]
```

Return the environment for git calls without repository overrides.

An inherited ``GIT_DIR`` or ``GIT_INDEX_FILE`` (set inside hooks) could
otherwise point a command at another repository or index.

**Returns:** `Dict[str, str]` - Copy of the process environment, safe to pass to git.

---

<a id="read_git_head"></a>

### `read_git_head`

`function` | [readmenator/_gitmeta.py:101](../../readmenator/_gitmeta.py#L101)

```python
def read_git_head(project_root: str) -> Dict[str, str]
```

Return the current commit and branch of a project, when available.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Work tree root directory. |

**Returns:** `Dict[str, str]` - Mapping with ``commit`` and ``branch`` keys (empty strings when
unknown or not a git repository).

*Called by:* [`DocsBranchPublisher.active`](readmenator._docbranch.py.md#docsbranchpublisher-active), [`DocsBranchPublisher.commit`](readmenator._docbranch.py.md#docsbranchpublisher-commit), [`DocsQualityChecker.build_manifest`](readmenator._docscheck.py.md#docsqualitychecker-build_manifest), [`GitHubWikiPublisher.publish`](readmenator._gh_wiki.py.md#githubwikipublisher-publish), [`GitHubWikiPublisher.render`](readmenator._gh_wiki.py.md#githubwikipublisher-render), [`ProjectMemory.build`](readmenator._memory.py.md#projectmemory-build)

---
