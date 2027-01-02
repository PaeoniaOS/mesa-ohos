# SPDX-License-Identifier: MIT
"""Offline unit and boundary tests for PaeoniaOS/mesa-ohos (PEP 420, -O safe)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import apply_patches  # noqa: E402
import render_cross_file  # noqa: E402
import verify_mesa_ohos  # noqa: E402


def _make_minimal_valid_repo(root: Path) -> None:
    (root / "LICENSES").mkdir(parents=True)
    (root / "icd").mkdir(parents=True)
    (root / "scripts" / "cross").mkdir(parents=True)
    (root / "LICENSE").write_text("MIT License\n", encoding="utf-8")
    (root / "NOTICE").write_text("Notice\n", encoding="utf-8")
    (root / "LICENSES" / "MIT.txt").write_text("MIT\n", encoding="utf-8")
    (root / "LICENSES" / "BSD-3-Clause.txt").write_text("BSD-3-Clause\n", encoding="utf-8")
    (root / "icd" / "icd.schema.json").write_text("{}", encoding="utf-8")
    (root / "icd" / "demo_icd.aarch64.json").write_text(
        json.dumps({
            "file_format_version": "1.0.1",
            "ICD": {
                "library_path": "/vendor/lib64/libvulkan_demo.so",
                "api_version": "1.3.0",
                "library_arch": "64",
            },
        }),
        encoding="utf-8",
    )
    (root / "scripts" / "cross" / "demo.ini").write_text(
        "# SPDX-License-Identifier: MIT\n[properties]\nsys_root = '@OHOS_SYSROOT@'\n",
        encoding="utf-8",
    )


class TestMesaOhosRepo(unittest.TestCase):
    def test_full_repository_passes_verify(self) -> None:
        errors = verify_mesa_ohos.verify_repo(REPO_ROOT)
        self.assertEqual(errors, [], f"Repository verification failed: {errors}")

    def test_cross_file_rendering_substitutes_all_placeholders(self) -> None:
        tmpl_path = REPO_ROOT / "scripts" / "cross" / "aarch64-linux-ohos-clang.ini"
        tmpl = tmpl_path.read_text(encoding="utf-8")
        keys = render_cross_file.extract_placeholders(tmpl)
        self.assertIn("OHOS_NDK_ROOT", keys)
        self.assertIn("OHOS_SYSROOT", keys)
        rendered = render_cross_file.render_template(
            tmpl, {k: f"/opt/ci/{k.lower()}" for k in keys}
        )
        self.assertEqual(render_cross_file.extract_placeholders(rendered), [])
        self.assertIn("sys_root = '/opt/ci/ohos_sysroot'", rendered)

    def test_cross_file_rejects_missing_placeholder_and_injection(self) -> None:
        tmpl = "# SPDX-License-Identifier: MIT\n[properties]\nsys_root = '@OHOS_SYSROOT@'\n"
        with self.assertRaises(render_cross_file.CrossFileError):
            render_cross_file.render_template(tmpl, {})
        with self.assertRaises(render_cross_file.CrossFileError):
            render_cross_file.render_template(tmpl, {"OHOS_SYSROOT": "/opt/a'\n[evil]"})

    def test_apply_patches_validates_all_repo_series(self) -> None:
        for rel, base in (
            ("panvk/patches/series", REPO_ROOT / "panvk" / "patches"),
            ("panvk/patches/local/series", REPO_ROOT / "panvk" / "patches" / "local"),
            ("panvk/angle-on-panvk/patches/series", REPO_ROOT / "panvk" / "angle-on-panvk" / "patches"),
            ("wsi-ohos/patches/series", REPO_ROOT),
        ):
            stats = apply_patches.validate_series(REPO_ROOT / rel, relative_to=base)
            self.assertGreater(len(stats), 0, f"Empty series: {rel}")

    def test_negative_corrupt_unified_diff_rejected(self) -> None:
        bad_patch = (
            "Subject: [PATCH] bad\n"
            "License: MIT\n"
            "---\n"
            "diff --git a/foo.c b/foo.c\n"
            "--- a/foo.c\n"
            "+++ b/foo.c\n"
            "@@ -1,3 +1,3 @@\n"
            " int a;\n"
            "-int b;\n"
            "+int c;\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.patch"
            p.write_text(bad_patch, encoding="utf-8")
            with self.assertRaises(apply_patches.PatchValidationError):
                apply_patches.validate_patch_file(p)

    def test_negative_series_traversal_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            s = Path(tmp) / "series"
            s.write_text("../escape.patch\n", encoding="utf-8")
            with self.assertRaises(apply_patches.PatchValidationError):
                apply_patches.validate_series(s)

    def test_negative_invalid_icd_json_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_valid_repo(root)
            (root / "icd" / "broken_icd.aarch64.json").write_text(
                json.dumps({"file_format_version": "bad", "ICD": {"library_path": "nope.txt"}}),
                encoding="utf-8",
            )
            errors = verify_mesa_ohos.verify_repo(root)
            self.assertTrue(any("icd_bad_format_version" in e for e in errors))
            self.assertTrue(any("icd_bad_library_path" in e for e in errors))

    def test_negative_host_home_path_leak_rejected(self) -> None:
        leaked_path = "/" + "home" + "/" + "alice" + "/workspace/mesa"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_valid_repo(root)
            (root / "README.md").write_text(f"path: {leaked_path}\n", encoding="utf-8")
            errors = verify_mesa_ohos.verify_repo(root)
            self.assertTrue(any("host_home_path_leak:README.md" == e for e in errors))

    def test_negative_missing_spdx_header_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_valid_repo(root)
            (root / "helper.py").write_text("print('no spdx')\n", encoding="utf-8")
            errors = verify_mesa_ohos.verify_repo(root)
            self.assertTrue(any("missing_spdx_header:helper.py" == e for e in errors))

    def test_negative_middle_dot_and_binary_rejected(self) -> None:
        dot = "\u00b7"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_valid_repo(root)
            (root / "README.zh-CN.md").write_text(f"A{dot}B\n", encoding="utf-8")
            (root / "fake.so").write_bytes(b"\x7fELF")
            errors = verify_mesa_ohos.verify_repo(root)
            self.assertTrue(any("forbidden_middle_dot:README.zh-CN.md" == e for e in errors))
            self.assertTrue(any("forbidden_binary_ext:fake.so" == e for e in errors))

    def test_negative_tested_recipe_without_patches_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_valid_repo(root)
            recipe = {
                "schema_version": 1,
                "id": "demo",
                "name": "Demo",
                "status": "tested",
                "validation_scope": "unit",
                "license": "MIT",
                "upstream": {
                    "name": "Demo",
                    "git_url": "https://example.org/demo.git",
                    "version": "1.0.0",
                    "base_commit": "0" * 40,
                },
                "build_system": "meson",
                "build_options": ["-Dbuildtype=release"],
                "patch_series": [],
                "expected_artifacts": ["libdemo.so"],
            }
            (root / "recipe.json").write_text(json.dumps(recipe), encoding="utf-8")
            errors = verify_mesa_ohos.verify_repo(root)
            self.assertTrue(any("recipe_tested_without_patches:recipe.json" == e for e in errors))


if __name__ == "__main__":
    unittest.main()
