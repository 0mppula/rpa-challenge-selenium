from data_loader import load_data
from automation import RPAChallengeBot


def main():
    # Ensure file is in repo root
    data = load_data("data.xlsx")

    # Initialize the bot
    bot = RPAChallengeBot()

    # Start the bot
    bot.start_challenge()

    # Quit the bot
    bot.quit()


if __name__ == "__main__":
    main()
