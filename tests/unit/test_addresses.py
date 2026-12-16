"""An address and its domain are normalized by the same rules.

Pure string work with no database. A claim stores what one normalizer returns
and every later sign-in compares it with what the other returns, so the two
spellings of an internationalized domain have to land on the same text.
"""

import pytest

from gateway.core.addresses import normalized_address, same_address, stored_address
from gateway.core.email_domains import email_domain


@pytest.mark.parametrize(
    ("typed", "signed_in_as"),
    [
        ("x@münchen.de", "x@xn--mnchen-3ya.de"),
        ("x@MÜNCHEN.de", "x@xn--mnchen-3ya.de"),
        # A compatibility character: UTS #46 maps it to plain ASCII.
        ("x@ｅxample.test", "x@example.test"),
    ],
)
def test_an_internationalized_domain_is_one_address_however_it_is_spelled(typed: str, signed_in_as: str) -> None:
    assert normalized_address(typed) == normalized_address(signed_in_as)
    assert same_address(typed, signed_in_as) is True


def test_a_stored_address_names_its_domain_as_the_domain_normalizer_does() -> None:
    assert stored_address("x@münchen.de") == f"x@{email_domain('x@münchen.de')}"
