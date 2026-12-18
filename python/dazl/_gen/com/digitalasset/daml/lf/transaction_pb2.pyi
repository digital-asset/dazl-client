# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# fmt: off
# isort: skip_file
from . import value_pb2 as _value_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Versioned(_message.Message):
    __slots__ = ("version", "payload")
    VERSION_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    version: str
    payload: bytes
    def __init__(self, version: _Optional[str] = ..., payload: _Optional[bytes] = ...) -> None: ...

class FatContractInstance(_message.Message):
    __slots__ = ("contract_id", "package_name", "package_version", "template_id", "create_arg", "non_maintainer_signatories", "non_signatory_stakeholders", "created_at", "authentication_data", "contract_key_with_maintainers")
    CONTRACT_ID_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_VERSION_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    CREATE_ARG_FIELD_NUMBER: _ClassVar[int]
    NON_MAINTAINER_SIGNATORIES_FIELD_NUMBER: _ClassVar[int]
    NON_SIGNATORY_STAKEHOLDERS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    AUTHENTICATION_DATA_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_KEY_WITH_MAINTAINERS_FIELD_NUMBER: _ClassVar[int]
    contract_id: bytes
    package_name: str
    package_version: _containers.RepeatedScalarFieldContainer[int]
    template_id: _value_pb2.Identifier
    create_arg: bytes
    non_maintainer_signatories: _containers.RepeatedScalarFieldContainer[str]
    non_signatory_stakeholders: _containers.RepeatedScalarFieldContainer[str]
    created_at: int
    authentication_data: bytes
    contract_key_with_maintainers: KeyWithMaintainers
    def __init__(self, contract_id: _Optional[bytes] = ..., package_name: _Optional[str] = ..., package_version: _Optional[_Iterable[int]] = ..., template_id: _Optional[_Union[_value_pb2.Identifier, _Mapping]] = ..., create_arg: _Optional[bytes] = ..., non_maintainer_signatories: _Optional[_Iterable[str]] = ..., non_signatory_stakeholders: _Optional[_Iterable[str]] = ..., created_at: _Optional[int] = ..., authentication_data: _Optional[bytes] = ..., contract_key_with_maintainers: _Optional[_Union[KeyWithMaintainers, _Mapping]] = ...) -> None: ...

class KeyWithMaintainers(_message.Message):
    __slots__ = ("key", "maintainers", "hash")
    KEY_FIELD_NUMBER: _ClassVar[int]
    MAINTAINERS_FIELD_NUMBER: _ClassVar[int]
    HASH_FIELD_NUMBER: _ClassVar[int]
    key: bytes
    maintainers: _containers.RepeatedScalarFieldContainer[str]
    hash: bytes
    def __init__(self, key: _Optional[bytes] = ..., maintainers: _Optional[_Iterable[str]] = ..., hash: _Optional[bytes] = ...) -> None: ...

class ExternalCallResult(_message.Message):
    __slots__ = ("extension_id", "function_id", "config", "input", "output")
    EXTENSION_ID_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    INPUT_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    extension_id: str
    function_id: str
    config: bytes
    input: bytes
    output: bytes
    def __init__(self, extension_id: _Optional[str] = ..., function_id: _Optional[str] = ..., config: _Optional[bytes] = ..., input: _Optional[bytes] = ..., output: _Optional[bytes] = ...) -> None: ...
