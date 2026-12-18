# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# fmt: off
# isort: skip_file
import datetime

from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SequencerConnectionValidation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SEQUENCER_CONNECTION_VALIDATION_UNSPECIFIED: _ClassVar[SequencerConnectionValidation]
    SEQUENCER_CONNECTION_VALIDATION_DISABLED: _ClassVar[SequencerConnectionValidation]
    SEQUENCER_CONNECTION_VALIDATION_ACTIVE: _ClassVar[SequencerConnectionValidation]
    SEQUENCER_CONNECTION_VALIDATION_ALL: _ClassVar[SequencerConnectionValidation]
    SEQUENCER_CONNECTION_VALIDATION_THRESHOLD_ACTIVE: _ClassVar[SequencerConnectionValidation]
SEQUENCER_CONNECTION_VALIDATION_UNSPECIFIED: SequencerConnectionValidation
SEQUENCER_CONNECTION_VALIDATION_DISABLED: SequencerConnectionValidation
SEQUENCER_CONNECTION_VALIDATION_ACTIVE: SequencerConnectionValidation
SEQUENCER_CONNECTION_VALIDATION_ALL: SequencerConnectionValidation
SEQUENCER_CONNECTION_VALIDATION_THRESHOLD_ACTIVE: SequencerConnectionValidation

class SequencerConnection(_message.Message):
    __slots__ = ("grpc", "alias", "sequencer_id")
    class Grpc(_message.Message):
        __slots__ = ("connections", "transport_security", "custom_trust_certificates")
        CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
        TRANSPORT_SECURITY_FIELD_NUMBER: _ClassVar[int]
        CUSTOM_TRUST_CERTIFICATES_FIELD_NUMBER: _ClassVar[int]
        connections: _containers.RepeatedScalarFieldContainer[str]
        transport_security: bool
        custom_trust_certificates: bytes
        def __init__(self, connections: _Optional[_Iterable[str]] = ..., transport_security: _Optional[bool] = ..., custom_trust_certificates: _Optional[bytes] = ...) -> None: ...
    GRPC_FIELD_NUMBER: _ClassVar[int]
    ALIAS_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_ID_FIELD_NUMBER: _ClassVar[int]
    grpc: SequencerConnection.Grpc
    alias: str
    sequencer_id: str
    def __init__(self, grpc: _Optional[_Union[SequencerConnection.Grpc, _Mapping]] = ..., alias: _Optional[str] = ..., sequencer_id: _Optional[str] = ...) -> None: ...

class SequencerConnections(_message.Message):
    __slots__ = ("sequencer_connections", "sequencer_trust_threshold", "submission_request_amplification", "sequencer_liveness_margin", "sequencer_connection_pool_delays", "subscription_liveness_limits", "sequencer_connection_penalty_config")
    SEQUENCER_CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_TRUST_THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    SUBMISSION_REQUEST_AMPLIFICATION_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_LIVENESS_MARGIN_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_CONNECTION_POOL_DELAYS_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTION_LIVENESS_LIMITS_FIELD_NUMBER: _ClassVar[int]
    SEQUENCER_CONNECTION_PENALTY_CONFIG_FIELD_NUMBER: _ClassVar[int]
    sequencer_connections: _containers.RepeatedCompositeFieldContainer[SequencerConnection]
    sequencer_trust_threshold: int
    submission_request_amplification: SubmissionRequestAmplification
    sequencer_liveness_margin: int
    sequencer_connection_pool_delays: SequencerConnectionPoolDelays
    subscription_liveness_limits: SubscriptionLivenessLimits
    sequencer_connection_penalty_config: SequencerConnectionPenaltyConfig
    def __init__(self, sequencer_connections: _Optional[_Iterable[_Union[SequencerConnection, _Mapping]]] = ..., sequencer_trust_threshold: _Optional[int] = ..., submission_request_amplification: _Optional[_Union[SubmissionRequestAmplification, _Mapping]] = ..., sequencer_liveness_margin: _Optional[int] = ..., sequencer_connection_pool_delays: _Optional[_Union[SequencerConnectionPoolDelays, _Mapping]] = ..., subscription_liveness_limits: _Optional[_Union[SubscriptionLivenessLimits, _Mapping]] = ..., sequencer_connection_penalty_config: _Optional[_Union[SequencerConnectionPenaltyConfig, _Mapping]] = ...) -> None: ...

