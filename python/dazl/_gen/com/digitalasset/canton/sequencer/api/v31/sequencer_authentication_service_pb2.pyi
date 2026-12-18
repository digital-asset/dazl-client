# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# fmt: off
# isort: skip_file
import datetime

from ....crypto.v30 import crypto_pb2 as _crypto_pb2
from ..v30 import sequencer_authentication_service_pb2 as _sequencer_authentication_service_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SequencerChallengeRequest(_message.Message):
    __slots__ = ("member", "member_protocol_versions", "client_version")
    MEMBER_FIELD_NUMBER: _ClassVar[int]
    MEMBER_PROTOCOL_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    CLIENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    member: str
    member_protocol_versions: _containers.RepeatedScalarFieldContainer[int]
    client_version: str
    def __init__(self, member: _Optional[str] = ..., member_protocol_versions: _Optional[_Iterable[int]] = ..., client_version: _Optional[str] = ...) -> None: ...

class SequencerChallengeResponse(_message.Message):
    __slots__ = ("challenge", "verifier")
    CHALLENGE_FIELD_NUMBER: _ClassVar[int]
    VERIFIER_FIELD_NUMBER: _ClassVar[int]
    challenge: _sequencer_authentication_service_pb2.SequencerAuthentication.ChallengeResponse
    verifier: str
    def __init__(self, challenge: _Optional[_Union[_sequencer_authentication_service_pb2.SequencerAuthentication.ChallengeResponse, _Mapping]] = ..., verifier: _Optional[str] = ...) -> None: ...

class SequencerAuthenticateRequest(_message.Message):
    __slots__ = ("member", "signature", "nonce")
    MEMBER_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    NONCE_FIELD_NUMBER: _ClassVar[int]
    member: str
    signature: _crypto_pb2.Signature
    nonce: bytes
    def __init__(self, member: _Optional[str] = ..., signature: _Optional[_Union[_crypto_pb2.Signature, _Mapping]] = ..., nonce: _Optional[bytes] = ...) -> None: ...

class SequencerAuthenticateResponse(_message.Message):
    __slots__ = ("token", "expires_at")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    token: bytes
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, token: _Optional[bytes] = ..., expires_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
