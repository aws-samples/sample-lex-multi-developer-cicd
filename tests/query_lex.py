import json
import os
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any, Optional, TypeVar
from unittest import TestCase

import boto3
from botocore.config import Config
from lex_helper import SessionAttributes
from loguru import logger

# Get the path to the current directory
base_path = os.path.dirname(os.path.abspath(__file__))

# Get the path one directory above the current directory
base_path = os.path.dirname(base_path)

# Add the module root to sys.path
module_path = os.path.join(base_path, "lambdas/fulfillment_function")
sys.path.append(module_path)

from lex_emulator import query_lex_emulator, update_session_variable

my_config = Config(
    region_name="us-east-1",
    signature_version="v4",
    retries={"max_attempts": 10, "mode": "standard"},
)

client = boto3.client("lexv2-runtime", config=my_config)


def sort_recursive(item: Any) -> Any:
    if isinstance(item, dict):
        return sorted((k, sort_recursive(v)) for k, v in item.items())  # type: ignore
    elif isinstance(item, Iterable) and not isinstance(item, str):
        return sorted(sort_recursive(x) for x in item)  # type: ignore
    else:
        return item


def get_session_attributes(session_id: str) -> dict[str, Any]:
    cdk_outputs = {}
    session_attributes: dict[str, Any] = {}

    # Validate and resolve cdk-outputs.json path
    cdk_outputs_path = Path("cdk-outputs.json").resolve()
    if not cdk_outputs_path.exists() or not cdk_outputs_path.is_file():
        raise FileNotFoundError("cdk-outputs.json not found")

    with open(cdk_outputs_path) as jsonFile:
        cdk_outputs = json.load(jsonFile)
        first_key = list(cdk_outputs.keys())[0]
        va_bot = cdk_outputs.get(first_key)
        try:
            # Get current session state
            current_session = client.get_session(
                botId=va_bot.get("LexBotId"),  # type: ignore
                botAliasId=va_bot.get("LexBotAliasId"),  # type: ignore
                localeId="en_US",
                sessionId=session_id,
            )
        except Exception as e:
            logger.warning(
                f"Error getting Lex session for session_id: {session_id}, {e}"
            )
            current_session = {}

        # Updated session state
        session_state: Any = current_session.get("sessionState", {})
        session_attributes: dict[str, Any] = dict(
            session_state.get("sessionAttributes", {})
        )

    return session_attributes


def update_lex_session_variable(
    variable_name: str, variable_value: Any, session_id: str
) -> None:
    cdk_outputs = {}

    # Validate and resolve cdk-outputs.json path
    cdk_outputs_path = Path("cdk-outputs.json").resolve()
    if not cdk_outputs_path.exists() or not cdk_outputs_path.is_file():
        raise FileNotFoundError("cdk-outputs.json not found")

    with open(cdk_outputs_path) as jsonFile:
        cdk_outputs = json.load(jsonFile)
        first_key = list(cdk_outputs.keys())[0]
        va_bot = cdk_outputs.get(first_key)
        try:
            # Get current session state
            current_session = client.get_session(
                botId=va_bot.get("LexBotId"),  # type: ignore
                botAliasId=va_bot.get("LexBotAliasId"),  # type: ignore
                localeId="en_US",
                sessionId=session_id,
            )
        except Exception as e:
            logger.warning(
                f"Error getting Lex session for session_id: {session_id}, {e}"
            )
            current_session = {}

        # Updated session state
        session_state = current_session.get("sessionState", {})  # type: ignore
        session_attributes = session_state.get("sessionAttributes", {})  # type: ignore

        session_attributes[variable_name] = variable_value

        # Remove any session_attributes that are None
        session_attributes = remove_none_values(session_attributes)  # type: ignore

        session_state["sessionAttributes"] = session_attributes
        # Update real lex session
        response = client.put_session(
            botId=va_bot.get("LexBotId"),  # type: ignore
            botAliasId=va_bot.get("LexBotAliasId"),  # type: ignore
            localeId="en_US",
            messages=current_session.get("messages", []),
            sessionId=session_id,
            sessionState=session_state,  # type: ignore
        )
        logger.trace(response)
        logger.trace(current_session)

        # Update emulator session
        update_session_variable(session_id, session_attributes)


T = TypeVar("T", bound=SessionAttributes)


def query_lex(
    text: str, session_id: str, session_attributes: Optional[dict[str, Any]] = None
) -> dict[str, Any]:
    emulator_response = query_lex_emulator(text, session_id, session_attributes)
    cdk_outputs = {}

    # Validate and resolve cdk-outputs.json path
    cdk_outputs_path = Path("cdk-outputs.json").resolve()
    if not cdk_outputs_path.exists() or not cdk_outputs_path.is_file():
        raise FileNotFoundError("cdk-outputs.json not found")

    with open(cdk_outputs_path) as jsonFile:
        cdk_outputs = json.load(jsonFile)
        first_key = list(cdk_outputs.keys())[0]
        va_bot = cdk_outputs.get(first_key)
        try:
            response: dict[str, Any] = client.recognize_text(
                botId=va_bot.get("LexBotId"),  # type: ignore
                botAliasId=va_bot.get("LexBotAliasId"),  # type: ignore
                localeId="en_US",
                text=text,
                sessionId=session_id,
            )
            # Compare the response from Lex with the response from the emulator, for coverage
            emu_state = emulator_response["sessionState"]
            lex_state = remove_none_values(response["sessionState"])  # type: ignore
            emu_dialog_action = emu_state["dialogAction"]["type"]
            lex_dialog_action = lex_state["dialogAction"]["type"]  # type: ignore
            try:
                tc = TestCase()
                tc.assertEqual(
                    sort_recursive(emulator_response.get("messages", [])),
                    sort_recursive(response.get("messages", [])),
                )
            except AssertionError as e:
                received_from_real_lex: Any = sort_recursive(
                    response.get("messages", [])
                )
                received_from_emulator: Any = sort_recursive(
                    emulator_response.get("messages", [])
                )

                logger.bind(
                    real_lex=received_from_real_lex, emulator=received_from_emulator
                ).error(
                    "Your real Lex bot returned a different message from what the emulator provided, you either need to redeploy or the emulator has a bug."
                )
                logger.error(f"Real Lex response: {received_from_real_lex}")
                logger.error(f"Emulator response: {received_from_emulator}")
                assert emu_dialog_action == lex_dialog_action, (
                    "dialogAction type is different"
                )
                raise e

            return response
        except AssertionError as e:
            raise e
        except Exception as e:
            logger.warning(f"Error querying Lex for text: {text}")
            raise e


def remove_none_values(data: Any) -> Any:
    if isinstance(data, dict):
        return {k: remove_none_values(v) for k, v in data.items() if v is not None}  # type: ignore
    elif isinstance(data, list):
        return [remove_none_values(v) for v in data if v is not None]  # type: ignore
    else:
        return data
