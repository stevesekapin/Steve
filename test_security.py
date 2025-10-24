# Added by Steve Sekapin - 10/24/2025
# Tests for minimum password length feature

import pytest
import security

def test_password_too_short_fails():
    assert security.check_password_strength("Ab1!") == False

def test_password_long_enough_passes():
    assert security.check_password_strength("Abcdef1!") == True
