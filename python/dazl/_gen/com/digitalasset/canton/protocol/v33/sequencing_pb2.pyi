# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# fmt: off
# isort: skip_file
import datetime

from ...crypto.v30 import crypto_pb2 as _crypto_pb2
from ..v30 import common_stable_pb2 as _common_stable_pb2
from ..v30 import sequencing_pb2 as _sequencing_pb2
from ..v32 import sequencing_pb2 as _sequencing_pb2_1
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SubmissionRequest(_message.Message):
    __slots__ = ("sender", "message_id", "batch", "max_sequencing_time", "aggregation_rule", "submission_cost")
    SENDER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    BATCH_FIELD_NUMBER: _ClassVar[int]
    MAX_SEQUENCING_TIME_FIELD_NUMBER: _ClassVar[int]
    AGGREGATION_RULE_FIELD_NUMBER: _ClassVar[int]
    SUBMISSION_COST_FIELD_NUMBER: _ClassVar[int]
    sender: str
    message_id: str
    batch: _sequencing_pb2_1.CompressedBatch
    max_sequencing_time: int
    aggregation_rule: _common_stable_pb2.AggregationRule
    submission_cost: _sequencing_pb2.SequencingSubmissionCost
    def __init__(self, sender: _Optional[str] = ..., message_id: _Optional[str] = ..., batch: _Optional[_Union[_sequencing_pb2_1.CompressedBatch, _Mapping]] = ..., max_sequencing_time: _Optional[int] = ..., aggregation_rule: _Optional[_Union[_common_stable_pb2.AggregationRule, _Mapping]] = ..., submission_cost: _Optional[_Union[_sequencing_pb2.SequencingSubmissionCost, _Mapping]] = ...) -> None: ...

class SynchronizerLimits(_message.Message):
    __slots__ = ("transaction_protocol_limits", "topology_limits", "acs_commitment_limits", "bft_orderer_limits", "max_sequencers_per_synchronizer")
    TRANSACTION_PROTOCOL_LIMITS_FIELD_NUMBER: _ClassVar[int]
    TOPOLOGY_LIMITS_FIELD_NUMBER: _ClassVar[int]
    ACS_COMMITMENT_LIMITS_FIELD_NUMBER: _ClassVar[int]
    BFT_ORDERER_LIMITS_FIELD_NUMBER: _ClassVar[int]
    MAX_SEQUENCERS_PER_SYNCHRONIZER_FIELD_NUMBER: _ClassVar[int]
    transaction_protocol_limits: TransactionProtocolLimits
    topology_limits: TopologyLimits
    acs_commitment_limits: AcsCommitmentLimits
    bft_orderer_limits: BftOrdererLimits
    max_sequencers_per_synchronizer: int
    def __init__(self, transaction_protocol_limits: _Optional[_Union[TransactionProtocolLimits, _Mapping]] = ..., topology_limits: _Optional[_Union[TopologyLimits, _Mapping]] = ..., acs_commitment_limits: _Optional[_Union[AcsCommitmentLimits, _Mapping]] = ..., bft_orderer_limits: _Optional[_Union[BftOrdererLimits, _Mapping]] = ..., max_sequencers_per_synchronizer: _Optional[int] = ...) -> None: ...

class TopologyLimits(_message.Message):
    __slots__ = ("max_signing_keys_per_entity", "max_owners_per_decentralized_namespace", "max_hosting_participants_per_party", "max_vetted_packages_per_participant", "max_mediators_per_group", "max_signatures_per_transaction", "max_transaction_hashes_per_multi_signature", "max_transactions_per_broadcast", "max_endpoints_per_sequencer_connection")
    MAX_SIGNING_KEYS_PER_ENTITY_FIELD_NUMBER: _ClassVar[int]
    MAX_OWNERS_PER_DECENTRALIZED_NAMESPACE_FIELD_NUMBER: _ClassVar[int]
    MAX_HOSTING_PARTICIPANTS_PER_PARTY_FIELD_NUMBER: _ClassVar[int]
    MAX_VETTED_PACKAGES_PER_PARTICIPANT_FIELD_NUMBER: _ClassVar[int]
    MAX_MEDIATORS_PER_GROUP_FIELD_NUMBER: _ClassVar[int]
    MAX_SIGNATURES_PER_TRANSACTION_FIELD_NUMBER: _ClassVar[int]
    MAX_TRANSACTION_HASHES_PER_MULTI_SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    MAX_TRANSACTIONS_PER_BROADCAST_FIELD_NUMBER: _ClassVar[int]
    MAX_ENDPOINTS_PER_SEQUENCER_CONNECTION_FIELD_NUMBER: _ClassVar[int]
    max_signing_keys_per_entity: int
    max_owners_per_decentralized_namespace: int
    max_hosting_participants_per_party: int
    max_vetted_packages_per_participant: int
    max_mediators_per_group: int
    max_signatures_per_transaction: int
    max_transaction_hashes_per_multi_signature: int
    max_transactions_per_broadcast: int
    max_endpoints_per_sequencer_connection: int
    def __init__(self, max_signing_keys_per_entity: _Optional[int] = ..., max_owners_per_decentralized_namespace: _Optional[int] = ..., max_hosting_participants_per_party: _Optional[int] = ..., max_vetted_packages_per_participant: _Optional[int] = ..., max_mediators_per_group: _Optional[int] = ..., max_signatures_per_transaction: _Optional[int] = ..., max_transaction_hashes_per_multi_signature: _Optional[int] = ..., max_transactions_per_broadcast: _Optional[int] = ..., max_endpoints_per_sequencer_connection: _Optional[int] = ...) -> None: ...

