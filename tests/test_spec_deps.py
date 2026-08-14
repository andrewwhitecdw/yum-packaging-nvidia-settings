import re
from pathlib import Path

SPEC = Path(__file__).resolve().parents[1] / "nvidia-settings.spec"


def _version_tuple(v):
    return tuple(int(x) for x in v.split("."))


def test_vdpau_runtime_not_lower_than_buildtime():
    text = SPEC.read_text()
    header, _, _ = text.partition("%prep")
    lines = [line.strip() for line in header.splitlines()]

    build_line = next(line for line in lines
                      if line.startswith("BuildRequires:") and "libvdpau-devel" in line)
    run_line = next(line for line in lines
                    if line.startswith("Requires:") and "libvdpau" in line and "libvdpau-devel" not in line)

    build_ver = re.search(r">=\s*(\S+)", build_line).group(1)
    run_ver = re.search(r">=\s*(\S+)", run_line).group(1)

    assert _version_tuple(run_ver) >= _version_tuple(build_ver), (
        f"runtime libvdpau ({run_ver}) < build-time libvdpau-devel ({build_ver})"
    )

