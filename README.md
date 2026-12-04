# 📚 Telegram Word of the Day Bot

A simple Python Telegram bot that automatically fetches the **Word of the Day** from [Vocabulary.com](https://www.vocabulary.com/word-of-the-day/) and sends it to all registered Telegram groups.

## ✨ Features

- Automatically fetches the daily word from Vocabulary.com.
- Includes the word's explanation.
- Adds an interactive button linking to the word's Vocabulary.com page.
- Sends the daily word to all registered Telegram groups.
- Automatically discovers and saves groups that interact with the bot.
- Checks for a new word every 3 hours.
- Stores registered groups in a local JSON file.

## 🛠️ Requirements

- Python 3.10+
- A Telegram Bot Token
- Python packages:
  - `requests`
  - `beautifulsoup4`

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/TorhamDev/YOUR_REPOSITORY.git
cd Banana-Daily-Word-Bot
```

**2. Install dependencies**

```bash
pip install requests beautifulsoup4
```

**3. Configure your Telegram bot token**

Set your bot token as an environment variable.

Linux/macOS:

```bash
export TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
```

Windows PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
```

**4. Run the bot**

```bash
python main.py
```

## ⚙️ Configuration

The following settings can be found in the Python source code:

| Variable         | Description                                       |
| ---------------- | ------------------------------------------------- |
| `DAILY_WORD_URL` | Vocabulary.com Word of the Day URL                |
| `GROUPS_FILE`    | JSON file used to store registered groups         |
| `LAST_WOTD_DATE` | Tracks the last date a word was successfully sent |
| `TOKEN`          | Telegram bot authentication token                 |

## ⏰ How It Works

1. The bot checks Telegram updates to discover groups.
2. Registered group IDs and names are saved in `groups.json`.
3. It fetches the current Word of the Day from Vocabulary.com.
4. The word and its explanation are formatted into a message.
5. The message is sent to all registered groups.
6. The bot waits 3 hours before checking again.
7. It avoids sending the same day's word repeatedly while the process is running.

**Note:** The last sent date is currently stored in memory. Restarting the bot resets this value, so persistent date storage is recommended for production use.

## 📁 Project Structure

```text
.
├── main.py
├── groups.json
└── README.md
```

## 🔒 Security

- Never commit your Telegram bot token to GitHub.
- Use environment variables to store sensitive credentials.
- If your bot token is exposed, regenerate it through [@BotFather](https://t.me/BotFather).

## 🚀 Future Improvements

- Persistent storage for the last sent date.
- Better error handling and automatic retries.
- Configurable sending schedules.
- Logging instead of print statements.
- Support for additional word sources.

## 📄 License

This project is open-source. Feel free to modify and improve it.

---

**Disclaimer:** Only this `README.md` file was written using AI.
