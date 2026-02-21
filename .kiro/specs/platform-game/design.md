# Design Document: Platform Game

## Overview

This platform game is built using Python's arcade library, which provides a high-level framework for 2D game development. The design follows a simple architecture where the main game class inherits from `arcade.Window` and manages the game loop, sprite lists, and physics engine.

The game uses arcade's built-in physics engine for collision detection and gravity simulation, making the implementation straightforward and focused on game logic rather than low-level physics calculations.

## Architecture

The system follows a component-based architecture:

```
┌─────────────────────────────────────┐
│         PlatformGame                │
│    (extends arcade.Window)          │
├─────────────────────────────────────┤
│  - player_sprite                    │
│  - platform_list                    │
│  - physics_engine                   │
│  - game_state                       │
├─────────────────────────────────────┤
│  + setup()                          │
│  + on_draw()                        │
│  + on_update(delta_time)            │
│  + on_key_press(key, modifiers)     │
│  + on_key_release(key, modifiers)   │
└─────────────────────────────────────┘
         │
         │ uses
         ▼
┌─────────────────────────────────────┐
│   arcade.PhysicsEnginePlatformer    │
├─────────────────────────────────────┤
│  - player_sprite                    │
│  - platforms                        │
│  - gravity_constant                 │
├─────────────────────────────────────┤
│  + update()                         │
│  + can_jump()                       │
└─────────────────────────────────────┘
```

The game follows the standard arcade game loop pattern:
1. **setup()** - Initialize game state, create sprites, set up physics
2. **on_draw()** - Render all sprites to the screen
3. **on_update(delta_time)** - Update game logic and physics
4. **on_key_press/release()** - Handle player input

## Components and Interfaces

### PlatformGame Class

The main game class that manages all game state and logic.

**Attributes:**
- `player_sprite: arcade.Sprite` - The player character sprite
- `platform_list: arcade.SpriteList` - Collection of all platform sprites
- `physics_engine: arcade.PhysicsEnginePlatformer` - Handles physics and collisions
- `player_movement_speed: float` - Horizontal movement velocity (e.g., 5 pixels/frame)
- `jump_speed: float` - Initial upward velocity when jumping (e.g., 20 pixels/frame)
- `gravity: float` - Downward acceleration constant (e.g., 1.0 pixels/frame²)

**Methods:**

```python
def setup() -> None:
    """Initialize the game state, create sprites, and set up physics engine."""
    # Create player sprite at starting position
    # Create platform sprites to form the level
    # Initialize physics engine with gravity
    # Set game state to running
```

```python
def on_draw() -> None:
    """Render all game sprites to the window."""
    # Clear the screen
    # Draw all platforms
    # Draw the player
```

```python
def on_update(delta_time: float) -> None:
    """Update game logic and physics each frame."""
    # Update physics engine (handles collisions and gravity)
    # Check and enforce boundary constraints
    # Check if player fell off the bottom (reset if needed)
```

```python
def on_key_press(key: int, modifiers: int) -> None:
    """Handle keyboard input for player movement."""
    # If left arrow: set player velocity to -movement_speed
    # If right arrow: set player velocity to +movement_speed
    # If space: jump if can_jump() returns True
```

```python
def on_key_release(key: int, modifiers: int) -> None:
    """Handle keyboard release to stop player movement."""
    # If left/right arrow released: set horizontal velocity to 0
```

### Player Sprite

The player is represented as an `arcade.Sprite` with:
- Position (center_x, center_y)
- Velocity (change_x, change_y)
- Visual representation (colored rectangle or texture)

### Platform Sprites

Platforms are `arcade.Sprite` objects with:
- Fixed positions
- No velocity (static objects)
- Visual representation (colored rectangles)

### Physics Engine

We use `arcade.PhysicsEnginePlatformer` which provides:
- Automatic gravity application
- Collision detection between player and platforms
- Ground detection for jumping
- `can_jump()` method to check if player is on ground

## Data Models

### Game Constants

```python
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Platform Game"

PLAYER_MOVEMENT_SPEED = 5  # pixels per frame
PLAYER_JUMP_SPEED = 20      # initial upward velocity
GRAVITY = 1.0               # downward acceleration

PLAYER_START_X = 100
PLAYER_START_Y = 200
```

### Sprite Positions

Player and platforms are positioned using pixel coordinates:
- Origin (0, 0) is at the bottom-left of the window
- X increases to the right
- Y increases upward

### Level Layout

The initial level consists of:
- A ground platform spanning the bottom of the screen
- Several floating platforms at various heights
- Platforms positioned to create a simple jumping challenge

Example platform configuration:
```python
platforms = [
    {"x": 400, "y": 32, "width": 800, "height": 64},   # Ground
    {"x": 200, "y": 200, "width": 150, "height": 30},  # Platform 1
    {"x": 500, "y": 300, "width": 150, "height": 30},  # Platform 2
    {"x": 300, "y": 400, "width": 150, "height": 30},  # Platform 3
]
```


## Correctness Properties

A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.

### Property 1: Keyboard Input Controls Velocity

*For any* player state and keyboard input (left arrow, right arrow, or no arrow keys), the player's horizontal velocity should be set to -PLAYER_MOVEMENT_SPEED for left, +PLAYER_MOVEMENT_SPEED for right, or 0 for no input.

