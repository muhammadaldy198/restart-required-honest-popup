# SPDX-License-Identifier: MIT
from main import TEXT, popup_line


def test_popup_stays_within_the_line_gate():
    assert 1 <= len(TEXT) <= 199
    assert TEXT == TEXT.strip()
    assert "\n" not in TEXT
    assert popup_line() == TEXT


def test_popup_opens_with_the_restart_and_ends_on_the_clock():
    assert TEXT.startswith("Restart required.")
    assert "Your contract signing is at five." in TEXT
    assert TEXT.endswith("four fifty-nine.")
