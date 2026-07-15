import pytest
from tools.framework.factory.feature_builder import FeatureBuilder

def test_feature_builder_initialization():
    builder = FeatureBuilder()
    context = builder.set_id("DEV999").set_name("Test").build()
    assert context.metadata.id == "DEV999"
    assert context.metadata.name == "Test"

