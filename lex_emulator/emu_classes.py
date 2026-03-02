from typing import Any, List, Optional

from pydantic import BaseModel


class Message(BaseModel):
    value: Optional[str]


class PlainTextMessage(BaseModel):
    plainTextMessage: Optional[Message]


class MessageGroup(BaseModel):
    message: PlainTextMessage
    variations: Optional[str]


class AllowedInputTypes(BaseModel):
    allowAudioInput: bool
    allowDTMFInput: bool


class AudioSpecification(BaseModel):
    endTimeoutMs: int
    maxLengthMs: int


class DTMFSpecification(BaseModel):
    deletionCharacter: str
    endCharacter: str
    endTimeoutMs: int
    maxLength: int


class AudioAndDTMFInputSpecification(BaseModel):
    audioSpecification: AudioSpecification
    dtmfSpecification: DTMFSpecification
    startTimeoutMs: int


class TextInputSpecification(BaseModel):
    startTimeoutMs: int


class PromptAttemptsSpecification(BaseModel):
    Initial: Optional[dict[str, Any]] = None
    Retry1: Optional[dict[str, Any]] = None
    Retry2: Optional[dict[str, Any]] = None
    Retry3: Optional[dict[str, Any]] = None
    Retry4: Optional[dict[str, Any]] = None


class PromptSpecification(BaseModel):
    allowInterrupt: bool
    maxRetries: int
    messageGroupsList: List[MessageGroup]
    messageSelectionStrategy: str
    promptAttemptsSpecification: PromptAttemptsSpecification


class ElicitationCodeHook(BaseModel):
    enableCodeHookInvocation: bool
    invocationLabel: Optional[str]


class EmuDialogAction(BaseModel):
    slotToElicit: Optional[str]
    suppressNextMessage: Optional[str]
    type: str


class Intent(BaseModel):
    name: Optional[str]
    slots: Optional[dict[str, str]] = None


class NextStep(BaseModel):
    dialogAction: EmuDialogAction
    intent: Optional[Intent]
    sessionAttributes: Optional[dict[str, str]] = None


class FailureOrSuccessResponse(BaseModel):
    allowInterrupt: bool
    messageGroupsList: list[dict[str, Any]]


class PostCodeHookSpecification(BaseModel):
    failureConditional: Optional[str] = None
    failureNextStep: NextStep
    failureResponse: Optional[FailureOrSuccessResponse] = None
    successConditional: Optional[str] = None
    successNextStep: NextStep
    successResponse: Optional[FailureOrSuccessResponse] = None
    timeoutConditional: Optional[str] = None
    timeoutNextStep: NextStep
    timeoutResponse: Optional[Any] = None


class CodeHook(BaseModel):
    enableCodeHookInvocation: bool
    invocationLabel: Optional[str] = None
    isActive: bool
    postCodeHookSpecification: PostCodeHookSpecification


class CaptureNextStep(BaseModel):
    dialogAction: EmuDialogAction
    intent: Optional[Intent]
    sessionAttributes: Optional[dict[str, Any]]


class SlotCaptureSetting(BaseModel):
    captureConditional: Optional[str] = None
    captureNextStep: Optional[CaptureNextStep] = None
    captureResponse: Optional[str] = None
    codeHook: Optional[CodeHook] = None
    elicitationCodeHook: ElicitationCodeHook
    failureConditional: Optional[str] = None
    failureNextStep: Optional[NextStep] = None
    failureResponse: Optional[FailureOrSuccessResponse] = None
    successResponse: Optional[FailureOrSuccessResponse] = None


class ValueElicitationSetting(BaseModel):
    defaultValueSpecification: Optional[str] = None
    promptSpecification: PromptSpecification
    sampleUtterances: Optional[str] = None
    slotCaptureSetting: Optional[SlotCaptureSetting] = None
    slotConstraint: str
    waitAndContinueSpecification: Optional[str] = None


class MultipleValuesSetting(BaseModel):
    allowMultipleValues: bool


class Slot(BaseModel):
    description: Optional[str] = None
    identifier: str
    multipleValuesSetting: Optional[MultipleValuesSetting] = None
    name: str
    obfuscationSetting: Optional[Any] = None
    slotTypeName: str
    valueElicitationSetting: Optional[ValueElicitationSetting]


class ValueSelectionSetting(BaseModel):
    regexFilterPattern: Optional[str] = None
    resolutionStrategy: str
    valueSelectionStrategy: Optional[str] = None


class SampleValue(BaseModel):
    value: str


class Synonym(BaseModel):
    value: str


class SlotTypeValue(BaseModel):
    synonyms: Optional[List[Synonym]] = None
    sampleValue: SampleValue


class SubSlot(BaseModel):
    name: str
    slotTypeId: str


class CompositeSlotTypeSetting(BaseModel):
    subSlots: List[SubSlot]


class SlotType(BaseModel):
    description: Optional[str]
    identifier: str
    name: str
    slotTypeValues: Optional[List[SlotTypeValue]] = None
    valueSelectionSetting: ValueSelectionSetting
    compositeSlotTypeSetting: Optional[CompositeSlotTypeSetting] = None


class DialogCodeHook(BaseModel):
    enabled: bool


class Utterance(BaseModel):
    utterance: str


class SlotPriority(BaseModel):
    priority: int
    slotName: str


class DialogAction(BaseModel):
    slotToElicit: Optional[str]
    suppressNextMessage: Optional[str]
    type: str


class InitialResponseSetting(BaseModel):
    codeHook: CodeHook
    conditional: Optional[str]
    initialResponse: Optional[str]
    nextStep: NextStep


class IntentData(BaseModel):
    description: Optional[str]
    dialogCodeHook: DialogCodeHook
    fulfillmentCodeHook: Optional[Any] = None
    identifier: str
    initialResponseSetting: Optional[InitialResponseSetting] = None
    inputContexts: Optional[Any] = None
    intentClosingSetting: Optional[Any] = None
    intentConfirmationSetting: Optional[Any]
    kendraConfiguration: Optional[str]
    name: str
    outputContexts: Optional[Any] = None
    parentIntentSignature: Optional[str]
    qnAIntentConfiguration: Optional[str]
    sampleUtterances: Optional[List[Utterance]] = None
    slotPriorities: List[SlotPriority]
