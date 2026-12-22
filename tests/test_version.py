import re

import rapikan


def test_version_is_semver():
    assert re.fullmatch(r"\d+\.\d+\.\d+", rapikan.__version__)


def test_changelog_mentions_current_version():
    from pathlib import Path

    changelog = Path(__file__).parent.parent / "CHANGELOG.md"
    assert f"## [{rapikan.__version__}]" in changelog.read_text(encoding="utf-8")
