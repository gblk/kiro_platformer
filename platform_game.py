"""
Platform Game - A simple 2D platformer built with Python Arcade

This game features a player character that can move horizontally, jump,
and navigate through platforms while being affected by gravity.
"""

import arcade

# Game Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Platform Game"

# Player Constants
PLAYER_MOVEMENT_SPEED = 5  # pixels per frame
PLAYER_JUMP_SPEED = 20      # initial upward velocity
PLAYER_START_X = 100
PLAYER_START_Y = 200

# Physics Constants
GRAVITY = 1.0  # downward acceleration

class PlatformGame(arcade.Window):
    """
    Main game class that manages the platform game.
    
    This class extends arcade.Window and handles the game loop,
    sprite management, and physics engine.
    """
    
    def __init__(self):
        """
        Initialize the game window with correct dimensions and title.
        
        Sets up the window and initializes instance variables for:
        - player_sprite: The player character
        - player_list: SpriteList containing the player sprite
        - platform_list: Collection of platform sprites
        - physics_engine: Handles collisions and gravity
        """
        # Initialize the parent Window class
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        
        # Initialize instance variables
        self.player_sprite = None
        self.player_list = None
        self.platform_list = None
        self.physics_engine = None

    def setup(self):
        """
        Initialize the game state, create sprites, and set up physics engine.

        Creates:
        - Player sprite at starting position (PLAYER_START_X, PLAYER_START_Y)
        - Player sprite list for drawing
        - Platform sprites including ground and floating platforms
        - Physics engine with gravity for collision detection

        Requirements: 5.1, 5.2, 5.3
        """
        # Create player sprite at starting position
        self.player_sprite = arcade.Sprite(":resources:images/animated_characters/female_person/femalePerson_idle.png", 0.5)
        self.player_sprite.center_x = PLAYER_START_X
        self.player_sprite.center_y = PLAYER_START_Y

        # Create player sprite list for drawing
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player_sprite)

        # Create platform sprite list
        self.platform_list = arcade.SpriteList()

        # Create ground platform spanning the bottom of the screen
        ground = arcade.Sprite(":resources:images/tiles/grassMid.png", 1.0)
        ground.center_x = SCREEN_WIDTH // 2
        ground.center_y = 32
        # Scale the ground to span the entire width
        ground.width = SCREEN_WIDTH
        ground.height = 64
        self.platform_list.append(ground)

        # Create floating platforms at various heights
        # Platform 1 - lower left
        platform1 = arcade.Sprite(":resources:images/tiles/grassMid.png", 1.0)
        platform1.center_x = 200
        platform1.center_y = 200
        platform1.width = 150
        platform1.height = 30
        self.platform_list.append(platform1)

        # Platform 2 - middle right
        platform2 = arcade.Sprite(":resources:images/tiles/grassMid.png", 1.0)
        platform2.center_x = 500
        platform2.center_y = 300
        platform2.width = 150
        platform2.height = 30
        self.platform_list.append(platform2)

        # Platform 3 - upper middle
        platform3 = arcade.Sprite(":resources:images/tiles/grassMid.png", 1.0)
        platform3.center_x = 300
        platform3.center_y = 400
        platform3.width = 150
        platform3.height = 30
        self.platform_list.append(platform3)

        # Initialize physics engine with player, platforms, and gravity
        self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.player_sprite,
            self.platform_list,
            gravity_constant=GRAVITY
        )


    def on_draw(self):
        """
        Render all game sprites to the window.
        
        Clears the screen and draws all platforms and the player sprite.
        Called automatically by arcade at the configured frame rate.
        
        Requirements: 4.2, 4.4
        """
        # Clear the screen
        self.clear()
        
        # Draw all platform sprites
        self.platform_list.draw()
        
        # Draw the player sprite list
        self.player_list.draw()

    def on_key_press(self, key, modifiers):
        """
        Handle keyboard input for player movement.
        
        Responds to arrow keys for horizontal movement and space for jumping.
        
        Args:
            key: The key that was pressed (arcade key constant)
            modifiers: Bitwise AND of all modifiers (shift, ctrl, etc.)
        
        Requirements: 1.1, 1.2, 2.1
        """
        # Handle left arrow key - move left
        if key == arcade.key.LEFT:
            self.player_sprite.change_x = -PLAYER_MOVEMENT_SPEED
        
        # Handle right arrow key - move right
        elif key == arcade.key.RIGHT:
            self.player_sprite.change_x = PLAYER_MOVEMENT_SPEED
        
        # Handle space key - jump if on ground
        elif key == arcade.key.SPACE:
            if self.physics_engine.can_jump():
                self.player_sprite.change_y = PLAYER_JUMP_SPEED

    def on_key_release(self, key, modifiers):
        """
        Handle keyboard release to stop player movement.
        
        Stops horizontal movement when arrow keys are released.
        
        Args:
            key: The key that was released (arcade key constant)
            modifiers: Bitwise AND of all modifiers (shift, ctrl, etc.)
        
        Requirements: 1.3
        """
        # Stop horizontal movement when left or right arrow is released
        if key == arcade.key.LEFT or key == arcade.key.RIGHT:
            self.player_sprite.change_x = 0

    def on_update(self, delta_time):
        """
        Update game logic and physics each frame.
        
        Handles physics updates, boundary constraints, and respawn logic.
        
        Args:
            delta_time: Time elapsed since last update (in seconds)
        
        Requirements: 1.4, 2.3, 3.1, 3.2, 3.3, 3.4, 7.1, 7.2, 7.3, 7.4
        """
        # Update physics engine (handles collisions and gravity)
        self.physics_engine.update()
        
        # Enforce left boundary constraint
        if self.player_sprite.center_x < 0:
            self.player_sprite.center_x = 0
        
        # Enforce right boundary constraint
        if self.player_sprite.center_x > SCREEN_WIDTH:
            self.player_sprite.center_x = SCREEN_WIDTH
        
        # Check if player fell off the bottom - respawn if needed
        if self.player_sprite.center_y < 0:
            self.player_sprite.center_x = PLAYER_START_X
            self.player_sprite.center_y = PLAYER_START_Y


def main():
    """
    Main entry point for the platform game.
    
    Instantiates the game window, initializes the game state,
    and starts the arcade game loop.
    
    Requirements: 6.1, 6.2, 6.3, 6.4
    """
    # Create the game window
    window = PlatformGame()
    
    # Initialize the game state
    window.setup()
    
    # Start the game loop
    arcade.run()


if __name__ == "__main__":
    main()
