from .lex_emulator import resolve_slot


def test_basic_slot_resolution():
    # Ecredit_Main - Ecredit_Selection
    #
    # I can help with all kinds of eCredits related questions. You can either choose one of the options or type in your question
    # - Find eCredits
    # - Pay with eCredits
    # - Get eCredits
    # - Resolve eCredit issues
    assert resolve_slot(
        intent_name="BookCar",
        slot_to_elicit="CarType",
        slots={},
        text="luxury car",
    ) == {
        "value": {
            "originalValue": "luxury car",
            "interpretedValue": "luxury",
            "resolvedValues": ["luxury"],
        }
    }
