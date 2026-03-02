import json
import os
from pathlib import Path

import pytest

from bot_export_helpers import safe_path_resolve

BASE_DIR = "./lex-export/LexBot/BotLocales/en_US/Intents"


def collect_intents() -> list[str]:
    base_path = Path(BASE_DIR).resolve()
    if not base_path.exists() or not base_path.is_dir():
        return []
    
    intents: list[str] = []
    for root, _, files in os.walk(base_path):
        if "FallbackIntent" in root:  # Skip if "FallbackIntent" is in the path
            continue
        if "Intent.json" in files:
            root_path = Path(root).resolve()
            try:
                # Validate the intent.json path using safe_path_resolve
                intent_json_path = safe_path_resolve(str(base_path), str(root_path.relative_to(base_path) / "Intent.json"))
                intent_json = Path(intent_json_path)
                if intent_json.exists() and intent_json.is_file():
                    intents.append(str(intent_json))
            except (ValueError, OSError):
                # Skip invalid paths
                continue
    return intents


@pytest.mark.parametrize("intent", collect_intents())
def test_intent_has_sample_utterances(intent: str):
    with open(intent, "r") as file:
        data = json.load(file)
        assert "sampleUtterances" in data, f"'sampleUtterances' not found in {intent}"


@pytest.mark.parametrize("intent", collect_intents())
def test_sample_utterances_not_null(intent: str):
    # Skip if intent contains "Flight_Change_Reshop" in the path
    with open(intent, "r") as file:
        data = json.load(file)
        assert data["sampleUtterances"] is not None, (
            f"'sampleUtterances' is None in {intent}"
        )


@pytest.mark.parametrize("intent", collect_intents())
def test_sample_utterances_has_at_least_3_items(intent: str):
    # Skip if intent contains "Flight_Change_Reshop" in the path
    if "Flight_Change_Reshop" in intent:
        pytest.skip("Skipping Flight_Change_Reshop")
    with open(intent, "r") as file:
        data = json.load(file)
        assert len(data["sampleUtterances"]) >= 3, (
            f"'sampleUtterances' has less than 3 items in {intent}"
        )
