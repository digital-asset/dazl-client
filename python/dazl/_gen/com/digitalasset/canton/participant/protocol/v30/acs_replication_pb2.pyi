# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# fmt: off
# isort: skip_file
from ....admin.participant.v30 import active_contract_pb2 as _active_contract_pb2
from ....crypto.v30 import crypto_pb2 as _crypto_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AcsReplicationStatus(_message.Message):
    __slots__ = ("parameters", "not_proposed", "proposed", "exists", "archived", "proposal_sent", "ptp_topology_transaction", "replication", "has_completed", "error_message")
    class AcsReplicationParameters(_message.Message):
        __slots__ = ("request_id", "party_id", "synchronizer_id", "source_participant_uid", "target_participant_uid", "timestamp", "acs_replication_destination")
        class AcsReplicationDestination(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            ACS_REPLICATION_DESTINATION_UNSPECIFIED: _ClassVar[AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination]
            ACS_REPLICATION_DESTINATION_PERSISTENCE: _ClassVar[AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination]
            ACS_REPLICATION_DESTINATION_OUTPUT_STREAM: _ClassVar[AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination]
        ACS_REPLICATION_DESTINATION_UNSPECIFIED: AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination
        ACS_REPLICATION_DESTINATION_PERSISTENCE: AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination
        ACS_REPLICATION_DESTINATION_OUTPUT_STREAM: AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination
        REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
        PARTY_ID_FIELD_NUMBER: _ClassVar[int]
        SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
        SOURCE_PARTICIPANT_UID_FIELD_NUMBER: _ClassVar[int]
        TARGET_PARTICIPANT_UID_FIELD_NUMBER: _ClassVar[int]
        TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
        ACS_REPLICATION_DESTINATION_FIELD_NUMBER: _ClassVar[int]
        request_id: str
        party_id: str
        synchronizer_id: str
        source_participant_uid: str
        target_participant_uid: str
        timestamp: int
        acs_replication_destination: AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination
        def __init__(self, request_id: _Optional[str] = ..., party_id: _Optional[str] = ..., synchronizer_id: _Optional[str] = ..., source_participant_uid: _Optional[str] = ..., target_participant_uid: _Optional[str] = ..., timestamp: _Optional[int] = ..., acs_replication_destination: _Optional[_Union[AcsReplicationStatus.AcsReplicationParameters.AcsReplicationDestination, str]] = ...) -> None: ...
    class AgreementNotProposed(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class AgreementProposalSent(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class AgreementProposed(_message.Message):
        __slots__ = ("contract_id",)
        CONTRACT_ID_FIELD_NUMBER: _ClassVar[int]
        contract_id: str
        def __init__(self, contract_id: _Optional[str] = ...) -> None: ...
    class AgreementExists(_message.Message):
        __slots__ = ("contract_id", "agreed_at", "sequencer_uid")
        CONTRACT_ID_FIELD_NUMBER: _ClassVar[int]
        AGREED_AT_FIELD_NUMBER: _ClassVar[int]
        SEQUENCER_UID_FIELD_NUMBER: _ClassVar[int]
        contract_id: str
        agreed_at: int
        sequencer_uid: str
        def __init__(self, contract_id: _Optional[str] = ..., agreed_at: _Optional[int] = ..., sequencer_uid: _Optional[str] = ...) -> None: ...
    class AgreementArchived(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class AcsReplicationProgress(_message.Message):
        __slots__ = ("processed_contract_count", "next_persistence_counter", "acs_hash", "fully_processed_acs")
        PROCESSED_CONTRACT_COUNT_FIELD_NUMBER: _ClassVar[int]
        NEXT_PERSISTENCE_COUNTER_FIELD_NUMBER: _ClassVar[int]
        ACS_HASH_FIELD_NUMBER: _ClassVar[int]
        FULLY_PROCESSED_ACS_FIELD_NUMBER: _ClassVar[int]
        processed_contract_count: int
        next_persistence_counter: int
        acs_hash: bytes
        fully_processed_acs: bool
        def __init__(self, processed_contract_count: _Optional[int] = ..., next_persistence_counter: _Optional[int] = ..., acs_hash: _Optional[bytes] = ..., fully_processed_acs: _Optional[bool] = ...) -> None: ...
    class AcsReplicationError(_message.Message):
        __slots__ = ("error_type", "error_message")
        class ErrorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            ERROR_TYPE_UNSPECIFIED: _ClassVar[AcsReplicationStatus.AcsReplicationError.ErrorType]
            ERROR_TYPE_FAILED: _ClassVar[AcsReplicationStatus.AcsReplicationError.ErrorType]
            ERROR_TYPE_DISCONNECTED: _ClassVar[AcsReplicationStatus.AcsReplicationError.ErrorType]
        ERROR_TYPE_UNSPECIFIED: AcsReplicationStatus.AcsReplicationError.ErrorType
        ERROR_TYPE_FAILED: AcsReplicationStatus.AcsReplicationError.ErrorType
        ERROR_TYPE_DISCONNECTED: AcsReplicationStatus.AcsReplicationError.ErrorType
        ERROR_TYPE_FIELD_NUMBER: _ClassVar[int]
        ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
        error_type: AcsReplicationStatus.AcsReplicationError.ErrorType
        error_message: str
        def __init__(self, error_type: _Optional[_Union[AcsReplicationStatus.AcsReplicationError.ErrorType, str]] = ..., error_message: _Optional[str] = ...) -> None: ...
    class PartyToParticipantTopologyTransaction(_message.Message):
        __slots__ = ("valid_from", "is_onboarding")
        VALID_FROM_FIELD_NUMBER: _ClassVar[int]
        IS_ONBOARDING_FIELD_NUMBER: _ClassVar[int]
        valid_from: int
        is_onboarding: bool
        def __init__(self, valid_from: _Optional[int] = ..., is_onboarding: _Optional[bool] = ...) -> None: ...
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    NOT_PROPOSED_FIELD_NUMBER: _ClassVar[int]
    PROPOSED_FIELD_NUMBER: _ClassVar[int]
    EXISTS_FIELD_NUMBER: _ClassVar[int]
    ARCHIVED_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_SENT_FIELD_NUMBER: _ClassVar[int]
    PTP_TOPOLOGY_TRANSACTION_FIELD_NUMBER: _ClassVar[int]
    REPLICATION_FIELD_NUMBER: _ClassVar[int]
    HAS_COMPLETED_FIELD_NUMBER: _ClassVar[int]
    ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    parameters: AcsReplicationStatus.AcsReplicationParameters
    not_proposed: AcsReplicationStatus.AgreementNotProposed
    proposed: AcsReplicationStatus.AgreementProposed
    exists: AcsReplicationStatus.AgreementExists
    archived: AcsReplicationStatus.AgreementArchived
    proposal_sent: AcsReplicationStatus.AgreementProposalSent
    ptp_topology_transaction: AcsReplicationStatus.PartyToParticipantTopologyTransaction
    replication: AcsReplicationStatus.AcsReplicationProgress
    has_completed: bool
    error_message: AcsReplicationStatus.AcsReplicationError
    def __init__(self, parameters: _Optional[_Union[AcsReplicationStatus.AcsReplicationParameters, _Mapping]] = ..., not_proposed: _Optional[_Union[AcsReplicationStatus.AgreementNotProposed, _Mapping]] = ..., proposed: _Optional[_Union[AcsReplicationStatus.AgreementProposed, _Mapping]] = ..., exists: _Optional[_Union[AcsReplicationStatus.AgreementExists, _Mapping]] = ..., archived: _Optional[_Union[AcsReplicationStatus.AgreementArchived, _Mapping]] = ..., proposal_sent: _Optional[_Union[AcsReplicationStatus.AgreementProposalSent, _Mapping]] = ..., ptp_topology_transaction: _Optional[_Union[AcsReplicationStatus.PartyToParticipantTopologyTransaction, _Mapping]] = ..., replication: _Optional[_Union[AcsReplicationStatus.AcsReplicationProgress, _Mapping]] = ..., has_completed: _Optional[bool] = ..., error_message: _Optional[_Union[AcsReplicationStatus.AcsReplicationError, _Mapping]] = ...) -> None: ...

class AcsReplicationTargetParticipantMessage(_message.Message):
    __slots__ = ("initialize", "send_acs_up_to", "cancel")
    class Initialize(_message.Message):
        __slots__ = ("initial_contract_ordinal_inclusive",)
        INITIAL_CONTRACT_ORDINAL_INCLUSIVE_FIELD_NUMBER: _ClassVar[int]
        initial_contract_ordinal_inclusive: int
        def __init__(self, initial_contract_ordinal_inclusive: _Optional[int] = ...) -> None: ...
    class SendAcsUpTo(_message.Message):
        __slots__ = ("max_contract_ordinal_inclusive",)
        MAX_CONTRACT_ORDINAL_INCLUSIVE_FIELD_NUMBER: _ClassVar[int]
        max_contract_ordinal_inclusive: int
        def __init__(self, max_contract_ordinal_inclusive: _Optional[int] = ...) -> None: ...
    class Cancel(_message.Message):
        __slots__ = ("reason",)
        REASON_FIELD_NUMBER: _ClassVar[int]
        reason: str
        def __init__(self, reason: _Optional[str] = ...) -> None: ...
    INITIALIZE_FIELD_NUMBER: _ClassVar[int]
    SEND_ACS_UP_TO_FIELD_NUMBER: _ClassVar[int]
    CANCEL_FIELD_NUMBER: _ClassVar[int]
    initialize: AcsReplicationTargetParticipantMessage.Initialize
    send_acs_up_to: AcsReplicationTargetParticipantMessage.SendAcsUpTo
    cancel: AcsReplicationTargetParticipantMessage.Cancel
    def __init__(self, initialize: _Optional[_Union[AcsReplicationTargetParticipantMessage.Initialize, _Mapping]] = ..., send_acs_up_to: _Optional[_Union[AcsReplicationTargetParticipantMessage.SendAcsUpTo, _Mapping]] = ..., cancel: _Optional[_Union[AcsReplicationTargetParticipantMessage.Cancel, _Mapping]] = ...) -> None: ...

class AcsReplicationSourceParticipantMessage(_message.Message):
    __slots__ = ("acs_batch", "end_of_acs", "error")
    class AcsBatch(_message.Message):
        __slots__ = ("contracts",)
        CONTRACTS_FIELD_NUMBER: _ClassVar[int]
        contracts: _containers.RepeatedCompositeFieldContainer[_active_contract_pb2.ActiveContract]
        def __init__(self, contracts: _Optional[_Iterable[_Union[_active_contract_pb2.ActiveContract, _Mapping]]] = ...) -> None: ...
    class EndOfAcs(_message.Message):
        __slots__ = ("acs_digest", "signature")
        ACS_DIGEST_FIELD_NUMBER: _ClassVar[int]
        SIGNATURE_FIELD_NUMBER: _ClassVar[int]
        acs_digest: bytes
        signature: _crypto_pb2.Signature
        def __init__(self, acs_digest: _Optional[bytes] = ..., signature: _Optional[_Union[_crypto_pb2.Signature, _Mapping]] = ...) -> None: ...
    class Error(_message.Message):
        __slots__ = ("reason",)
        REASON_FIELD_NUMBER: _ClassVar[int]
        reason: str
        def __init__(self, reason: _Optional[str] = ...) -> None: ...
    ACS_BATCH_FIELD_NUMBER: _ClassVar[int]
    END_OF_ACS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    acs_batch: AcsReplicationSourceParticipantMessage.AcsBatch
    end_of_acs: AcsReplicationSourceParticipantMessage.EndOfAcs
    error: AcsReplicationSourceParticipantMessage.Error
    def __init__(self, acs_batch: _Optional[_Union[AcsReplicationSourceParticipantMessage.AcsBatch, _Mapping]] = ..., end_of_acs: _Optional[_Union[AcsReplicationSourceParticipantMessage.EndOfAcs, _Mapping]] = ..., error: _Optional[_Union[AcsReplicationSourceParticipantMessage.Error, _Mapping]] = ...) -> None: ...

class AcsDigest(_message.Message):
    __slots__ = ("acs_hash", "get_acs_args", "source_participant_uid", "agreed_at")
    ACS_HASH_FIELD_NUMBER: _ClassVar[int]
    GET_ACS_ARGS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PARTICIPANT_UID_FIELD_NUMBER: _ClassVar[int]
    AGREED_AT_FIELD_NUMBER: _ClassVar[int]
    acs_hash: bytes
    get_acs_args: GetAcsArguments
    source_participant_uid: str
    agreed_at: int
    def __init__(self, acs_hash: _Optional[bytes] = ..., get_acs_args: _Optional[_Union[GetAcsArguments, _Mapping]] = ..., source_participant_uid: _Optional[str] = ..., agreed_at: _Optional[int] = ...) -> None: ...

class GetAcsArguments(_message.Message):
    __slots__ = ("party_id", "synchronizer_id", "as_of", "excluded_stakeholders")
    PARTY_ID_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    AS_OF_FIELD_NUMBER: _ClassVar[int]
    EXCLUDED_STAKEHOLDERS_FIELD_NUMBER: _ClassVar[int]
    party_id: str
    synchronizer_id: str
    as_of: int
    excluded_stakeholders: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, party_id: _Optional[str] = ..., synchronizer_id: _Optional[str] = ..., as_of: _Optional[int] = ..., excluded_stakeholders: _Optional[_Iterable[str]] = ...) -> None: ...
