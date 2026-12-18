# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# fmt: off
# isort: skip_file
import datetime

from . import event_pb2 as _event_pb2
from . import offset_checkpoint_pb2 as _offset_checkpoint_pb2
from . import reassignment_pb2 as _reassignment_pb2
from . import transaction_filter_pb2 as _transaction_filter_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ParticipantPermission(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PARTICIPANT_PERMISSION_UNSPECIFIED: _ClassVar[ParticipantPermission]
    PARTICIPANT_PERMISSION_SUBMISSION: _ClassVar[ParticipantPermission]
    PARTICIPANT_PERMISSION_CONFIRMATION: _ClassVar[ParticipantPermission]
    PARTICIPANT_PERMISSION_OBSERVATION: _ClassVar[ParticipantPermission]

class HostingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HOSTING_STATE_UNSPECIFIED: _ClassVar[HostingState]
    HOSTING_STATE_ONBOARDING: _ClassVar[HostingState]
    HOSTING_STATE_ACTIVE: _ClassVar[HostingState]
PARTICIPANT_PERMISSION_UNSPECIFIED: ParticipantPermission
PARTICIPANT_PERMISSION_SUBMISSION: ParticipantPermission
PARTICIPANT_PERMISSION_CONFIRMATION: ParticipantPermission
PARTICIPANT_PERMISSION_OBSERVATION: ParticipantPermission
HOSTING_STATE_UNSPECIFIED: HostingState
HOSTING_STATE_ONBOARDING: HostingState
HOSTING_STATE_ACTIVE: HostingState

class GetActiveContractsRequest(_message.Message):
    __slots__ = ("active_at_offset", "event_format", "stream_continuation_token", "include_incomplete_reassignments")
    ACTIVE_AT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    EVENT_FORMAT_FIELD_NUMBER: _ClassVar[int]
    STREAM_CONTINUATION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_INCOMPLETE_REASSIGNMENTS_FIELD_NUMBER: _ClassVar[int]
    active_at_offset: int
    event_format: _transaction_filter_pb2.EventFormat
    stream_continuation_token: bytes
    include_incomplete_reassignments: bool
    def __init__(self, active_at_offset: _Optional[int] = ..., event_format: _Optional[_Union[_transaction_filter_pb2.EventFormat, _Mapping]] = ..., stream_continuation_token: _Optional[bytes] = ..., include_incomplete_reassignments: _Optional[bool] = ...) -> None: ...

class GetActiveContractsPageRequest(_message.Message):
    __slots__ = ("active_at_offset", "event_format", "max_page_size", "page_token", "include_incomplete_reassignments")
    ACTIVE_AT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    EVENT_FORMAT_FIELD_NUMBER: _ClassVar[int]
    MAX_PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_INCOMPLETE_REASSIGNMENTS_FIELD_NUMBER: _ClassVar[int]
    active_at_offset: int
    event_format: _transaction_filter_pb2.EventFormat
    max_page_size: int
    page_token: bytes
    include_incomplete_reassignments: bool
    def __init__(self, active_at_offset: _Optional[int] = ..., event_format: _Optional[_Union[_transaction_filter_pb2.EventFormat, _Mapping]] = ..., max_page_size: _Optional[int] = ..., page_token: _Optional[bytes] = ..., include_incomplete_reassignments: _Optional[bool] = ...) -> None: ...

class GetActiveContractsResponse(_message.Message):
    __slots__ = ("workflow_id", "active_contract", "incomplete_unassigned", "incomplete_assigned", "stream_continuation_token")
    WORKFLOW_ID_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_CONTRACT_FIELD_NUMBER: _ClassVar[int]
    INCOMPLETE_UNASSIGNED_FIELD_NUMBER: _ClassVar[int]
    INCOMPLETE_ASSIGNED_FIELD_NUMBER: _ClassVar[int]
    STREAM_CONTINUATION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    workflow_id: str
    active_contract: ActiveContract
    incomplete_unassigned: IncompleteUnassigned
    incomplete_assigned: IncompleteAssigned
    stream_continuation_token: bytes
    def __init__(self, workflow_id: _Optional[str] = ..., active_contract: _Optional[_Union[ActiveContract, _Mapping]] = ..., incomplete_unassigned: _Optional[_Union[IncompleteUnassigned, _Mapping]] = ..., incomplete_assigned: _Optional[_Union[IncompleteAssigned, _Mapping]] = ..., stream_continuation_token: _Optional[bytes] = ...) -> None: ...

class GetActiveContractsPageResponse(_message.Message):
    __slots__ = ("active_contracts", "active_at_offset", "next_page_token")
    ACTIVE_CONTRACTS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_AT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    active_contracts: _containers.RepeatedCompositeFieldContainer[GetActiveContractsResponse]
    active_at_offset: int
    next_page_token: bytes
    def __init__(self, active_contracts: _Optional[_Iterable[_Union[GetActiveContractsResponse, _Mapping]]] = ..., active_at_offset: _Optional[int] = ..., next_page_token: _Optional[bytes] = ...) -> None: ...

class ActiveContract(_message.Message):
    __slots__ = ("created_event", "synchronizer_id", "reassignment_counter", "record_time")
    CREATED_EVENT_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    REASSIGNMENT_COUNTER_FIELD_NUMBER: _ClassVar[int]
    RECORD_TIME_FIELD_NUMBER: _ClassVar[int]
    created_event: _event_pb2.CreatedEvent
    synchronizer_id: str
    reassignment_counter: int
    record_time: _timestamp_pb2.Timestamp
    def __init__(self, created_event: _Optional[_Union[_event_pb2.CreatedEvent, _Mapping]] = ..., synchronizer_id: _Optional[str] = ..., reassignment_counter: _Optional[int] = ..., record_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class IncompleteUnassigned(_message.Message):
    __slots__ = ("created_event", "unassigned_event", "synchronizer_id", "record_time")
    CREATED_EVENT_FIELD_NUMBER: _ClassVar[int]
    UNASSIGNED_EVENT_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    RECORD_TIME_FIELD_NUMBER: _ClassVar[int]
    created_event: _event_pb2.CreatedEvent
    unassigned_event: _reassignment_pb2.UnassignedEvent
    synchronizer_id: str
    record_time: _timestamp_pb2.Timestamp
    def __init__(self, created_event: _Optional[_Union[_event_pb2.CreatedEvent, _Mapping]] = ..., unassigned_event: _Optional[_Union[_reassignment_pb2.UnassignedEvent, _Mapping]] = ..., synchronizer_id: _Optional[str] = ..., record_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class IncompleteAssigned(_message.Message):
    __slots__ = ("assigned_event", "synchronizer_id", "record_time")
    ASSIGNED_EVENT_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    RECORD_TIME_FIELD_NUMBER: _ClassVar[int]
    assigned_event: _reassignment_pb2.AssignedEvent
    synchronizer_id: str
    record_time: _timestamp_pb2.Timestamp
    def __init__(self, assigned_event: _Optional[_Union[_reassignment_pb2.AssignedEvent, _Mapping]] = ..., synchronizer_id: _Optional[str] = ..., record_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetConnectedSynchronizersRequest(_message.Message):
    __slots__ = ("party", "participant_id", "identity_provider_id")
    PARTY_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_ID_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_PROVIDER_ID_FIELD_NUMBER: _ClassVar[int]
    party: str
    participant_id: str
    identity_provider_id: str
    def __init__(self, party: _Optional[str] = ..., participant_id: _Optional[str] = ..., identity_provider_id: _Optional[str] = ...) -> None: ...

class GetConnectedSynchronizersResponse(_message.Message):
    __slots__ = ("connected_synchronizers",)
    class ConnectedSynchronizer(_message.Message):
        __slots__ = ("synchronizer_alias", "synchronizer_id", "permission")
        SYNCHRONIZER_ALIAS_FIELD_NUMBER: _ClassVar[int]
        SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
        PERMISSION_FIELD_NUMBER: _ClassVar[int]
        synchronizer_alias: str
        synchronizer_id: str
        permission: ParticipantPermission
        def __init__(self, synchronizer_alias: _Optional[str] = ..., synchronizer_id: _Optional[str] = ..., permission: _Optional[_Union[ParticipantPermission, str]] = ...) -> None: ...
    CONNECTED_SYNCHRONIZERS_FIELD_NUMBER: _ClassVar[int]
    connected_synchronizers: _containers.RepeatedCompositeFieldContainer[GetConnectedSynchronizersResponse.ConnectedSynchronizer]
    def __init__(self, connected_synchronizers: _Optional[_Iterable[_Union[GetConnectedSynchronizersResponse.ConnectedSynchronizer, _Mapping]]] = ...) -> None: ...

class GetLedgerEndRequest(_message.Message):
    __slots__ = ("synchronizer_id",)
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    synchronizer_id: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, synchronizer_id: _Optional[_Iterable[str]] = ...) -> None: ...

class GetLedgerEndResponse(_message.Message):
    __slots__ = ("offset", "synchronizer_times")
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_TIMES_FIELD_NUMBER: _ClassVar[int]
    offset: int
    synchronizer_times: _containers.RepeatedCompositeFieldContainer[_offset_checkpoint_pb2.SynchronizerTime]
    def __init__(self, offset: _Optional[int] = ..., synchronizer_times: _Optional[_Iterable[_Union[_offset_checkpoint_pb2.SynchronizerTime, _Mapping]]] = ...) -> None: ...

class GetLatestPrunedOffsetsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLatestPrunedOffsetsResponse(_message.Message):
    __slots__ = ("participant_pruned_up_to_inclusive", "all_divulged_contracts_pruned_up_to_inclusive")
    PARTICIPANT_PRUNED_UP_TO_INCLUSIVE_FIELD_NUMBER: _ClassVar[int]
    ALL_DIVULGED_CONTRACTS_PRUNED_UP_TO_INCLUSIVE_FIELD_NUMBER: _ClassVar[int]
    participant_pruned_up_to_inclusive: int
    all_divulged_contracts_pruned_up_to_inclusive: int
    def __init__(self, participant_pruned_up_to_inclusive: _Optional[int] = ..., all_divulged_contracts_pruned_up_to_inclusive: _Optional[int] = ...) -> None: ...

class ConvertRecordTimeToOffsetRequest(_message.Message):
    __slots__ = ("record_time", "synchronizer_id")
    RECORD_TIME_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    record_time: _timestamp_pb2.Timestamp
    synchronizer_id: str
    def __init__(self, record_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., synchronizer_id: _Optional[str] = ...) -> None: ...

class ConvertRecordTimeToOffsetResponse(_message.Message):
    __slots__ = ("offset",)
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    offset: int
    def __init__(self, offset: _Optional[int] = ...) -> None: ...

class GetHostedPartiesRequest(_message.Message):
    __slots__ = ("hosted_at_offset", "filter", "stream_continuation_token")
    HOSTED_AT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    STREAM_CONTINUATION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    hosted_at_offset: int
    filter: HostedPartiesFilter
    stream_continuation_token: bytes
    def __init__(self, hosted_at_offset: _Optional[int] = ..., filter: _Optional[_Union[HostedPartiesFilter, _Mapping]] = ..., stream_continuation_token: _Optional[bytes] = ...) -> None: ...

class GetHostedPartiesPageRequest(_message.Message):
    __slots__ = ("hosted_at_offset", "filter", "page_token", "max_page_size")
    HOSTED_AT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    MAX_PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    hosted_at_offset: int
    filter: HostedPartiesFilter
    page_token: bytes
    max_page_size: int
    def __init__(self, hosted_at_offset: _Optional[int] = ..., filter: _Optional[_Union[HostedPartiesFilter, _Mapping]] = ..., page_token: _Optional[bytes] = ..., max_page_size: _Optional[int] = ...) -> None: ...

class HostedPartiesFilter(_message.Message):
    __slots__ = ("party_filter", "all_participants", "synchronizer_id_filter")
    PARTY_FILTER_FIELD_NUMBER: _ClassVar[int]
    ALL_PARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_ID_FILTER_FIELD_NUMBER: _ClassVar[int]
    party_filter: _containers.RepeatedScalarFieldContainer[str]
    all_participants: bool
    synchronizer_id_filter: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, party_filter: _Optional[_Iterable[str]] = ..., all_participants: _Optional[bool] = ..., synchronizer_id_filter: _Optional[_Iterable[str]] = ...) -> None: ...

class GetHostedPartiesResponse(_message.Message):
    __slots__ = ("hosted_party", "hosted_at_offset", "stream_continuation_token")
    HOSTED_PARTY_FIELD_NUMBER: _ClassVar[int]
    HOSTED_AT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    STREAM_CONTINUATION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    hosted_party: HostedParty
    hosted_at_offset: int
    stream_continuation_token: bytes
    def __init__(self, hosted_party: _Optional[_Union[HostedParty, _Mapping]] = ..., hosted_at_offset: _Optional[int] = ..., stream_continuation_token: _Optional[bytes] = ...) -> None: ...

class GetHostedPartiesPageResponse(_message.Message):
    __slots__ = ("hosted_parties", "hosted_at_offset", "next_page_token")
    HOSTED_PARTIES_FIELD_NUMBER: _ClassVar[int]
    HOSTED_AT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    hosted_parties: _containers.RepeatedCompositeFieldContainer[HostedParty]
    hosted_at_offset: int
    next_page_token: bytes
    def __init__(self, hosted_parties: _Optional[_Iterable[_Union[HostedParty, _Mapping]]] = ..., hosted_at_offset: _Optional[int] = ..., next_page_token: _Optional[bytes] = ...) -> None: ...

class HostedParty(_message.Message):
    __slots__ = ("party", "hosting_participants")
    PARTY_FIELD_NUMBER: _ClassVar[int]
    HOSTING_PARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
    party: str
    hosting_participants: _containers.RepeatedCompositeFieldContainer[HostingParticipant]
    def __init__(self, party: _Optional[str] = ..., hosting_participants: _Optional[_Iterable[_Union[HostingParticipant, _Mapping]]] = ...) -> None: ...

class HostingParticipant(_message.Message):
    __slots__ = ("participant_id", "synchronizer_id", "record_time", "offset", "participant_permission", "hosting_state")
    PARTICIPANT_ID_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    RECORD_TIME_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_PERMISSION_FIELD_NUMBER: _ClassVar[int]
    HOSTING_STATE_FIELD_NUMBER: _ClassVar[int]
    participant_id: str
    synchronizer_id: str
    record_time: _timestamp_pb2.Timestamp
    offset: int
    participant_permission: ParticipantPermission
    hosting_state: HostingState
    def __init__(self, participant_id: _Optional[str] = ..., synchronizer_id: _Optional[str] = ..., record_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., offset: _Optional[int] = ..., participant_permission: _Optional[_Union[ParticipantPermission, str]] = ..., hosting_state: _Optional[_Union[HostingState, str]] = ...) -> None: ...
