# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# fmt: off
# isort: skip_file
import datetime

from ...sequencer.v30 import sequencer_connection_pb2 as _sequencer_connection_pb2
from ...time.v30 import time_tracker_config_pb2 as _time_tracker_config_pb2
from ...topology.v30 import common_pb2 as _common_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LsuForceFlag(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LSU_FORCE_FLAG_UNSPECIFIED: _ClassVar[LsuForceFlag]
    LSU_FORCE_FLAG_ALLOW_NON_CONSECUTIVE_SERIAL: _ClassVar[LsuForceFlag]
LSU_FORCE_FLAG_UNSPECIFIED: LsuForceFlag
LSU_FORCE_FLAG_ALLOW_NON_CONSECUTIVE_SERIAL: LsuForceFlag

class SynchronizerConnectionConfig(_message.Message):
    __slots__ = ("synchronizer_alias", "sequencer_connections", "manual_connect", "physical_synchronizer_id", "priority", "initial_retry_delay", "max_retry_delay", "time_tracker", "initialize_from_trusted_synchronizer", "disable_authorized_store_dispatching")
    SYNCHRONIZER_ALIAS_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    MANUAL_CONNECT_FIELD_NUMBER: _ClassVar[int]
    PHYSICAL_SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    INITIAL_RETRY_DELAY_FIELD_NUMBER: _ClassVar[int]
    MAX_RETRY_DELAY_FIELD_NUMBER: _ClassVar[int]
    TIME_TRACKER_FIELD_NUMBER: _ClassVar[int]
    INITIALIZE_FROM_TRUSTED_SYNCHRONIZER_FIELD_NUMBER: _ClassVar[int]
    DISABLE_AUTHORIZED_STORE_DISPATCHING_FIELD_NUMBER: _ClassVar[int]
    synchronizer_alias: str
    sequencer_connections: _sequencer_connection_pb2.SequencerConnections
    manual_connect: bool
    physical_synchronizer_id: str
    priority: int
    initial_retry_delay: _duration_pb2.Duration
    max_retry_delay: _duration_pb2.Duration
    time_tracker: _time_tracker_config_pb2.SynchronizerTimeTrackerConfig
    initialize_from_trusted_synchronizer: bool
    disable_authorized_store_dispatching: bool
    def __init__(self, synchronizer_alias: _Optional[str] = ..., sequencer_connections: _Optional[_Union[_sequencer_connection_pb2.SequencerConnections, _Mapping]] = ..., manual_connect: _Optional[bool] = ..., physical_synchronizer_id: _Optional[str] = ..., priority: _Optional[int] = ..., initial_retry_delay: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., max_retry_delay: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., time_tracker: _Optional[_Union[_time_tracker_config_pb2.SynchronizerTimeTrackerConfig, _Mapping]] = ..., initialize_from_trusted_synchronizer: _Optional[bool] = ..., disable_authorized_store_dispatching: _Optional[bool] = ...) -> None: ...

class ReconnectSynchronizersRequest(_message.Message):
    __slots__ = ("ignore_failures",)
    IGNORE_FAILURES_FIELD_NUMBER: _ClassVar[int]
    ignore_failures: bool
    def __init__(self, ignore_failures: _Optional[bool] = ...) -> None: ...

class ReconnectSynchronizersResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RegisterSynchronizerRequest(_message.Message):
    __slots__ = ("config", "synchronizer_connection", "sequencer_connection_validation", "onboarding_transactions")
    class SynchronizerConnection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SYNCHRONIZER_CONNECTION_UNSPECIFIED: _ClassVar[RegisterSynchronizerRequest.SynchronizerConnection]
        SYNCHRONIZER_CONNECTION_NONE: _ClassVar[RegisterSynchronizerRequest.SynchronizerConnection]
        SYNCHRONIZER_CONNECTION_HANDSHAKE: _ClassVar[RegisterSynchronizerRequest.SynchronizerConnection]
    SYNCHRONIZER_CONNECTION_UNSPECIFIED: RegisterSynchronizerRequest.SynchronizerConnection
    SYNCHRONIZER_CONNECTION_NONE: RegisterSynchronizerRequest.SynchronizerConnection
    SYNCHRONIZER_CONNECTION_HANDSHAKE: RegisterSynchronizerRequest.SynchronizerConnection
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_CONNECTION_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_CONNECTION_VALIDATION_FIELD_NUMBER: _ClassVar[int]
    ONBOARDING_TRANSACTIONS_FIELD_NUMBER: _ClassVar[int]
    config: SynchronizerConnectionConfig
    synchronizer_connection: RegisterSynchronizerRequest.SynchronizerConnection
    sequencer_connection_validation: _sequencer_connection_pb2.SequencerConnectionValidation
    onboarding_transactions: _containers.RepeatedScalarFieldContainer[bytes]
    def __init__(self, config: _Optional[_Union[SynchronizerConnectionConfig, _Mapping]] = ..., synchronizer_connection: _Optional[_Union[RegisterSynchronizerRequest.SynchronizerConnection, str]] = ..., sequencer_connection_validation: _Optional[_Union[_sequencer_connection_pb2.SequencerConnectionValidation, str]] = ..., onboarding_transactions: _Optional[_Iterable[bytes]] = ...) -> None: ...

class RegisterSynchronizerResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ModifySynchronizerRequest(_message.Message):
    __slots__ = ("physical_synchronizer_id", "new_config", "sequencer_connection_validation")
    PHYSICAL_SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    NEW_CONFIG_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_CONNECTION_VALIDATION_FIELD_NUMBER: _ClassVar[int]
    physical_synchronizer_id: str
    new_config: SynchronizerConnectionConfig
    sequencer_connection_validation: _sequencer_connection_pb2.SequencerConnectionValidation
    def __init__(self, physical_synchronizer_id: _Optional[str] = ..., new_config: _Optional[_Union[SynchronizerConnectionConfig, _Mapping]] = ..., sequencer_connection_validation: _Optional[_Union[_sequencer_connection_pb2.SequencerConnectionValidation, str]] = ...) -> None: ...

class ModifySynchronizerResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListRegisteredSynchronizersRequest(_message.Message):
    __slots__ = ("all_statuses",)
    ALL_STATUSES_FIELD_NUMBER: _ClassVar[int]
    all_statuses: bool
    def __init__(self, all_statuses: _Optional[bool] = ...) -> None: ...

class ListRegisteredSynchronizersResponse(_message.Message):
    __slots__ = ("results",)
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATUS_UNSPECIFIED: _ClassVar[ListRegisteredSynchronizersResponse.Status]
        STATUS_ACTIVE: _ClassVar[ListRegisteredSynchronizersResponse.Status]
        STATUS_HARD_MIGRATING_SOURCE: _ClassVar[ListRegisteredSynchronizersResponse.Status]
        STATUS_HARD_MIGRATING_TARGET: _ClassVar[ListRegisteredSynchronizersResponse.Status]
        STATUS_LSU_SOURCE: _ClassVar[ListRegisteredSynchronizersResponse.Status]
        STATUS_LSU_TARGET: _ClassVar[ListRegisteredSynchronizersResponse.Status]
        STATUS_INACTIVE: _ClassVar[ListRegisteredSynchronizersResponse.Status]
    STATUS_UNSPECIFIED: ListRegisteredSynchronizersResponse.Status
    STATUS_ACTIVE: ListRegisteredSynchronizersResponse.Status
    STATUS_HARD_MIGRATING_SOURCE: ListRegisteredSynchronizersResponse.Status
    STATUS_HARD_MIGRATING_TARGET: ListRegisteredSynchronizersResponse.Status
    STATUS_LSU_SOURCE: ListRegisteredSynchronizersResponse.Status
    STATUS_LSU_TARGET: ListRegisteredSynchronizersResponse.Status
    STATUS_INACTIVE: ListRegisteredSynchronizersResponse.Status
    class Result(_message.Message):
        __slots__ = ("config", "connected", "physical_synchronizer_id", "status", "synchronizer_predecessor")
        CONFIG_FIELD_NUMBER: _ClassVar[int]
        CONNECTED_FIELD_NUMBER: _ClassVar[int]
        PHYSICAL_SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
        STATUS_FIELD_NUMBER: _ClassVar[int]
        SYNCHRONIZER_PREDECESSOR_FIELD_NUMBER: _ClassVar[int]
        config: SynchronizerConnectionConfig
        connected: bool
        physical_synchronizer_id: str
        status: ListRegisteredSynchronizersResponse.Status
        synchronizer_predecessor: _common_pb2.SynchronizerPredecessor
        def __init__(self, config: _Optional[_Union[SynchronizerConnectionConfig, _Mapping]] = ..., connected: _Optional[bool] = ..., physical_synchronizer_id: _Optional[str] = ..., status: _Optional[_Union[ListRegisteredSynchronizersResponse.Status, str]] = ..., synchronizer_predecessor: _Optional[_Union[_common_pb2.SynchronizerPredecessor, _Mapping]] = ...) -> None: ...
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[ListRegisteredSynchronizersResponse.Result]
    def __init__(self, results: _Optional[_Iterable[_Union[ListRegisteredSynchronizersResponse.Result, _Mapping]]] = ...) -> None: ...

class ReconnectSynchronizerRequest(_message.Message):
    __slots__ = ("synchronizer_alias", "retry")
    SYNCHRONIZER_ALIAS_FIELD_NUMBER: _ClassVar[int]
    RETRY_FIELD_NUMBER: _ClassVar[int]
    synchronizer_alias: str
    retry: bool
    def __init__(self, synchronizer_alias: _Optional[str] = ..., retry: _Optional[bool] = ...) -> None: ...

class ReconnectSynchronizerResponse(_message.Message):
    __slots__ = ("connected_successfully",)
    CONNECTED_SUCCESSFULLY_FIELD_NUMBER: _ClassVar[int]
    connected_successfully: bool
    def __init__(self, connected_successfully: _Optional[bool] = ...) -> None: ...

class ConnectSynchronizerRequest(_message.Message):
    __slots__ = ("config", "sequencer_connection_validation", "onboarding_transactions")
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_CONNECTION_VALIDATION_FIELD_NUMBER: _ClassVar[int]
    ONBOARDING_TRANSACTIONS_FIELD_NUMBER: _ClassVar[int]
    config: SynchronizerConnectionConfig
    sequencer_connection_validation: _sequencer_connection_pb2.SequencerConnectionValidation
    onboarding_transactions: _containers.RepeatedScalarFieldContainer[bytes]
    def __init__(self, config: _Optional[_Union[SynchronizerConnectionConfig, _Mapping]] = ..., sequencer_connection_validation: _Optional[_Union[_sequencer_connection_pb2.SequencerConnectionValidation, str]] = ..., onboarding_transactions: _Optional[_Iterable[bytes]] = ...) -> None: ...

class ConnectSynchronizerResponse(_message.Message):
    __slots__ = ("connected_successfully",)
    CONNECTED_SUCCESSFULLY_FIELD_NUMBER: _ClassVar[int]
    connected_successfully: bool
    def __init__(self, connected_successfully: _Optional[bool] = ...) -> None: ...

class DisconnectSynchronizerRequest(_message.Message):
    __slots__ = ("synchronizer_alias",)
    SYNCHRONIZER_ALIAS_FIELD_NUMBER: _ClassVar[int]
    synchronizer_alias: str
    def __init__(self, synchronizer_alias: _Optional[str] = ...) -> None: ...

class DisconnectSynchronizerResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DisconnectAllSynchronizersRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DisconnectAllSynchronizersResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListConnectedSynchronizersRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListConnectedSynchronizersResponse(_message.Message):
    __slots__ = ("connected_synchronizers",)
    class Result(_message.Message):
        __slots__ = ("synchronizer_alias", "synchronizer_id", "physical_synchronizer_id", "healthy")
        SYNCHRONIZER_ALIAS_FIELD_NUMBER: _ClassVar[int]
        SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
        PHYSICAL_SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
        HEALTHY_FIELD_NUMBER: _ClassVar[int]
        synchronizer_alias: str
        synchronizer_id: str
        physical_synchronizer_id: str
        healthy: bool
        def __init__(self, synchronizer_alias: _Optional[str] = ..., synchronizer_id: _Optional[str] = ..., physical_synchronizer_id: _Optional[str] = ..., healthy: _Optional[bool] = ...) -> None: ...
    CONNECTED_SYNCHRONIZERS_FIELD_NUMBER: _ClassVar[int]
    connected_synchronizers: _containers.RepeatedCompositeFieldContainer[ListConnectedSynchronizersResponse.Result]
    def __init__(self, connected_synchronizers: _Optional[_Iterable[_Union[ListConnectedSynchronizersResponse.Result, _Mapping]]] = ...) -> None: ...

class GetSynchronizerIdRequest(_message.Message):
    __slots__ = ("synchronizer_alias",)
    SYNCHRONIZER_ALIAS_FIELD_NUMBER: _ClassVar[int]
    synchronizer_alias: str
    def __init__(self, synchronizer_alias: _Optional[str] = ...) -> None: ...

class GetSynchronizerIdResponse(_message.Message):
    __slots__ = ("synchronizer_id", "physical_synchronizer_id")
    SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    PHYSICAL_SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    synchronizer_id: str
    physical_synchronizer_id: str
    def __init__(self, synchronizer_id: _Optional[str] = ..., physical_synchronizer_id: _Optional[str] = ...) -> None: ...

class LogoutRequest(_message.Message):
    __slots__ = ("synchronizer_alias",)
    SYNCHRONIZER_ALIAS_FIELD_NUMBER: _ClassVar[int]
    synchronizer_alias: str
    def __init__(self, synchronizer_alias: _Optional[str] = ...) -> None: ...

class LogoutResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PerformManualLsuRequest(_message.Message):
    __slots__ = ("physical_synchronizer_id", "successor_physical_synchronizer_id", "upgrade_time", "sequencer_successors", "config", "force_flags")
    class SequencerConnection(_message.Message):
        __slots__ = ("endpoints", "custom_trust_certificates")
        ENDPOINTS_FIELD_NUMBER: _ClassVar[int]
        CUSTOM_TRUST_CERTIFICATES_FIELD_NUMBER: _ClassVar[int]
        endpoints: _containers.RepeatedScalarFieldContainer[str]
        custom_trust_certificates: bytes
        def __init__(self, endpoints: _Optional[_Iterable[str]] = ..., custom_trust_certificates: _Optional[bytes] = ...) -> None: ...
    class SequencerSuccessors(_message.Message):
        __slots__ = ("successors",)
        class SuccessorsEntry(_message.Message):
            __slots__ = ("key", "value")
            KEY_FIELD_NUMBER: _ClassVar[int]
            VALUE_FIELD_NUMBER: _ClassVar[int]
            key: str
            value: PerformManualLsuRequest.SequencerConnection
            def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[PerformManualLsuRequest.SequencerConnection, _Mapping]] = ...) -> None: ...
        SUCCESSORS_FIELD_NUMBER: _ClassVar[int]
        successors: _containers.MessageMap[str, PerformManualLsuRequest.SequencerConnection]
        def __init__(self, successors: _Optional[_Mapping[str, PerformManualLsuRequest.SequencerConnection]] = ...) -> None: ...
    PHYSICAL_SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    SUCCESSOR_PHYSICAL_SYNCHRONIZER_ID_FIELD_NUMBER: _ClassVar[int]
    UPGRADE_TIME_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_SUCCESSORS_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    FORCE_FLAGS_FIELD_NUMBER: _ClassVar[int]
    physical_synchronizer_id: str
    successor_physical_synchronizer_id: str
    upgrade_time: _timestamp_pb2.Timestamp
    sequencer_successors: PerformManualLsuRequest.SequencerSuccessors
    config: SynchronizerConnectionConfig
    force_flags: _containers.RepeatedScalarFieldContainer[LsuForceFlag]
    def __init__(self, physical_synchronizer_id: _Optional[str] = ..., successor_physical_synchronizer_id: _Optional[str] = ..., upgrade_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., sequencer_successors: _Optional[_Union[PerformManualLsuRequest.SequencerSuccessors, _Mapping]] = ..., config: _Optional[_Union[SynchronizerConnectionConfig, _Mapping]] = ..., force_flags: _Optional[_Iterable[_Union[LsuForceFlag, str]]] = ...) -> None: ...

class PerformManualLsuResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
