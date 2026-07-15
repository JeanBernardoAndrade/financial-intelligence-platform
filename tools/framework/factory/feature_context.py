from dataclasses import dataclass
from typing import List
from pathlib import Path
from tools.framework.factory.feature_metadata import FeatureMetadata

@dataclass
class FeatureContext:
    metadata: FeatureMetadata
    epic: str
    tags: List[str]
    output_folder: Path

