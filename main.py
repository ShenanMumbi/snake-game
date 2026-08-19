import turtle
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

# Setup screen
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

# Create objects
snake = Snake()
food = Food()
scoreboard = Scoreboard()

# Keyboard controls
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


# ========== RESTART FUNCTION ==========
def restart_game():
    """Reset everything and start a new game"""
    global game_is_on

    # Only restart if game is over
    if not game_is_on:
        print(" Restarting game...")

        # Reset snake
        snake.reset()

        # Reset food
        food.refresh()

        # Reset scoreboard
        scoreboard.reset()

        # Remove the restart button
        scoreboard.hide_restart_button()

        # Turn game back on
        game_is_on = True


def restart_game_click(x, y):
    """Wrapper so the button's onclick (which passes x, y) can call restart_game()"""
    restart_game()


def bind_restart_click():
    """Attach the click handler to the current restart button turtle.
    Must be called each time a NEW button turtle is created."""
    if scoreboard.restart_button:
        scoreboard.restart_button.onclick(restart_game_click)


# Bind SPACE key to restart (keyboard fallback)
screen.onkey(restart_game, "space")

# ========== GAME LOOP ==========
game_is_on = True

print(" Snake Game Started!")
print("Controls: Arrow keys to move")
print("Press SPACE or click RESTART to play again after Game Over")
try:
    while True:
        # Run the game while it's active
        while game_is_on:
            screen.update()
            time.sleep(0.1)
            snake.move()

            # Detect collision with food
            if snake.head.distance(food) < 15:
                food.refresh()
                snake.extend()
                scoreboard.increase_score()

            # Detect collision with wall
            if (snake.head.xcor() > 280 or snake.head.xcor() < -280 or
                    snake.head.ycor() > 280 or snake.head.ycor() < -280):
                game_is_on = False
                scoreboard.game_over()
                bind_restart_click()
                print("Game Over! Press SPACE or click RESTART")

            # Detect collision with own tail (elif so it can't ALSO fire
            # in the same frame as the wall collision above)
            elif any(snake.head.distance(segment) < 10 for segment in snake.segments[1:]):
                game_is_on = False
                scoreboard.game_over()
                bind_restart_click()
                print("Game Over! Press SPACE or click RESTART")

        # If game_is_on is False, wait a bit before checking again
        # This prevents the loop from running too fast
        screen.update()
        time.sleep(0.1)

except turtle.Terminator:
    print("Window closed. Goodbye!")