class TransactionProtocolLimits(_message.Message):
    __slots__ = ("max_act_as", "max_envelopes", "max_recipients_per_batch", "max_recipients_trees", "max_recipients_per_recipients_tree_level", "max_children_per_recipients_tree_level", "max_recipients_per_envelope", "max_recipients_tree_depth", "max_transaction_root_views", "max_transaction_sub_views", "max_transaction_tree_depth", "max_signatures_per_envelope", "max_quorum_size", "max_views_per_message", "max_contracts_per_view", "max_external_call_results_per_view")
    MAX_ACT_AS_FIELD_NUMBER: _ClassVar[int]
    MAX_ENVELOPES_FIELD_NUMBER: _ClassVar[int]
    MAX_RECIPIENTS_PER_BATCH_FIELD_NUMBER: _ClassVar[int]
    MAX_RECIPIENTS_TREES_FIELD_NUMBER: _ClassVar[int]
    MAX_RECIPIENTS_PER_RECIPIENTS_TREE_LEVEL_FIELD_NUMBER: _ClassVar[int]
    MAX_CHILDREN_PER_RECIPIENTS_TREE_LEVEL_FIELD_NUMBER: _ClassVar[int]
    MAX_RECIPIENTS_PER_ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    MAX_RECIPIENTS_TREE_DEPTH_FIELD_NUMBER: _ClassVar[int]
    MAX_TRANSACTION_ROOT_VIEWS_FIELD_NUMBER: _ClassVar[int]
    MAX_TRANSACTION_SUB_VIEWS_FIELD_NUMBER: _ClassVar[int]
    MAX_TRANSACTION_TREE_DEPTH_FIELD_NUMBER: _ClassVar[int]
    MAX_SIGNATURES_PER_ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    MAX_QUORUM_SIZE_FIELD_NUMBER: _ClassVar[int]
    MAX_VIEWS_PER_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    MAX_CONTRACTS_PER_VIEW_FIELD_NUMBER: _ClassVar[int]
    MAX_EXTERNAL_CALL_RESULTS_PER_VIEW_FIELD_NUMBER: _ClassVar[int]
    max_act_as: int
    max_envelopes: int
    max_recipients_per_batch: int
    max_recipients_trees: int
    max_recipients_per_recipients_tree_level: int
    max_children_per_recipients_tree_level: int
    max_recipients_per_envelope: int
    max_recipients_tree_depth: int
    max_transaction_root_views: int
    max_transaction_sub_views: int
    max_transaction_tree_depth: int
    max_signatures_per_envelope: int
    max_quorum_size: int
    max_views_per_message: int
    max_contracts_per_view: int
    max_external_call_results_per_view: int
    def __init__(self, max_act_as: _Optional[int] = ..., max_envelopes: _Optional[int] = ..., max_recipients_per_batch: _Optional[int] = ..., max_recipients_trees: _Optional[int] = ..., max_recipients_per_recipients_tree_level: _Optional[int] = ..., max_children_per_recipients_tree_level: _Optional[int] = ..., max_recipients_per_envelope: _Optional[int] = ..., max_recipients_tree_depth: _Optional[int] = ..., max_transaction_root_views: _Optional[int] = ..., max_transaction_sub_views: _Optional[int] = ..., max_transaction_tree_depth: _Optional[int] = ..., max_signatures_per_envelope: _Optional[int] = ..., max_quorum_size: _Optional[int] = ..., max_views_per_message: _Optional[int] = ..., max_contracts_per_view: _Optional[int] = ..., max_external_call_results_per_view: _Optional[int] = ...) -> None: ...

