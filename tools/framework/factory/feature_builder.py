from pathlib import Path
from typing import List
from tools.framework.factory.feature_context import FeatureContext
from tools.framework.factory.feature_metadata import FeatureMetadata

class FeatureBuilder:
    def __init__(self):
        self._id = ""
        self._name = ""
        self._version = "1.0"
        self._author = ""
        self._release = "1.0.0"
        self._category = "foundation"
        self._description = ""
        self._dependencies: List[str] = []
        self._epic = ""
        self._tags: List[str] = []

    def set_id(self, val: str) -> 'FeatureBuilder': self._id = val; return self
    def set_name(self, val: str) -> 'FeatureBuilder': self._name = val; return self
    def set_version(self, val: str) -> 'FeatureBuilder': self._version = val; return self
    def set_author(self, val: str) -> 'FeatureBuilder': self._author = val; return self
    def set_release(self, val: str) -> 'FeatureBuilder': self._release = val; return self
    def set_category(self, val: str) -> 'FeatureBuilder': self._category = val; return self
    def set_description(self, val: str) -> 'FeatureBuilder': self._description = val; return self
    def add_dependency(self, val: str) -> 'FeatureBuilder': self._dependencies.append(val); return self
    def set_epic(self, val: str) -> 'FeatureBuilder': self._epic = val; return self
    def add_tag(self, val: str) -> 'FeatureBuilder': self._tags.append(val); return self

    def build(self) -> FeatureContext:
        meta = FeatureMetadata(
            id=self._id, name=self._name, version=self._version,
            author=self._author, release=self._release,
            category=self._category, description=self._description,
            dependencies=self._dependencies
        )
        out_dir = Path("tools/generators") / self._category.lower()
        return FeatureContext(metadata=meta, epic=self._epic, tags=self._tags, output_folder=out_dir)

