# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

from azure.core.utils._utils import CaseInsensitiveSet


def test_union_preserves_first_spelling():
    values = CaseInsensitiveSet(["One"])
    alias = values
    values |= {"ONE", "Two"}
    assert alias is values
    assert set(values) == {"One", "Two"}
    assert "two" in values


def test_difference_clears_membership():
    values = CaseInsensitiveSet(["One", "Two"])
    values -= {"One"}
    assert "one" not in values
    values.difference_update(["TWO"])
    assert not values


def test_intersection_preserves_spelling():
    values = CaseInsensitiveSet(["One", "Two"])
    values &= frozenset(["ONE"])
    assert set(values) == {"One"}
    assert "two" not in values


def test_symmetric_difference_updates_membership():
    values = CaseInsensitiveSet(["One"])
    values ^= {"ONE", "Two"}
    assert "one" not in values and "TWO" in values
    values.symmetric_difference_update(["Two", "two"])
    assert not values


def test_self_difference_clears_cache():
    values = CaseInsensitiveSet(["One"])
    values.difference_update(values)
    assert not values and "one" not in values
