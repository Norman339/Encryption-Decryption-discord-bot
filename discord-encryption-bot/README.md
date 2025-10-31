Minimal Discord bot (commands-only)

Run (PowerShell):

python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt

# set token for current shell
$env:DISCORD_TOKEN="YOUR_BOT_TOKEN"

# start bot
python "src\bot\gateway.py"

Notes:
- Ensure MESSAGE CONTENT INTENT is enabled in Discord Developer Portal.
- This project provides simple placeholder commands; replace with real functionality as needed.