"""
Property-based tests for collision mechanics in the platform game.

This module tests platform collision detection, landing behavior, and
standing stability using property-based testing with Hypothesis.
"""

import arcade
from hypothesis import given, settings, strategies as st
from platform_game import (
    PlatformGame,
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
def falling_velocity(draw):
    """Generate negative (downward) velocities for falling tests."""
    vy = draw(st.floats(min_value=-30, max_value=-1, allow_nan=False, allow_infinity=False))
    return vy


# Feature: platform-game, Property 6: Collision Stops Player on Platform
# **Validates: Requirements 2.4, 3.1**
@settings(max_examples=100, deadline=None)
@given(
    x_pos=st.floats(min_value=100, max_value=SCREEN_WIDTH-100, allow_nan=False, allow_infinity=False),
    fall_velocity=falling_velocity()
)
def test_collision_stops_player_on_platform(x_pos, fall_velocity):
    """
    Property 6: Collision Stops Player on Platform
    
    For any player falling onto any platform from above, after collision detection,
    the player should be positioned on top of the platform with zero vertical velocity.
    
    **Validates: Requirements 2.4, 3.1**
    """
    # Create game instance
    game = PlatformGame()
    game.setup()
    
    try:
        # Position player above the ground platform, falling downward
        game.player_sprite.center_x = x_pos
        game.player_sprite.center_y = 150  # Above ground platform (ground is at y=32)
        game.player_sprite.change_y = fall_velocity  # Falling downward
        
        # Run physics updates until player lands or timeout
        max_iterations = 100
        iterations = 0
        
        while iterations < max_iterations:
            # Update physics
            game.physics_engine.update()
            
            # Check if player has landed (can jump means on platform)
            if game.physics_engine.can_jump():
                # Player has landed on platform
                # Let physics settle for one more frame to zero out velocity
                game.physics_engine.update()
                
                # Verify vertical velocity is zero or very close to zero
                # Arcade physics may leave small residual velocity
                assert abs(game.player_sprite.change_y) < 1.0, \
                    f"Player landed but vertical velocity is {game.player_sprite.change_y}, expected ~0"
                
                # Verify player is on top of a platform (y position should be stable)
                # Ground platform is at y=32 with height=64, so top is at y=64
                # Player should be at or slightly above this position
                assert game.player_sprite.center_y >= 60, \
                    f"Player y position {game.player_sprite.center_y} is below expected platform top"
                
                # Success - player stopped on platform with zero velocity
                break
            
            iterations += 1
        
        # Verify we didn't timeout (player should have landed)
        assert iterations < max_iterations, \
            f"Player did not land on platform after {max_iterations} physics updates"
    
    finally:
        # Always clean up the window, even if assertions fail
        game.close()


# Feature: platform-game, Property 7: Player Doesn't Fall Through Platform
# **Validates: Requirements 3.2**
@settings(max_examples=100, deadline=None)
@given(
    x_pos=st.floats(min_value=100, max_value=SCREEN_WIDTH-100, allow_nan=False, allow_infinity=False),
    num_updates=st.integers(min_value=5, max_value=50)
)
def test_player_doesnt_fall_through_platform(x_pos, num_updates):
    """
    Property 7: Player Doesn't Fall Through Platform
    
    For any player standing on a platform, after multiple physics updates with no input,
    the player's vertical position should remain constant (not decrease).
    
    **Validates: Requirements 3.2**
    """
    # Create game instance
    game = PlatformGame()
    game.setup()
    
    try:
        # Position player on the ground platform
        game.player_sprite.center_x = x_pos
        game.player_sprite.center_y = 150  # Above ground platform
        game.player_sprite.change_y = -5  # Falling to land on platform
        game.player_sprite.change_x = 0  # No horizontal movement
        
        # Let player land on platform first
        max_landing_iterations = 100
        for _ in range(max_landing_iterations):
            game.physics_engine.update()
            if game.physics_engine.can_jump():
                # Player has landed
                break
        
        # Verify player landed
        assert game.physics_engine.can_jump(), "Player should have landed on platform"
        
        # Record the player's vertical position after landing
        initial_y = game.player_sprite.center_y
        
        # Ensure no input (velocities should be zero after landing)
        game.player_sprite.change_x = 0
        
        # Run multiple physics updates with no input
        for _ in range(num_updates):
            game.physics_engine.update()
        
        # Get final vertical position
        final_y = game.player_sprite.center_y
        
        # Verify player didn't fall through platform
        # Position should remain constant (allowing small floating point tolerance)
        assert final_y >= initial_y - 1.0, \
            f"Player fell through platform: initial_y={initial_y}, final_y={final_y}, " \
            f"difference={initial_y - final_y} after {num_updates} updates"
        
        # Also verify player is still on ground (can still jump)
        assert game.physics_engine.can_jump(), \
            f"Player should still be on platform after {num_updates} updates"
    
    finally:
        # Always clean up the window
        game.close()
