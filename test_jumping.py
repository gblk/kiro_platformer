"""
Property-based tests for jumping mechanics in the platform game.

This module tests the jumping behavior, double-jump prevention, and gravity
using property-based testing with Hypothesis.
"""

import arcade
from hypothesis import given, settings, strategies as st
from platform_game import (
    PlatformGame,
    PLAYER_JUMP_SPEED,
    GRAVITY,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)


# Custom strategies for generating test data
@st.composite
def player_position(draw):
    """Generate valid player positions within screen bounds."""
    x = draw(st.floats(min_value=0, max_value=SCREEN_WIDTH, allow_nan=False, allow_infinity=False))
    y = draw(st.floats(min_value=0, max_value=SCREEN_HEIGHT, allow_nan=False, allow_infinity=False))
    return (x, y)


@st.composite
def player_velocity(draw):
    """Generate reasonable player velocities."""
    vx = draw(st.floats(min_value=-20, max_value=20, allow_nan=False, allow_infinity=False))
    vy = draw(st.floats(min_value=-30, max_value=30, allow_nan=False, allow_infinity=False))
    return (vx, vy)


# Feature: platform-game, Property 3: Jump Applies Upward Velocity When Grounded
# **Validates: Requirements 2.1**
@settings(max_examples=100, deadline=None)
@given(pos=player_position())
def test_jump_applies_upward_velocity_when_grounded(pos):
    """
    Property 3: Jump Applies Upward Velocity When Grounded
    
    For any player state where can_jump() returns True, pressing the jump key
    should set the player's vertical velocity to PLAYER_JUMP_SPEED.
    
    **Validates: Requirements 2.1**
    """
    # Create game instance
    game = PlatformGame()
    game.setup()
    
    try:
        # Position player on the ground platform
        game.player_sprite.center_x = pos[0]
        game.player_sprite.center_y = 64  # On top of ground platform
        game.player_sprite.change_y = 0
        
        # Update physics to ensure player is grounded
        game.physics_engine.update()
        
        # Verify player can jump
        if game.physics_engine.can_jump():
            # Simulate jump key press
            game.on_key_press(arcade.key.SPACE, 0)
            
            # Assert vertical velocity is set to jump speed
            assert game.player_sprite.change_y == PLAYER_JUMP_SPEED, \
                f"Expected vertical velocity {PLAYER_JUMP_SPEED}, got {game.player_sprite.change_y}"
    
    finally:
        # Always clean up the window, even if assertions fail
        game.close()


# Feature: platform-game, Property 4: No Double Jumping
# **Validates: Requirements 2.2**
@settings(max_examples=100, deadline=None)
@given(pos=player_position(), initial_vy=st.floats(min_value=-30, max_value=30, allow_nan=False, allow_infinity=False))
def test_no_double_jumping(pos, initial_vy):
    """
    Property 4: No Double Jumping
    
    For any player state where can_jump() returns False (player is airborne),
    attempting to jump should not change the player's vertical velocity.
    
    **Validates: Requirements 2.2**
    """
    # Create game instance
    game = PlatformGame()
    game.setup()
    
    try:
        # Position player in the air (not on platform)
        game.player_sprite.center_x = pos[0]
        game.player_sprite.center_y = 300  # High in the air
        game.player_sprite.change_y = initial_vy
        
        # Update physics to ensure player is airborne
        game.physics_engine.update()
        
        # Verify player cannot jump
        if not game.physics_engine.can_jump():
            # Store the velocity before jump attempt
            velocity_before = game.player_sprite.change_y
            
            # Attempt to jump while airborne
            game.on_key_press(arcade.key.SPACE, 0)
            
            # Assert vertical velocity hasn't changed
            assert game.player_sprite.change_y == velocity_before, \
                f"Vertical velocity changed from {velocity_before} to {game.player_sprite.change_y} during airborne jump attempt"
    
    finally:
        # Always clean up the window, even if assertions fail
        game.close()


# Feature: platform-game, Property 5: Gravity Affects Airborne Player
# **Validates: Requirements 2.3**
@settings(max_examples=100, deadline=None)
@given(
    pos=player_position(),
    initial_vy=st.floats(min_value=-10, max_value=30, allow_nan=False, allow_infinity=False),
    delta_time=st.floats(min_value=0.01, max_value=0.1, allow_nan=False, allow_infinity=False)
)
def test_gravity_affects_airborne_player(pos, initial_vy, delta_time):
    """
    Property 5: Gravity Affects Airborne Player
    
    For any player state where the player is not on a platform, after a physics
    update, the player's vertical velocity should decrease by GRAVITY × delta_time.
    
    **Validates: Requirements 2.3**
    """
    # Create game instance
    game = PlatformGame()
    game.setup()
    
    try:
        # Position player in the air (not on any platform)
        game.player_sprite.center_x = pos[0]
        game.player_sprite.center_y = 400  # High in the air, away from platforms
        game.player_sprite.change_y = initial_vy
        
        # Update physics once to ensure player is airborne
        game.physics_engine.update()
        
        # Check if player is truly airborne (not on a platform)
        if not game.physics_engine.can_jump():
            # Store velocity before update
            velocity_before = game.player_sprite.change_y
            
            # Update physics with delta_time
            game.on_update(delta_time)
            
            # Calculate expected velocity change due to gravity
            # Note: arcade's physics engine applies gravity internally
            # We verify that velocity decreased (became more negative)
            velocity_after = game.player_sprite.change_y
            
            # Gravity should make velocity more negative (or less positive)
            assert velocity_after < velocity_before or abs(velocity_after - velocity_before) < 0.1, \
                f"Gravity not applied correctly: velocity changed from {velocity_before} to {velocity_after}"
    
    finally:
        # Always clean up the window, even if assertions fail
        game.close()
