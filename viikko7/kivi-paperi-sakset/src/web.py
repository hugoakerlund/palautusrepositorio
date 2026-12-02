"""Minimal web interface for the existing rock-paper-scissors game."""

import contextlib
import io
import os

from flask import Flask, redirect, render_template, request, session, url_for

from luo_peli import luo_peli
from tuomari import Tuomari

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or os.urandom(32)

MOVES = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
WIN_SCORE = 3
GAME_MODES = {
    "a": "Kaksi pelaajaa",
    "b": "Tekoäly",
    "c": "Parannettu tekoäly",
}


def _score():
    referee = Tuomari()
    referee.ekan_pisteet = session.get("player_score", 0)
    referee.tokan_pisteet = session.get("opponent_score", 0)
    referee.tasapelit = session.get("draws", 0)
    return referee


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        action = request.form.get("action")
        if action == "start":
            mode = request.form.get("mode")
            if mode in GAME_MODES:
                session.clear()
                session["mode"] = mode
            return redirect(url_for("index"))

        if action == "reset":
            mode = session.get("mode")
            session.clear()
            if mode in GAME_MODES:
                session["mode"] = mode
            return redirect(url_for("index"))

        mode = session.get("mode")
        player_move = request.form.get("player_move")
        opponent_move = request.form.get("opponent_move")
        current_score = _score()
        game_over = (current_score.ekan_pisteet >= WIN_SCORE \
                     and current_score.ekan_pisteet - current_score.tokan_pisteet >= 2
                     or current_score.tokan_pisteet >= WIN_SCORE \
                     and current_score.tokan_pisteet - current_score.ekan_pisteet >= 2)
        if mode in GAME_MODES and not game_over and player_move in MOVES:
            if mode == "a":
                if opponent_move not in MOVES:
                    return redirect(url_for("index"))
            else:
                # Rebuild AI state by replaying this browser's earlier moves.
                game = luo_peli(mode)
                with contextlib.redirect_stdout(io.StringIO()):
                    if mode == "b":
                        for _ in range(session.get("rounds", 0) % 3):
                            game._toisen_siirto("")
                    else:
                        for previous_move in session.get("memory", []):
                            game._toisen_siirto(previous_move)
                    opponent_move = game._toisen_siirto(player_move)
                if mode == "c":
                    session["memory"] = (session.get("memory", []) + [player_move])[-10:]

            referee = _score()
            referee.kirjaa_siirto(player_move, opponent_move)
            session["player_score"] = referee.ekan_pisteet
            session["opponent_score"] = referee.tokan_pisteet
            session["draws"] = referee.tasapelit
            session["rounds"] = session.get("rounds", 0) + 1
            history = session.get("history", [])
            history.append((player_move, opponent_move))
            session["history"] = history
            return redirect(url_for("index"))

    mode = session.get("mode")
    score = _score() if mode in GAME_MODES else None
    winner = None

    if score and score.ekan_pisteet >= WIN_SCORE \
            and score.ekan_pisteet - score.tokan_pisteet >= 2:
        winner = "Sinä voitit!"

    elif score and score.tokan_pisteet >= WIN_SCORE \
            and score.tokan_pisteet - score.ekan_pisteet >= 2:
        winner = "Vastustaja voitti!"

    return render_template(
        "index.html",
        modes=GAME_MODES,
        moves=MOVES,
        mode=mode,
        mode_name=GAME_MODES.get(mode),
        score=score,
        winner=winner,
        history=session.get("history", []),
    )


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
