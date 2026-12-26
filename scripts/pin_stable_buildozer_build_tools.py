import site
import sysconfig
from pathlib import Path


search_roots = [
    Path(path)
    for path in [sysconfig.get_path("purelib"), sysconfig.get_path("platlib"), *site.getsitepackages()]
]
module_paths = [
    root / "buildozer" / "targets" / "android.py"
    for root in search_roots
    if (root / "buildozer" / "targets" / "android.py").is_file()
]
if not module_paths:
    raise RuntimeError("Could not locate the Buildozer Android target module")

module_path = module_paths[0]
source = module_path.read_text()
old = "            build_tools_versions.append(parse(version))\n"
new = (
    "            parsed_version = parse(version)\n"
    "            if not parsed_version.is_prerelease:\n"
    "                build_tools_versions.append(parsed_version)\n"
)

if new in source:
    module_path.write_text(source)
else:
    if old not in source:
        raise RuntimeError(
            "Buildozer SDK package selection changed; stable build-tools patch did not apply"
        )
    module_path.write_text(source.replace(old, new, 1))
