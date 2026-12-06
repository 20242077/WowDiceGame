from game.core.game import Game
from game.network import Guest, Host
from game.ui.menu import run_menu
from game.ui.screen import run_screen

START_DIE = "basic_d6"
START_COINS = 3


def main() -> None:
    choice = run_menu()
    if choice is None:
        return

    net: Host | Guest
    if choice.mode == "host":
        if choice.player_count is None:
            return
        net = Host(choice.nickname, choice.player_count, choice.board)
    else:
        if choice.address is None:
            return
        net = Guest(choice.nickname, choice.address)

    game = Game.new(net.seed, net.players, net.board, START_DIE, start_coins=START_COINS)
    run_screen(game, net)


if __name__ == "__main__":
    main()
