"""Keep the public install contract and Core baseline aligned."""

from pathlib import Path


def test_readme_documents_standard_cli_path():
    repository = Path(__file__).resolve().parents[1]
    readme = (repository / "README.md").read_text(encoding="utf-8")

    assert "## Install and enable" in readme
    for command in (
        "dccmcp --version",
        "dccmcp marketplace install dcc-mcp-marvelous-designer --reload",
        "dccmcp load-skill marvelous-project --dcc-type marvelous_designer",
        "dccmcp mcp tools list --url http://127.0.0.1:9765/mcp",
    ):
        assert command in readme
    assert "\ndccmcp list\n" in readme
    assert "list --dcc-type" not in readme


def test_core_baseline_is_current():
    repository = Path(__file__).resolve().parents[1]
    pyproject = (repository / "pyproject.toml").read_text(encoding="utf-8")

    assert 'dcc-mcp-core>=0.22.2,<1' in pyproject
    assert "dcc-mcp-core>=0.20.23" not in pyproject
