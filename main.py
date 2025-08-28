import time
from automation import RPAChallengeBot
from data_loader import load_data


def main():
    # Ensure file is in repo root
    data = load_data("data.xlsx")

    # Initialize the bot
    bot = RPAChallengeBot()

    # Start the bot
    bot.start_challenge()

    # Measure performance
    start = time.perf_counter()

    # Loop through each record and fill the form
    for record in data:
        bot.fill_form(record)

    end = time.perf_counter()

    # Quit the bot
    bot.quit()

    # Log the execution time
    print(f"Execution time: {(end - start)*1000:.2f} ms")


if __name__ == "__main__":
    main()
