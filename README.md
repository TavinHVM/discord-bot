# Discord Bot - Call Notifications

A Discord bot that monitors voice channel activity and sends webhook notifications when users join or leave voice calls. Perfect for tracking team availability and coordination.

## Features

- 🔔 Real-time notifications when users join/leave voice channels
- 🎯 Webhook integration for external service communication
- 🔐 Secure environment variable configuration
- 👤 User and channel tracking with ID logging
- ⚡ Automatic status detection on bot startup

## Prerequisites

- Python 3.8 or higher
- Discord Bot Token
- Webhook URL for notifications
- Discord User ID for tracking

## Installation

1. Clone the repository:
```bash
git clone https://github.com/TavinHVM/discord-bot.git
cd discord-bot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate      # On macOS/Linux
```

3. Install dependencies:
```bash
pip install discord.py python-dotenv requests
```

4. Set up environment variables:
```bash
cp .env.example .env
```

5. Edit `.env` with your configuration:
```
DISCORD_TOKEN=your_discord_token_here
WEBHOOK_URL=your_webhook_url_here
MY_ID=your_discord_user_id
```

## Usage

Run the bot:
```bash
python discord_bot.py
```

The bot will:
- Connect to Discord
- Check if you're already in a voice call on startup
- Monitor voice channel activity
- Send POST requests to your webhook URL with join/leave events

## Webhook Payload

The bot sends JSON payloads with the following structure:

**Join Event:**
```json
{
  "action": "joined",
  "user": "username#1234",
  "user_id": 123456789,
  "channel": "General",
  "channel_id": 987654321,
  "me_in_call": true
}
```

**Leave Event:**
```json
{
  "action": "left",
  "user": "username#1234",
  "user_id": 123456789,
  "channel": "General",
  "channel_id": 987654321,
  "me_in_call": false
}
```

## Configuration

All sensitive information is stored in `.env`:
- `DISCORD_TOKEN` - Your Discord bot token
- `WEBHOOK_URL` - Your webhook endpoint URL
- `MY_ID` - Your Discord user ID (for personal tracking)

**Never commit the `.env` file!** Use `.env.example` as a template.

## Project Structure

```
discord-bot/
├── discord_bot.py      # Main bot script
├── .env               # Environment variables (not tracked)
├── .env.example       # Environment template
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## Security

- All sensitive credentials are stored in `.env`
- The `.env` file is added to `.gitignore` to prevent accidental commits
- Use strong, unique tokens and secure webhook URLs

## Troubleshooting

**Bot not connecting:**
- Verify your `DISCORD_TOKEN` is correct
- Check that the bot has the required permissions in your server

**Webhooks not sending:**
- Confirm the `WEBHOOK_URL` is accessible
- Check network connectivity and firewall settings

**"Already in call" detection not working:**
- Verify the `MY_ID` matches your actual Discord user ID
- Ensure the bot has proper guild access permissions

## License

This project is open source and available under the MIT License.

## Author

Created by [@TavinHVM](https://github.com/TavinHVM)