class AcsCommitmentLimits(_message.Message):
    __slots__ = ("max_acs_commitment_size_bytes", "max_acs_commitment_summary_size_bytes", "max_addressed_counterparticipants", "max_unsent_digests")
    MAX_ACS_COMMITMENT_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    MAX_ACS_COMMITMENT_SUMMARY_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    MAX_ADDRESSED_COUNTERPARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
    MAX_UNSENT_DIGESTS_FIELD_NUMBER: _ClassVar[int]
    max_acs_commitment_size_bytes: int
    max_acs_commitment_summary_size_bytes: int
    max_addressed_counterparticipants: int
    max_unsent_digests: int
    def __init__(self, max_acs_commitment_size_bytes: _Optional[int] = ..., max_acs_commitment_summary_size_bytes: _Optional[int] = ..., max_addressed_counterparticipants: _Optional[int] = ..., max_unsent_digests: _Optional[int] = ...) -> None: ...

class BftOrdererLimits(_message.Message):
    __slots__ = ("max_segment_length", "max_ordering_requests", "max_proofs")
    MAX_SEGMENT_LENGTH_FIELD_NUMBER: _ClassVar[int]
    MAX_ORDERING_REQUESTS_FIELD_NUMBER: _ClassVar[int]
    MAX_PROOFS_FIELD_NUMBER: _ClassVar[int]
    max_segment_length: int
    max_ordering_requests: int
    max_proofs: int
    def __init__(self, max_segment_length: _Optional[int] = ..., max_ordering_requests: _Optional[int] = ..., max_proofs: _Optional[int] = ...) -> None: ...

class StaticSynchronizerParameters(_message.Message):
    __slots__ = ("required_signing_specs", "required_encryption_specs", "required_symmetric_key_schemes", "required_hash_algorithms", "required_crypto_key_formats", "required_signature_formats", "protocol_version", "serial", "enable_transparency_checks", "topology_change_delay", "synchronizer_limits")
    REQUIRED_SIGNING_SPECS_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_ENCRYPTION_SPECS_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_SYMMETRIC_KEY_SCHEMES_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_HASH_ALGORITHMS_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_CRYPTO_KEY_FORMATS_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_SIGNATURE_FORMATS_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_VERSION_FIELD_NUMBER: _ClassVar[int]
    SERIAL_FIELD_NUMBER: _ClassVar[int]
    ENABLE_TRANSPARENCY_CHECKS_FIELD_NUMBER: _ClassVar[int]
    TOPOLOGY_CHANGE_DELAY_FIELD_NUMBER: _ClassVar[int]
    SYNCHRONIZER_LIMITS_FIELD_NUMBER: _ClassVar[int]
    required_signing_specs: _crypto_pb2.RequiredSigningSpecs
    required_encryption_specs: _crypto_pb2.RequiredEncryptionSpecs
    required_symmetric_key_schemes: _containers.RepeatedScalarFieldContainer[_crypto_pb2.SymmetricKeyScheme]
    required_hash_algorithms: _containers.RepeatedScalarFieldContainer[_crypto_pb2.HashAlgorithm]
    required_crypto_key_formats: _containers.RepeatedScalarFieldContainer[_crypto_pb2.CryptoKeyFormat]
    required_signature_formats: _containers.RepeatedScalarFieldContainer[_crypto_pb2.SignatureFormat]
    protocol_version: int
    serial: int
    enable_transparency_checks: bool
    topology_change_delay: _duration_pb2.Duration
    synchronizer_limits: SynchronizerLimits
    def __init__(self, required_signing_specs: _Optional[_Union[_crypto_pb2.RequiredSigningSpecs, _Mapping]] = ..., required_encryption_specs: _Optional[_Union[_crypto_pb2.RequiredEncryptionSpecs, _Mapping]] = ..., required_symmetric_key_schemes: _Optional[_Iterable[_Union[_crypto_pb2.SymmetricKeyScheme, str]]] = ..., required_hash_algorithms: _Optional[_Iterable[_Union[_crypto_pb2.HashAlgorithm, str]]] = ..., required_crypto_key_formats: _Optional[_Iterable[_Union[_crypto_pb2.CryptoKeyFormat, str]]] = ..., required_signature_formats: _Optional[_Iterable[_Union[_crypto_pb2.SignatureFormat, str]]] = ..., protocol_version: _Optional[int] = ..., serial: _Optional[int] = ..., enable_transparency_checks: _Optional[bool] = ..., topology_change_delay: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., synchronizer_limits: _Optional[_Union[SynchronizerLimits, _Mapping]] = ...) -> None: ...
