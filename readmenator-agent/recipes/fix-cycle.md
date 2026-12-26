# Recipe: Fix a Dependency Cycle

Target cycle: `readmenator/__init__.py` -> `readmenator/_app.py` -> `readmenator/_bundlegraph.py` -> `readmenator/_forcegraph.py` -> `readmenator/_graphlayout.py` -> `readmenator/__init__.py`

1. Read the imports between these files: `grep -n '^import\|^from\|#include' readmenator/__init__.py`, `grep -n '^import\|^from\|#include' readmenator/_app.py`, `grep -n '^import\|^from\|#include' readmenator/_bundlegraph.py`, `grep -n '^import\|^from\|#include' readmenator/_forcegraph.py`, `grep -n '^import\|^from\|#include' readmenator/_graphlayout.py`
2. Move the shared symbols into a new leaf module both sides import
3. Verify: `readmenator . && grep -c 'Dependency Cycles' readmenator-agent/GOTCHAS.md`
