# Kurigram Multi-Account Bot

A fully button-driven Telegram Multi-Account Controller Bot built with **Kurigram 2.2.27**.

---

## Features

- **Multi-Account Login & Management**:
  - **Total Accounts**: Live counter showing total saved and active accounts.
  - **Add Account**: Supports two methods:
    1. Direct **Pyrogram / Kurigram String Session** input.
    2. Interactive **Phone Number + OTP + 2FA Password** login directly inside Telegram chat.
  - **Remove Account**: 1-click removal with inline buttons.
  - **Accounts List**: Displays all accounts with full details (Name, Username, ID, Phone, Status).
  - **Check Spam**: Automatically queries `@SpamBot` for every active account and generates a health/restriction report.

- **GC & DM Broadcast with Account Attribution**:
  - **1x Broadcast**: Single broadcast across all joined Groups (GC) or DMs.
  - **Auto-Loop Broadcast (Continuous Auto-Restart)**:
    - Broadcasts across all accounts and automatically pauses for the configured loop interval before restarting the next round.
    - Real-time round progress reports with Name & @Username of each account.
    - Runs continuously in the background until stopped via inline button.

- **Two-Level Custom Delays**:
  1. **Message Delay**: Interval between individual messages (0.5s to 10s or custom) to prevent floodwait.
  2. **Loop Interval**: Rest duration after a full broadcast round completes before auto-restarting (1m, 5m, 15m, 30m, 1h, or custom minutes).

- **Admin Management**:
  - Owner / SuperAdmin access control.
  - Add and remove sub-admins directly via inline buttons and Telegram user IDs.

---

## Installation & Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Credentials**:
   Edit `config.py` (or create `.env` from `.env.example`):
   ```python
   API_ID = 24855584                   # Your API ID from my.telegram.org
   API_HASH = "7709ffb9c445..."       # Your API HASH from my.telegram.org
   BOT_TOKEN = "123456:ABC-DEF..."     # Bot Token from @BotFather
   OWNER_ID = 6071470438              # Your Telegram Numeric ID
   ```

3. **Run the Bot**:
   ```bash
   python3 main.py
   ```