class SubmissionRequestAmplification(_message.Message):
    __slots__ = ("factor", "patience", "confirmation_response_factor", "confirmation_response_patience")
    FACTOR_FIELD_NUMBER: _ClassVar[int]
    PATIENCE_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_RESPONSE_FACTOR_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_RESPONSE_PATIENCE_FIELD_NUMBER: _ClassVar[int]
    factor: int
    patience: _duration_pb2.Duration
    confirmation_response_factor: int
    confirmation_response_patience: _duration_pb2.Duration
    def __init__(self, factor: _Optional[int] = ..., patience: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., confirmation_response_factor: _Optional[int] = ..., confirmation_response_patience: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ...) -> None: ...

class SequencerConnectionPoolDelays(_message.Message):
    __slots__ = ("min_restart_delay", "max_restart_delay", "subscription_request_delay", "warn_validation_delay", "min_stable_duration")
    MIN_RESTART_DELAY_FIELD_NUMBER: _ClassVar[int]
    MAX_RESTART_DELAY_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTION_REQUEST_DELAY_FIELD_NUMBER: _ClassVar[int]
    WARN_VALIDATION_DELAY_FIELD_NUMBER: _ClassVar[int]
    MIN_STABLE_DURATION_FIELD_NUMBER: _ClassVar[int]
    min_restart_delay: _duration_pb2.Duration
    max_restart_delay: _duration_pb2.Duration
    subscription_request_delay: _duration_pb2.Duration
    warn_validation_delay: _duration_pb2.Duration
    min_stable_duration: _duration_pb2.Duration
    def __init__(self, min_restart_delay: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., max_restart_delay: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., subscription_request_delay: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., warn_validation_delay: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., min_stable_duration: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ...) -> None: ...

class SubscriptionLivenessLimits(_message.Message):
    __slots__ = ("max_timestamp_delta", "max_ordinal_delta")
    MAX_TIMESTAMP_DELTA_FIELD_NUMBER: _ClassVar[int]
    MAX_ORDINAL_DELTA_FIELD_NUMBER: _ClassVar[int]
    max_timestamp_delta: _duration_pb2.Duration
    max_ordinal_delta: int
    def __init__(self, max_timestamp_delta: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., max_ordinal_delta: _Optional[int] = ...) -> None: ...

class SequencerConnectionPenaltyConfig(_message.Message):
    __slots__ = ("enabled", "decay_interval", "half_life", "zero_threshold", "penalty_values")
    class PenaltyValues(_message.Message):
        __slots__ = ("sequencer_overloaded", "subscription_error", "subscription_permission_denied", "subscription_inactive", "subscription_aggregation_error", "subscription_handler_exception", "subscription_retriable_failure", "subscription_non_retriable_failure")
        SEQUENCER_OVERLOADED_FIELD_NUMBER: _ClassVar[int]
        SUBSCRIPTION_ERROR_FIELD_NUMBER: _ClassVar[int]
        SUBSCRIPTION_PERMISSION_DENIED_FIELD_NUMBER: _ClassVar[int]
        SUBSCRIPTION_INACTIVE_FIELD_NUMBER: _ClassVar[int]
        SUBSCRIPTION_AGGREGATION_ERROR_FIELD_NUMBER: _ClassVar[int]
        SUBSCRIPTION_HANDLER_EXCEPTION_FIELD_NUMBER: _ClassVar[int]
        SUBSCRIPTION_RETRIABLE_FAILURE_FIELD_NUMBER: _ClassVar[int]
        SUBSCRIPTION_NON_RETRIABLE_FAILURE_FIELD_NUMBER: _ClassVar[int]
        sequencer_overloaded: int
        subscription_error: int
        subscription_permission_denied: int
        subscription_inactive: int
        subscription_aggregation_error: int
        subscription_handler_exception: int
        subscription_retriable_failure: int
        subscription_non_retriable_failure: int
        def __init__(self, sequencer_overloaded: _Optional[int] = ..., subscription_error: _Optional[int] = ..., subscription_permission_denied: _Optional[int] = ..., subscription_inactive: _Optional[int] = ..., subscription_aggregation_error: _Optional[int] = ..., subscription_handler_exception: _Optional[int] = ..., subscription_retriable_failure: _Optional[int] = ..., subscription_non_retriable_failure: _Optional[int] = ...) -> None: ...
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    DECAY_INTERVAL_FIELD_NUMBER: _ClassVar[int]
    HALF_LIFE_FIELD_NUMBER: _ClassVar[int]
    ZERO_THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    PENALTY_VALUES_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    decay_interval: _duration_pb2.Duration
    half_life: _duration_pb2.Duration
    zero_threshold: float
    penalty_values: SequencerConnectionPenaltyConfig.PenaltyValues
    def __init__(self, enabled: _Optional[bool] = ..., decay_interval: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., half_life: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., zero_threshold: _Optional[float] = ..., penalty_values: _Optional[_Union[SequencerConnectionPenaltyConfig.PenaltyValues, _Mapping]] = ...) -> None: ...
