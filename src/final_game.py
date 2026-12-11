"""Launch Shooter's Paradise from the original project entry point."""

if __package__:
    from .shooters_paradise.game import Game
else:
    from shooters_paradise.game import Game


def main():
    Game().run()


if __name__ == "__main__":
    main()
