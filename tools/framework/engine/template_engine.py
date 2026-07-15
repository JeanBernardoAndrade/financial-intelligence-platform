import logging
import shutil
from pathlib import Path
from typing import Any, Dict, List

try:
    import jinja2
    from jinja2 import Environment, FileSystemLoader, meta
except ImportError:
    raise ImportError("Jinja2 is required for the Template Engine. Run: pip install jinja2")

try:
    from tools.framework.base.base_template import BaseTemplate
except ImportError:
    class BaseTemplate:
        pass

logger = logging.getLogger("TemplateEngine")

class TemplateEngine(BaseTemplate):
    """
    Advanced Template Engine for the Engineering Automation SDK.
    Uses Jinja2 for rich templating capabilities.
    """
    def __init__(self, templates_dir: str = "tools/templates"):
        self.templates_dir = Path(templates_dir).resolve()
        if not self.templates_dir.exists():
            self.templates_dir.mkdir(parents=True, exist_ok=True)
        self._env = Environment(loader=FileSystemLoader(str(self.templates_dir)))

    def load(self, template_name: str) -> jinja2.Template:
        """Load a template by its relative path (e.g., 'python/class.tpl')."""
        return self._env.get_template(template_name)

    def render(self, template_name: str, context: Dict[str, Any]) -> str:
        """Render a template into a string using the provided context."""
        template = self.load(template_name)
        return template.render(**context)

    def render_to_file(self, template_name: str, destination: str, context: Dict[str, Any]) -> bool:
        """Render a template directly to a destination file."""
        content = self.render(template_name, context)
        dest_path = Path(destination)
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        dest_path.write_text(content, encoding="utf-8")
        logger.info(f"Rendered {template_name} to {destination}")
        return True

    def exists(self, template_name: str) -> bool:
        """Check if a template exists."""
        try:
            self._env.get_template(template_name)
            return True
        except jinja2.TemplateNotFound:
            return False

    def list_templates(self, category: str = None) -> List[str]:
        """List all available templates, optionally filtered by category."""
        templates = self._env.list_templates()
        if category:
            templates = [t for t in templates if t.startswith(f"{category}/")]
        return templates

    def template_categories(self) -> List[str]:
        """List all available template categories (directories)."""
        return [d.name for d in self.templates_dir.iterdir() if d.is_dir()]

    def validate(self, template_name: str, context: Dict[str, Any] = None) -> bool:
        """Validate template syntax and optionally check for missing variables."""
        try:
            source, _, _ = self._env.loader.get_source(self._env, template_name)
            ast = self._env.parse(source)

            if context is not None:
                variables = meta.find_undeclared_variables(ast)
                missing = [var for var in variables if var not in context]
                if missing:
                    logger.error(f"Missing context variables for {template_name}: {missing}")
                    return False
            return True
        except Exception as e:
            logger.error(f"Validation failed for {template_name}: {str(e)}")
            return False

    def copy(self, template_name: str, destination: str) -> bool:
        """Copy a raw template file without rendering."""
        src = self.templates_dir / template_name
        dest = Path(destination)
        if not src.exists():
            return False
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        return True

    def preview(self, template_name: str, context: Dict[str, Any]) -> str:
        """Alias for render, used to preview output before writing."""
        return self.render(template_name, context)

