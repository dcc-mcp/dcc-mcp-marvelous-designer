# dcc-mcp-marvelous-designer

Typed garment operations for Marvelous Designer, using DCC-MCP Core discovery,
execution and lifecycle. Initial integration targets the documented 2025 Python
API; **no licensed host or engine acceptance has been completed**.

## Install and enable

The official `dccmcp` CLI is the standard installation and activation path.
Install it from the [DCC-MCP CLI distribution](https://github.com/dcc-mcp/dcc-mcp-cli).
Older installations may provide `dcc-mcp-cli` as a compatibility alias; use the
same arguments with whichever name is available. Review the installer before
running it, then confirm the executable:

```sh
curl -fL https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.sh -o install-cli.sh
cat install-cli.sh
sh ./install-cli.sh
dccmcp --version
```

```powershell
Invoke-WebRequest https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.ps1 -OutFile .\install-cli.ps1
Get-Content -Raw .\install-cli.ps1
& .\install-cli.ps1
dccmcp --version
```

Windows users can also use `winget install --id DccMcp.DccMcpCli --exact`;
macOS users can use `brew tap dcc-mcp/tap && brew install dccmcp`. See the CLI
repository for release assets and platform details.

This adapter has no official marketplace entry, PyPI release or catalog entry
yet, so the CLI cannot install it from a catalog. Install it from a source
checkout into the host Python environment, using the interpreter that hosts the
licensed Marvelous Designer integration:

```sh
# From the repository root:
python -m pip install .
```

That registers the `marvelous_designer` adapter entry point. The `dccmcp` CLI
discovers and controls running adapters; it does not install this unpublished
package. Enable the host bootstrap below so the sidecar self-registers, then
discover the exact host instance, load a bundled skill and invoke typed tools:

```sh
dccmcp list
dccmcp load-skill marvelous-project --dcc-type marvelous_designer
dccmcp mcp initialize --url http://127.0.0.1:9765/mcp
dccmcp mcp tools list --url http://127.0.0.1:9765/mcp
```

The endpoint in that command is an example; use the endpoint reported by
`dccmcp list` for the exact host instance. The adapter itself still requires a
licensed host and a verified host-thread bootstrap, as described below.

## Supported API contracts

- Read API availability and paginated pattern information.
- Import ZPRJ without the general import dialog; this replaces the current project.
- Create a rectangular pattern and verify the pattern count.
- Simulate 1–30 synchronous steps. The documented API has no verified interrupt
  operation. A timeout is not proof simulation stopped; do not retry blindly.
- Save to a new ZPRJ; export OBJ, FBX or offline Alembic into an empty directory.
- Hash and check the actual returned nonempty artifacts, restricted to configured roots.

The adapter adds no arbitrary Python, shell, HTTP proxy, login, activation or UI input.
API presence does not prove a license is available. No vendor files are bundled.

## Host bootstrap

Install the package and a compatible official Core wheel in the host Python
environment only after operator authorization. Register a Python plugin in the
Marvelous Designer Plugin Manager, or use its Python editor. On the host main
thread:

```python
from dcc_mcp_marvelous_designer.qt_bootstrap import start
server = start(roots=["C:/garment-project"], dcc_version="YOUR_ACTUAL_VERSION")
```

This optional bootstrap only reuses an **already loaded** PySide2/PySide6 binding
with a live Qt application. Its availability in Marvelous Designer is unverified.
It refuses unsupported hosts instead of loading another Qt ABI or calling host
APIs on workers. If absent, `server.start_server(roots, dispatcher, ...)` requires
a verified host-thread dispatcher. Do not use an inline dispatcher for GUI calls.
Stop with `qt_bootstrap.stop()` before unloading. Core owns registration and the
OS-assigned endpoint. Discover with `dccmcp list`, then search/load the
`marvelous-project` and `marvelous-garment` skills for that exact instance.

## Validation

```shell
python -m pytest
python -m build
```

Tests use deterministic host doubles and prove adapter contracts, not cloth
physics, host integration, Unreal or Unity compatibility. See
[acceptance](docs/acceptance.md) for the required live chain and gaps.

## Sources

[Official API](https://developer.marvelousdesigner.com/list.html),
[option types](https://developer.marvelousdesigner.com/optiontype.html),
[simulation examples](https://developer.marvelousdesigner.com/scenario.html),
[plugin registration](https://developer.marvelousdesigner.com/register.html).

Independent integration; not affiliated with or endorsed by the software vendor.
