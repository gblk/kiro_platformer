---
inclusion: auto
---

# Python Arcade API Guidelines

This steering file captures important patterns and gotchas when working with the Python Arcade library.

## Critical API Patterns

### Drawing Sprites
- **Individual sprites do NOT have a `draw()` method**
- Always add sprites to a `SpriteList` and call `draw()` on the list
- Example:
  ```python
  self.player_list = arcade.SpriteList()
  self.player_list.append(self.player_sprite)
  # In on_draw():
  self.player_list.draw()  # NOT self.player_sprite.draw()
  ```

### Clearing the Screen
- **Use `self.clear()` instead of `arcade.start_render()`**
- `arcade.start_render()` is deprecated and can only be called once
- In `on_draw()` method, always use:
  ```python
  def on_draw(self):
      self.clear()  # NOT arcade.start_render()
      self.sprite_list.draw()
  ```

### Window and View Classes
- Extend `arcade.Window` for simple games
- Use `arcade.View` for games with multiple screens (menu, game, etc.)
- Both have `on_draw()`, `on_update()`, `on_key_press()`, etc.

## When to Check Documentation

### Always verify online when:
- Using arcade methods you haven't used before
- Getting `AttributeError` on arcade objects
- Seeing deprecation warnings
- Working with a new arcade version

### Official Documentation
- Latest API docs: https://api.arcade.academy/
- Development version: https://api.arcade.academy/en/development/
- Tutorials: https://api.arcade.academy/en/development/tutorials/
- Examples: https://api.arcade.academy/en/development/examples/

## Common Gotchas

1. **SpriteList is required for drawing** - Don't try to draw individual sprites
2. **Physics engines need SpriteLists** - Pass SpriteLists, not individual sprites
3. **Resource paths** - Use `:resources:` prefix for built-in assets
4. **Window lifecycle** - Always call `close()` on windows in tests to prevent resource leaks

## Testing with Arcade

- Always call `game.close()` in test cleanup (use try/finally)
- Use `deadline=None` in Hypothesis settings for arcade tests (they can be slow)
- Arcade windows need proper cleanup to avoid resource exhaustion

## Version-Specific Notes

This project uses arcade 3.x which has breaking changes from 2.x:
- `start_render()` removed in favor of `clear()`
- Sprite drawing requires SpriteLists
- Check migration guide if upgrading: https://api.arcade.academy/
