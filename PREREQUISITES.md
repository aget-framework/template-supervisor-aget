# Prerequisites

## System Requirements
- Python 3.8+
- Git 2.0+
- Bash shell (zsh/bash)
- 100MB free disk space

## Python Dependencies
The tests need `pytest`, and the script that makes a new agent needs PyYAML. Once:

```bash
python3 -m venv ~/.venvs/aget
source ~/.venvs/aget/bin/activate
python3 -m pip install pytest pyyaml
```

In every new terminal window, run the `source` line again first.

## Quick Verification
```bash
python3 --version
git --version
echo $SHELL
```
Expected: Python 3.8 or later, Git 2.0 or later, and bash or zsh.

## Full Validation
Run the validation script after setup:
```bash
./validate.sh
```

## Platform Notes
- **macOS**: All requirements typically pre-installed
- **Linux**: May need to install python3
- **Windows**: Use WSL2 or Git Bash

---
*Last updated: 2025-09-27*