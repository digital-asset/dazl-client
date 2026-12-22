# Copyright (c) 2017-2026 Digital Asset (Switzerland) GmbH and/or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import warnings

from dazl.ledgerutil.acs import Snapshot, create_snapshot


def test_snapshot_warns_for_unqueried_template() -> None:
    snapshot = Snapshot({}, offset="1", queried_template_ids=["Some:Tmpl"])

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        assert snapshot.matching_contracts("Some:Tmpl2") == {}

    assert len(caught) == 1
    assert issubclass(caught[0].category, UserWarning)
    assert "Some:Tmpl2" in str(caught[0].message)


def test_snapshot_no_warning_for_queried_or_wildcard_template() -> None:
    snapshot = Snapshot({}, offset="1", queried_template_ids=["pkg:Some:Tmpl"])

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        assert snapshot.matching_contracts("Some:Tmpl") == {}
        assert snapshot.matching_contracts("pkg:Some:Tmpl") == {}

    assert caught == []

    wildcard = Snapshot({}, offset="1", queried_template_ids=["*:*"])
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        assert wildcard.matching_contracts("Any:Tmpl") == {}

    assert caught == []


def test_create_snapshot_preserves_queried_template_ids() -> None:
    base = Snapshot({}, offset="1", queried_template_ids=["Some:Tmpl"])
    updated = create_snapshot(base, [], offset="2")

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        assert updated.matching_contracts("Some:Tmpl2") == {}

    assert len(caught) == 1
