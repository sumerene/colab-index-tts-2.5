import ast
import json
import types
import unittest
from pathlib import Path

NB = json.loads((Path(__file__).resolve().parents[1] / "IndexTTS-2.5-T4.ipynb").read_text())
CODE = ["".join(cell["source"]) for cell in NB["cells"] if cell["cell_type"] == "code"]


class NotebookTest(unittest.TestCase):
    def test_metadata_and_no_outputs(self):
        metadata = NB["metadata"]
        self.assertEqual(metadata["gpuType"], "T4")
        self.assertEqual(metadata["colab"]["gpuType"], "T4")
        self.assertEqual(metadata["colab"]["provenance"], [])
        self.assertEqual(len(CODE), 4)
        for cell in NB["cells"]:
            if cell["cell_type"] == "code":
                self.assertIsNone(cell["execution_count"])
                self.assertEqual(cell["outputs"], [])
                compile("".join(cell["source"]), cell["id"], "exec")

    def test_gpu_guard(self):
        source = ast.parse(CODE[0])
        guard = next(x for x in source.body if isinstance(x, ast.FunctionDef) and x.name == "require_t4")
        for available, name, gib, ok in [
            (True, "Tesla T4", 14.6, True),
            (False, "Tesla T4", 14.6, False),
            (True, "NVIDIA A100", 40, False),
            (True, "NVIDIA L4", 24, False),
            (True, "Test T400", 14.6, False),
            (True, "Tesla T4", 8, False),
        ]:
            with self.subTest(available=available, gpu=name, vram=gib):
                fake = types.SimpleNamespace(
                    is_available=lambda: available,
                    get_device_name=lambda _: name,
                    get_device_properties=lambda _: types.SimpleNamespace(total_memory=int(gib*1024**3)),
                )
                env = {"torch": types.SimpleNamespace(cuda=fake)}
                exec(compile(ast.Module(body=[guard], type_ignores=[]), "<t4-guard>", "exec"), env)
                if ok:
                    self.assertEqual(env["require_t4"]()[0], name)
                else:
                    with self.assertRaises(RuntimeError):
                        env["require_t4"]()

    def test_t4_check_and_private_proxy(self):
        for src in CODE[1:]:
            self.assertLess(src.index("require_t4()"), src.index("import "))
        self.assertIn("google.colab.kernel.proxyPort", CODE[3])
        self.assertIn("127.0.0.1", CODE[3])
        self.assertIn("t4-non-bf16-v1", CODE[3])
        self.assertNotIn("share=True", CODE[3])
        self.assertNotIn("drive.mount", "".join(CODE))


if __name__ == "__main__":
    unittest.main()
