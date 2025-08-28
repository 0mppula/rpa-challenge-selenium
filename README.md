# RPA Challenge Automation

This project automates the [RPA Challenge](https://rpachallenge.com/) form-filling task using Python and Selenium.

## Why Selenium?

I chose to implement this project with **Selenium** because:

-   I already have prior experience building automation scripts with **Selenium** and **Robot Framework**, which made it a natural fit.
-   Selenium provides robust browser automation capabilities with full control over the DOM, making it reliable for dynamic form-filling tasks.
-   It integrates seamlessly with Python and supports features like headless mode, custom waits, and cross-platform execution.
-   Compared to alternative methods (e.g., HTTP requests or direct API calls), Selenium allows automation that closely simulates real user interactions this matches the intent of the RPA Challenge.

This familiarity and flexibility ensured I could implement and debug the solution efficiently while keeping the code maintainable and extendable.

## Features

-   Automatically fills out multiple records from an Excel file.
-   Keeps the browser open after execution for debugging (optional).
-   Compatible with Windows, macOS, and Linux.

## Requirements

Python 3.9 or higher and the following Python packages:

-   selenium==4.35.0
-   webdriver-manager==4.0.2
-   pandas==2.3.2

## Install all dependencies with:

```bash
pip install -r requirements.txt
```

## Setup

1. Clone or download this repository.
2. Download the data from [RPA Challenge](https://rpachallenge.com/) or use the included sample file (`data.xlsx`).
3. Ensure your data file has columns matching the form fields:
    - First Name
    - Last Name
    - Company Name
    - Role in Company
    - Address
    - Email
    - Phone Number
4. Update `main.py` to point to your data file if necessary.

## Usage

Run the automation script:

```bash
python main.py
```

## How It Works

1. Loads your data from Excel using pandas.
2. Opens Chrome using Selenium WebDriver.
3. Navigates to [RPA Challenge](https://rpachallenge.com/).
4. Fills the form fields for each record automatically.
5. Submits the form.
6. Optionally closes the browser (or keeps it open for inspection).

## Notes

-   ChromeDriver is automatically installed using `webdriver-manager`.
-   Make sure the field names in your data file match exactly the form labels.
-   Adjust `time.sleep()` delays in `main.py` if necessary to avoid skipping fields.

## License

This project is released under the MIT License.
