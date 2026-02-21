# Implementation Plan: Platform Game

## Overview

This implementation plan breaks down the platform game into discrete coding tasks. We'll build incrementally, starting with the basic game structure, then adding player movement, jumping mechanics, collision detection, and finally testing. Each task builds on previous work to create a fully functional platform game.

## Tasks

- [x] 1. Set up project structure and game constants
  - Create `platform_game.py` as the main game file
  - Define all game constants (screen dimensions, movement speeds, gravity, starting positions)
  - Import necessary arcade modules
  - _Requirements: 4.1, 5.3_

- [ ] 2. Implement basic game window and initialization
  - [x] 2.1 Create PlatformGame class extending arcade.Window
    - Implement `__init__` method to initialize the window with correct dimensions and title
    - Initialize instance variables for player_sprite, platform_list, and physics_engine
    - _Requirements: 4.1, 5.4_
  
  - [x] 2.2 Implement setup() method
    - Create player sprite at starting position (PLAYER_START_X, PLAYER_START_Y)
    - Create platform sprite list with ground platform and floating platforms
    - Initialize arcade.PhysicsEnginePlatformer with player, platforms, and gravity
    - _Requirements: 5.1, 5.2, 5.3_
  
  - [ ]* 2.3 Write unit tests for initialization
    - Test that setup() creates player at correct starting position
    - Test that setup() creates expected number of platforms
    - Test that physics engine is initialized with correct gravity value
    - _Requirements: 5.1, 5.2, 5.3_

- [x] 3. Implement rendering
  - [x] 3.1 Implement on_draw() method
    - Clear the screen with arcade.start_render()
    - Draw platform_list sprite list
    - Draw player_sprite
    - _Requirements: 4.2, 4.4_

- [x] 4. Implement player movement controls
  - [x] 4.1 Implement on_key_press() method
    - Handle LEFT arrow key: set player.change_x to -PLAYER_MOVEMENT_SPEED
    - Handle RIGHT arrow key: set player.change_x to +PLAYER_MOVEMENT_SPEED
    - Handle SPACE key: call physics_engine.can_jump() and set player.change_y to PLAYER_JUMP_SPEED if True
    - _Requirements: 1.1, 1.2, 2.1_
  
  - [x] 4.2 Implement on_key_release() method
    - Handle LEFT/RIGHT arrow key release: set player.change_x to 0
    - _Requirements: 1.3_
  
  - [ ]* 4.3 Write property test for keyboard input controls velocity
    - **Property 1: Keyboard Input Controls Velocity**
    - **Validates: Requirements 1.1, 1.2, 1.3**
    - Use Hypothesis to generate random player states and test that key presses set correct velocities

- [x] 5. Implement game update loop
  - [x] 5.1 Implement on_update(delta_time) method
    - Call physics_engine.update() to handle collisions and gravity
    - Implement boundary constraint checks (left edge, right edge)
    - Implement respawn logic if player falls below bottom (y < 0)
    - _Requirements: 1.4, 2.3, 3.1, 3.2, 3.3, 3.4, 7.1, 7.2, 7.3, 7.4_
  
  - [ ]* 5.2 Write property test for position updates follow velocity
    - **Property 2: Position Updates Follow Velocity**
    - **Validates: Requirements 1.4**
    - Test that position changes match velocity × delta_time for various positions and velocities
  
  - [ ]* 5.3 Write property test for horizontal boundaries are enforced
    - **Property 9: Horizontal Boundaries Are Enforced**
    - **Validates: Requirements 7.1, 7.2**
    - Test that player x-coordinate is clamped between 0 and SCREEN_WIDTH for any position

- [x] 6. Checkpoint - Ensure basic game runs
  - Run the game and verify player can move left/right and is constrained by boundaries
  - Ensure all tests pass, ask the user if questions arise

- [x] 7. Implement and test jumping mechanics
  - [x]* 7.1 Write property test for jump applies upward velocity when grounded
    - **Property 3: Jump Applies Upward Velocity When Grounded**
    - **Validates: Requirements 2.1**
    - Test that pressing jump when can_jump() is True sets vertical velocity correctly
  
  - [x]* 7.2 Write property test for no double jumping
    - **Property 4: No Double Jumping**
    - **Validates: Requirements 2.2**
    - Test that jump attempts when airborne don't change vertical velocity
  
  - [x]* 7.3 Write property test for gravity affects airborne player
    - **Property 5: Gravity Affects Airborne Player**
    - **Validates: Requirements 2.3**
    - Test that vertical velocity decreases over time when player is not on platform

- [ ] 8. Implement and test collision mechanics
  - [x] 8.1 Write property test for collision stops player on platform
    - **Property 6: Collision Stops Player on Platform**
    - **Validates: Requirements 2.4, 3.1**
    - Test that falling player stops on platform top with zero vertical velocity
  
  - [x] 8.2 Write property test for player doesn't fall through platform
    - **Property 7: Player Doesn't Fall Through Platform**
    - **Validates: Requirements 3.2**
    - Test that standing player maintains constant vertical position over time
  
  - [ ]* 8.3 Write property test for walking off edge triggers falling
    - **Property 8: Walking Off Edge Triggers Falling**
    - **Validates: Requirements 3.3**
    - Test that player beyond platform edge has negative vertical velocity

- [ ] 9. Implement and test respawn mechanic
  - [x] 9.1 Write property test for falling off bottom triggers respawn
    - **Property 10: Falling Off Bottom Triggers Respawn**
    - **Validates: Requirements 7.3**
    - Test that player with y < 0 is reset to starting position

- [x] 10. Add main entry point
  - [x] 10.1 Create main() function
    - Instantiate PlatformGame window
    - Call setup() method
    - Call arcade.run() to start the game loop
    - _Requirements: 6.1, 6.2, 6.3, 6.4_
  
  - [x] 10.2 Add if __name__ == "__main__" guard
    - Call main() function when script is run directly

- [ ] 11. Final checkpoint - Complete testing and verification
  - Run all property-based tests and unit tests
  - Play the game manually to verify all mechanics work correctly
  - Ensure all tests pass, ask the user if questions arise

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- The arcade library handles most of the complex physics and rendering, so we focus on game logic
- Property-based tests use Hypothesis with minimum 100 iterations per test
- Each property test references its corresponding design document property
- The game can be run and tested incrementally after task 6
