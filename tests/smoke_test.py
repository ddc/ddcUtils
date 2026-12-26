"""Smoke test to verify the built package works correctly."""

from ddcUtils import ConfFileUtils, FileUtils, MiscUtils, Object, OsUtils, __version__

assert __version__, "Version should not be empty"
assert ConfFileUtils, "ConfFileUtils should be importable"
assert FileUtils, "FileUtils should be importable"
assert MiscUtils, "MiscUtils should be importable"
assert Object, "Object should be importable"
assert OsUtils, "OsUtils should be importable"

print(f"ddcUtils {'.'.join(map(str, __version__))} OK")
