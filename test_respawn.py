"""
Property-based tests for respawn mechanics in the platform game.

This module tests the respawn behavior when the player falls off the bottom
using property-based testing with Hypothesis.
"""

import arcade
from hypothesis import given, settings, strategies as st
from platform_game import (
    PlatformGame,
    PLAYER_START_X,
    PLAYER_START_Y,
    SCREEN_WIDTH,
)


# Custom strategies for generating test data
@st.composite
def player_position(draw):
    """Generate valid player positions within screen bounds."""
    x = draw(st.floats(min_value=0, max_value=SCREEN_WIDTH, allow_nan=False, allow_infinity=False))
    y = draw(st.floats(min_value=-100, max_value=0, allow_nan=False, allow_infinity=False))
    return (x, y)


# Feature: platform-game, Property 10: Falling Off Bottom Triggers Respawn
# **Validates: Requirements 7.3**
@settings(max_examples=100, deadline=None)
@given(
    x_pos=st.floats(min_value=0, max_value=SCREEN_WIDTH, allow_nan=False, allow_infinity=False),
    y_pos=st.floats(min_value=-200, max_value=-0.1, allow_nan=False, allow_infinity=False)
)
def test_falling_off_bottom_triggers_respawn(x_pos, y_pos):
    """
    Property 10: Falling Off Bottom Triggers Respawn
    
    For any player position where y < 0, after calling on_update(),
    the player should be reset to the starting position (PLAYER_START_X, PLAYER_START_Y).
    
    **Validates: Requirements 7.3**
    """
    # Create game instance
    game = PlatformGame()
    game.setup()
    
    try:
        # Position player below the screen (y < 0)
        game.player_sprite.center_x = x_pos
        game.player_sprite.center_y = y_pos
        
        # Verify player is below the screen
        assert game.player_sprite.center_y < 0, \
            f"Player y position should be < 0, got {game.player_sprite.center_y}"
        
        # Call on_update to trigger respawn logic
        game.on_update(0.016)  # Standard frame time (~60 FPS)
        
        # Assert player has been reset to starting position
        assert game.player_sprite.center_x == PLAYER_START_X, \
            f"Expected player x position {PLAYER_START_X}, got {game.player_sprite.center_x}"
        assert game.player_sprite.center_y == PLAYER_START_Y, \
            f"Expected player y position {PLAYER_START_Y}, got {game.player_sprite.center_y}"
    
    finally:
        # Always clean up the window, even if assertions fail
        game.close()
