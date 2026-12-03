from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from parse import parse
from pathlib import Path

LOG_FILE = Path(__file__).parent.parent / "mcp.log"
def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))
mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    log(f"top_scorers(how_many={how_many!r})")
    return [str(player) for player in stats.top_scorers(how_many)]

@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return the players in a given team in the NHL 2024-25 season."""
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team)]

@mcp.tool()
def query_players(query: str) -> list[str]:
    log(f"query_players(query={query!r})")
    matcher = parse(query)
    """Return the players that match the query in the NHL 2024-25 season.
       Syntax: team = <name> <operator> <attribute> >= <number> <operator> <attribute> < <number>
       Query examples: team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
                       team = PHI and assists >= 10 and not (goals < 10 or team = EDM and points >= 50)
                       team = EDM or assists >= 10
                       team = PHI and not (goals > 20)"""
    return [str(player) for player in stats.matches(matcher)]


if __name__ == "__main__":
    mcp.run()
