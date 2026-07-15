import logging
import time
from pathlib import Path
from tools.framework.base.base_generator import BaseGenerator
from tools.framework.engine.template_engine import TemplateEngine
from tools.framework.factory.feature_context import FeatureContext
from tools.framework.models.execution_report import ExecutionReport

logger = logging.getLogger("FeatureFactory")

class FeatureFactory(BaseGenerator):
    def __init__(self, context: FeatureContext):
        self.context = context
        self.template_engine = TemplateEngine()
        self.metrics = ExecutionReport()
        self.start_time = time.time()

    def _safe_write(self, path: Path, content: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_text(content, encoding="utf-8")
            self.metrics.files_created += 1
        else:
            self.metrics.files_skipped += 1

    def execute(self) -> ExecutionReport:
        logger.info(f"Generating feature: {self.context.metadata.id}")

        # Setup Paths
        safe_name = self.context.metadata.name.lower().replace(' ', '_')
        feature_dir = self.context.output_folder / f"{self.context.metadata.id}_{safe_name}"
        feature_dir.mkdir(parents=True, exist_ok=True)
        self.metrics.directories_created += 1

        self._safe_write(feature_dir / "__init__.py", '"""Feature Module."""\n')

        # Generate Generator Script using Template
        gen_path = feature_dir / f"generator.py"
        gen_context = {"class_name": f"Feature{self.context.metadata.id}"}
        if self.template_engine.exists("python/generator.tpl"):
            gen_content = self.template_engine.render("python/generator.tpl", gen_context)
            self._safe_write(gen_path, gen_content)

        # Generate README using Template
        readme_path = feature_dir / "README.md"
        readme_context = {
            "feature_name": self.context.metadata.name,
            "status": self.context.metadata.status,
            "description": self.context.metadata.description
        }
        if self.template_engine.exists("markdown/FEATURE.tpl"):
            readme_content = self.template_engine.render("markdown/FEATURE.tpl", readme_context)
            self._safe_write(readme_path, readme_content)

        # Generate Unit Tests using Template
        test_dir = Path("tests/generators") / self.context.metadata.category
        test_dir.mkdir(parents=True, exist_ok=True)
        test_path = test_dir / f"test_{self.context.metadata.id.lower()}.py"
        test_context = {"class_name": f"Feature{self.context.metadata.id}"}
        if self.template_engine.exists("python/test.tpl"):
            test_content = self.template_engine.render("python/test.tpl", test_context)
            self._safe_write(test_path, test_content)

        self._update_manifest()
        self._update_registry()

        self.metrics.start_time = self.start_time # hack to calculate correct duration
        return self.metrics

    def _update_manifest(self) -> None:
        manifest_path = Path("tools/generators/manifest.yaml")
        if not manifest_path.exists():
            return
        lines = manifest_path.read_text(encoding="utf-8").splitlines()
        cat = self.context.metadata.category
        out_lines = []
        in_cat = False
        inserted = False

        for line in lines:
            if line.strip() == f"{cat}:":
                in_cat = True
                out_lines.append(line)
            elif in_cat and not line.startswith("  -") and line.strip() != "":
                if not inserted:
                    out_lines.append(f"  - {self.context.metadata.id}")
                    inserted = True
                in_cat = False
                out_lines.append(line)
            else:
                out_lines.append(line)

        if in_cat and not inserted:
            out_lines.append(f"  - {self.context.metadata.id}")

        manifest_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")

    def _update_registry(self) -> None:
        registry_path = Path("tools/generators/registry.yaml")
        if not registry_path.exists():
            return
        entry = f"\n{self.context.metadata.id}:\n  name: {self.context.metadata.name}\n  status: {self.context.metadata.status}\n  version: {self.context.metadata.version}\n"
        with open(registry_path, "a", encoding="utf-8") as f:
            f.write(entry)

