from importlib.util import find_spec
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parents[1]

PATH_CHECKED_SCRIPTS = [
    REPO_ROOT / "03-data-analysis" / "lesson_01_loading_data.py",
    REPO_ROOT / "03-data-analysis" / "lesson_02_filtering_sorting.py",
    REPO_ROOT / "03-data-analysis" / "lesson_03_aggregations.py",
    REPO_ROOT / "03-data-analysis" / "lesson_04_data_cleaning.py",
    REPO_ROOT / "05-visualization" / "lesson_01_bar_charts.py",
    REPO_ROOT / "05-visualization" / "lesson_02_line_charts.py",
    REPO_ROOT / "05-visualization" / "lesson_03_pie_scatter.py",
    REPO_ROOT / "05-visualization" / "lesson_04_styling.py",
    REPO_ROOT / "07-capstone" / "03_project_template.py",
]


class LessonScriptPathTests(unittest.TestCase):
    def test_lesson_scripts_avoid_cwd_relative_data_paths(self):
        for script in PATH_CHECKED_SCRIPTS:
            text = script.read_text(encoding="utf-8")
            self.assertNotIn(
                '"../data/',
                text,
                f"{script.relative_to(REPO_ROOT)} still uses a CWD-relative ../data/ path",
            )
            self.assertNotIn(
                "'../data/",
                text,
                f"{script.relative_to(REPO_ROOT)} still uses a CWD-relative ../data/ path",
            )

    @unittest.skipUnless(find_spec("pandas") is not None, "pandas is not installed")
    def test_module_3_scripts_run_from_unrelated_working_directory(self):
        scripts = [
            REPO_ROOT / "03-data-analysis" / "lesson_01_loading_data.py",
            REPO_ROOT / "03-data-analysis" / "lesson_02_filtering_sorting.py",
            REPO_ROOT / "03-data-analysis" / "lesson_03_aggregations.py",
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            for script in scripts:
                completed = subprocess.run(
                    [sys.executable, str(script)],
                    cwd=temp_dir,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(
                    completed.returncode,
                    0,
                    f"{script.name} failed from {temp_dir}:\n{completed.stderr}",
                )
            self.assertEqual(list(temp_path.iterdir()), [])

    @unittest.skipUnless(
        find_spec("pandas") is not None and find_spec("matplotlib") is not None,
        "pandas and matplotlib are required",
    )
    def test_module_5_bar_charts_runs_from_unrelated_working_directory(self):
        script = REPO_ROOT / "05-visualization" / "lesson_01_bar_charts.py"
        output_dir = REPO_ROOT / "05-visualization" / "lesson_outputs"
        expected_files = [
            output_dir / "bar_chart_revenue_by_region.png",
            output_dir / "bar_chart_sales_by_product.png",
        ]
        existed_before = {path: path.exists() for path in expected_files}
        dir_existed_before = output_dir.exists()

        env = os.environ.copy()
        env["MPLBACKEND"] = "Agg"

        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                temp_path = Path(temp_dir)
                completed = subprocess.run(
                    [sys.executable, str(script)],
                    cwd=temp_dir,
                    env=env,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(
                    completed.returncode,
                    0,
                    f"{script.name} failed from {temp_dir}:\n{completed.stderr}",
                )
                self.assertEqual(list(temp_path.iterdir()), [])
                for path in expected_files:
                    self.assertTrue(path.exists(), f"Expected chart was not created: {path}")
        finally:
            for path, existed in existed_before.items():
                if not existed and path.exists():
                    path.unlink()
            if not dir_existed_before and output_dir.exists() and not any(output_dir.iterdir()):
                output_dir.rmdir()


if __name__ == "__main__":
    unittest.main()
