from lex_helper import LexRequest, LexResponse, dialog

from ..session_attributes import SessionAttributes


def handler(
    lex_request: LexRequest[SessionAttributes],
) -> LexResponse[SessionAttributes]:
    return dialog.delegate(lex_request)
