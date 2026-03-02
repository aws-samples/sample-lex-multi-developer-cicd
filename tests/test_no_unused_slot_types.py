import json
import os
from pathlib import Path
from typing import Any

from bot_export_helpers import safe_path_resolve


def test_no_unused_slot_types():
    # We should NOT have unused slot types.  If we do, we should remove them.

    all_slot_types = get_all_slot_types()
    all_slots = get_all_slots()

    # For each slot type, check to see if it's name is used in any slots "slotTypeName" field
    list_of_unused_slot_types = []
    for slot_type_name, _ in all_slot_types.items():
        found = False
        for _, slot_data in all_slots.items():
            if slot_type_name == slot_data["slotTypeName"]:
                found = True
                break
        if not found:
            list_of_unused_slot_types.append(slot_type_name)

    # Now out of those unused slot types, lets check each all_slot_types to see if it's used within another slot type.
    # If it is, we should remove it from the list of unused slot types.
    list_of_unused_slot_types_and_not_composite: list[Any] = []
    for slot_type_name in list_of_unused_slot_types:  # type: ignore
        found = False
        slot_type_identifier = all_slot_types[slot_type_name]["identifier"]
        for _, slot_data in all_slot_types.items():
            if found == True:
                break
            if "compositeSlotTypeSetting" in slot_data:
                for sub_slot in slot_data["compositeSlotTypeSetting"]["subSlots"]:
                    if sub_slot["slotTypeId"] == slot_type_identifier:
                        found = True
                        break
        if not found:
            list_of_unused_slot_types_and_not_composite.append(slot_type_name)

    assert len(list_of_unused_slot_types_and_not_composite) == 0, (
        f"Unused slot types: {list_of_unused_slot_types}"
    )


def get_all_slots() -> dict[str, Any]:
    bot_export_folder = "lex-export/LexBot/BotLocales/en_US"
    base_intents_dir = Path(bot_export_folder + "/Intents").resolve()
    
    if not base_intents_dir.exists() or not base_intents_dir.is_dir():
        return {}
    
    all_slots = {}
    for root, dirs, _ in os.walk(base_intents_dir):
        root_path = Path(root).resolve()
        for intent_directory in dirs:
            try:
                # Validate intent directory path
                intent_path = Path(safe_path_resolve(str(root_path), intent_directory))
                slots_path = intent_path / "Slots"
                
                if slots_path.exists() and slots_path.is_dir():
                    for slot_directory in os.listdir(slots_path):
                        try:
                            # Validate slot directory path
                            slot_path = Path(safe_path_resolve(str(slots_path), slot_directory))
                            slot_json = slot_path / "Slot.json"
                            
                            if slot_json.exists() and slot_json.is_file():
                                with open(slot_json) as f:
                                    slot_data = json.load(f)
                                    all_slots[intent_directory + "-" + slot_data["name"]] = slot_data
                        except ValueError:
                            # Skip invalid paths
                            continue
            except ValueError:
                # Skip invalid paths
                continue

    return all_slots  # type: ignore


def get_all_slot_types() -> dict[str, Any]:
    bot_export_folder = "lex-export/LexBot/BotLocales/en_US"
    base_slot_types_dir = Path(bot_export_folder + "/SlotTypes").resolve()
    
    if not base_slot_types_dir.exists() or not base_slot_types_dir.is_dir():
        return {}
    
    all_slot_types = {}
    for root, dirs, _ in os.walk(base_slot_types_dir):
        root_path = Path(root).resolve()
        for dir in dirs:
            try:
                # Validate slot type directory path
                slot_type_path = Path(safe_path_resolve(str(root_path), dir))
                slot_type_json = slot_type_path / "SlotType.json"
                
                if slot_type_json.exists() and slot_type_json.is_file():
                    with open(slot_type_json) as f:
                        slot_type_data = json.load(f)
                        all_slot_types[slot_type_data["name"]] = slot_type_data
            except ValueError:
                # Skip invalid paths
                continue

    return all_slot_types  # type: ignore
