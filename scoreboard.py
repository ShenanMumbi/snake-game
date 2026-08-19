import turtle

class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 270)
        self.score = 0
        self.high_score = 0
        self.update_scoreboard()
        self.restart_button = None
        self.restart_label = None
        self.game_over_text = None

    def update_scoreboard(self):
        self.clear()
        self.goto(0, 270)  # always re-anchor before writing
        self.write(f"Score: {self.score}  High Score: {self.high_score}",
                   align="center", font=("Arial", 20, "normal"))

    def increase_score(self):
        self.score += 1
        if self.score > self.high_score:
            self.high_score = self.score
        self.update_scoreboard()

    def reset(self):
        self.score = 0
        self.update_scoreboard()

    def game_over(self):
        self.game_over_text = turtle.Turtle()
        self.game_over_text.hideturtle()
        self.game_over_text.penup()
        self.game_over_text.color("white")
        self.game_over_text.goto(0, 0)
        self.game_over_text.write("GAME OVER", align="center", font=("Arial", 24, "normal"))
        self.show_restart_button()

    def show_restart_button(self):
        self.restart_button = turtle.Turtle("square")
        self.restart_button.shapesize(stretch_wid=2, stretch_len=6)
        self.restart_button.color("white")
        self.restart_button.penup()
        self.restart_button.goto(0, -60)
        self.restart_button.showturtle()

        self.restart_label = turtle.Turtle()
        self.restart_label.hideturtle()
        self.restart_label.penup()
        self.restart_label.color("black")
        self.restart_label.goto(0, -68)
        self.restart_label.write("RESTART", align="center", font=("Arial", 14, "bold"))

    def hide_restart_button(self):
        if self.restart_button:
            self.restart_button.hideturtle()
            self.restart_button.goto(1000, 1000)
            self.restart_button = None
        if self.restart_label:
            self.restart_label.clear()
            self.restart_label = None
        if self.game_over_text:
            self.game_over_text.clear()
            self.game_over_text = None