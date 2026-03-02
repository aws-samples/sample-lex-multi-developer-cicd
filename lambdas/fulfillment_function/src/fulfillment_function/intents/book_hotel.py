from lex_helper import LexPlainText, LexRequest, LexResponse, dialog
from loguru import logger

from ..session_attributes import CustomSessionAttributes


def handler(
    lex_request: LexRequest[CustomSessionAttributes],
) -> LexResponse[CustomSessionAttributes]:
    logger.info("BookHotel intent handler invoked")
    logger.debug(f"Session ID: {lex_request.sessionId}")

    weather = lex_request.sessionState.sessionAttributes.current_weather
    logger.info(f"Current weather: {weather}")

    messages = [
        LexPlainText(
            content=f"Hello, it sure is {weather} today!  Good luck booking a hotel!"
        ),
    ]

    logger.info("Closing dialog with weather message")
    return dialog.close(
        messages=messages,
        lex_request=lex_request,
    )