**Validates: Requirements 1.1, 1.2, 1.3**

### Property 2: Position Updates Follow Velocity

*For any* player position and velocity, after updating physics for a time delta, the new position should equal the old position plus (velocity × delta).

**Validates: Requirements 1.4**

### Property 3: Jump Applies Upward Velocity When Grounded

*For any* player state where can_jump() returns True, pressing the jump key should set the player's vertical velocity to PLAYER_JUMP_SPEED.

**Validates: Requirements 2.1**

### Property 4: No Double Jumping

*For any* player state where can_jump() returns False (player is airborne), attempting to jump should not change the player's vertical velocity.

**Validates: Requirements 2.2**

### Property 5: Gravity Affects Airborne Player

*For any* player state where the player is not on a platform, after a physics update, the player's vertical velocity should decrease by GRAVITY × delta_time.

**Validates: Requirements 2.3**

### Property 6: Collision Stops Player on Platform

*For any* player falling onto any platform from above, after collision detection, the player should be positioned on top of the platform with zero vertical velocity.

**Validates: Requirements 2.4, 3.1**

### Property 7: Player Doesn't Fall Through Platform

*For any* player standing on a platform, after multiple physics updates with no input, the player's vertical position should remain constant (not decrease).

**Validates: Requirements 3.2**

### Property 8: Walking Off Edge Triggers Falling

*For any* player positioned beyond a platform's edge with no platform below, the player's vertical velocity should become negative (falling) after a physics update.

**Validates: Requirements 3.3**

### Property 9: Horizontal Boundaries Are Enforced

*For any* player position, after boundary enforcement, the player's x-coordinate should be clamped between 0 and SCREEN_WIDTH.

**Validates: Requirements 7.1, 7.2**

### Property 10: Falling Off Bottom Triggers Respawn

*For any* player with y-coordinate less than 0, the game should reset the player's position to (PLAYER_START_X, PLAYER_START_Y).

**Validates: Requirements 7.3**

## Error Handling

### Invalid Input Handling

The arcade library handles invalid keyboard input automatically. Our code only responds to specific keys (arrow keys and space), ignoring all other input.

### Boundary Violations

When the player reaches screen boundaries:
- **Left/Right edges**: Position is clamped to valid range, preventing the player from moving off-screen
- **Bottom edge**: Player is respawned at the starting position, allowing continued gameplay
- **Top edge**: No constraint needed as gravity prevents reaching the top in normal gameplay

### Physics Edge Cases

The arcade physics engine handles edge cases such as:
- Multiple simultaneous collisions
- High-velocity collisions
- Corner collisions

Our code relies on the arcade library's robust collision detection rather than implementing custom physics.

### Initialization Errors

If sprite creation or physics engine initialization fails, the arcade library will raise appropriate exceptions. We don't need custom error handling for these cases as they indicate programming errors rather than runtime conditions.

## Testing Strategy

### Dual Testing Approach

We will use both unit tests and property-based tests to ensure comprehensive coverage:

- **Unit tests**: Verify specific examples, edge cases, and initialization
- **Property tests**: Verify universal properties across randomized inputs

### Property-Based Testing

We will use the **Hypothesis** library for property-based testing in Python. Each correctness property will be implemented as a property-based test with a minimum of 100 iterations.

**Test Configuration:**
```python
from hypothesis import given, settings
import hypothesis.strategies as st

@settings(max_examples=100)
@given(...)
def test_property_name(...):
    # Test implementation
    pass
```

**Test Tagging:**
Each property test will include a comment referencing the design document:
```python
# Feature: platform-game, Property 1: Keyboard Input Controls Velocity
```

### Unit Testing Focus

Unit tests will cover:
- **Initialization examples**: Verify game setup creates correct initial state (Requirements 5.1-5.4, 4.1)
- **Edge cases**: Test boundary conditions like exact edge positions
- **Integration**: Test that components work together correctly

### Property Testing Focus

Property tests will cover:
- **Movement properties**: Input handling, velocity, position updates (Properties 1-2)
- **Jump mechanics**: Jumping, double-jump prevention, gravity (Properties 3-5)
- **Collision properties**: Platform collisions, standing stability (Properties 6-7)
- **Boundary properties**: Screen edge clamping, respawn (Properties 9-10)

### Test Structure

Tests will be organized into modules:
- `test_player_movement.py` - Movement and input handling tests
- `test_jumping.py` - Jump mechanics and gravity tests
- `test_collisions.py` - Platform collision tests
- `test_boundaries.py` - Boundary enforcement tests
- `test_initialization.py` - Game setup and initialization tests

### Testing Challenges

**Arcade Framework Integration:**
Since we're using the arcade library, some properties require mocking or test fixtures:
- Create test game instances without opening actual windows
- Mock the physics engine for isolated component tests
- Use arcade's built-in testing utilities where available

**Property Test Generators:**
We'll need custom Hypothesis strategies for:
- Player positions (x, y coordinates within valid ranges)
- Velocities (change_x, change_y within reasonable ranges)
- Platform configurations (position, size)
- Game states (player on ground vs. airborne)
