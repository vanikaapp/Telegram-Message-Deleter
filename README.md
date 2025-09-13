# 🚀 Telegram Message Management Tools

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Telegram](https://img.shields.io/badge/Telegram-API-blue.svg)](https://core.telegram.org/api)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)](#)

> 🔧 **Professional Telegram automation tools for chat management and message deletion**

A powerful suite of Python scripts designed to help you manage your Telegram channels and groups efficiently. Whether you need to clean up messages or discover chat information, these tools have you covered!

---

## 📋 Table of Contents

- [✨ Features](#-features)
- [🛠️ Tools Overview](#️-tools-overview)
- [⚡ Quick Start](#-quick-start)
- [📖 Detailed Usage](#-detailed-usage)
- [🔧 Configuration](#-configuration)
- [⚠️ Important Notes](#️-important-notes)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## ✨ Features

🎯 **Chat Discovery**
- 📊 List all your Telegram chats with detailed information
- 🔍 Find chat IDs, names, types, and member counts
- 💾 Export chat data to JSON for backup
- 🎭 Support for channels, groups, and private chats

🗑️ **Message Management**
- 🔥 Bulk delete messages from channels/groups
- ⚡ Continuous deletion until all messages are removed
- 🛡️ Built-in safety confirmations
- 📈 Real-time progress tracking
- ⏸️ Manual stop capability (Ctrl+C)

---

## 🛠️ Tools Overview

### 1. 🔍 **Chat Detector** (`telegram_user_chat_detector.py`)

Discover and analyze all your Telegram chats with comprehensive details.

**Key Features:**
- 📱 User authentication (phone number)
- 📋 Complete chat listing with IDs and metadata
- 🏷️ Organized by chat type (channels, groups, users)
- 💾 JSON export functionality
- 🎯 Target chat verification

### 2. 🗑️ **Message Deleter** (`delete_messages.py`)

Powerful tool for bulk message deletion from Telegram channels.

**Key Features:**
- 🔄 Continuous deletion (no message limits)
- 📊 Batch processing for optimal performance
- ⚡ Real-time progress updates
- 🛡️ Safety confirmations
- ⏹️ Graceful interruption handling

---

## ⚡ Quick Start

### 📋 Prerequisites

```bash
# Install required packages
pip install telethon python-dotenv
```

### 🔑 Setup

1. **Get Telegram API credentials:**
   - Visit [my.telegram.org](https://my.telegram.org)
   - Create a new application
   - Note your `API_ID` and `API_HASH`

2. **Create `.env` file:**
   ```env
   TELEGRAM_API_ID=your_api_id_here
   TELEGRAM_API_HASH=your_api_hash_here
   TELEGRAM_BOT_TOKEN=your_bot_token_here
   TELEGRAM_CHAT_ID=your_target_chat_id_here
   ```

### 🚀 Usage

#### Step 1: Discover Your Chats
```bash
python3 telegram_user_chat_detector.py
```
- Enter your phone number when prompted
- Enter the verification code from Telegram
- Browse your chats and find the target chat ID
- Update your `.env` file with the correct `TELEGRAM_CHAT_ID`

#### Step 2: Delete Messages
```bash
python3 delete_messages.py
```
- Confirm deletion by typing `DELETE`
- Monitor progress in real-time
- Press `Ctrl+C` to stop anytime

---

## 📖 Detailed Usage

### 🔍 Chat Detector Deep Dive

```bash
$ python3 telegram_user_chat_detector.py
```

**What it does:**
1. 🔐 Authenticates using your phone number
2. 📊 Scans all accessible chats
3. 📋 Displays organized chat information:
   - Chat ID (short and full format)
   - Chat name and type
   - Member count (for groups/channels)
   - Unread message count
4. 💾 Saves data to `telegram_user_chats.json`
5. 🎯 Checks if your target chat ID is valid

**Sample Output:**
```
📱 CHANNELS:
  • CryptoG0D
    ID: -1002401040043 | Full ID: -1002401040043
    Members: 1,234 | Unread: 0

💬 GROUPS:
  • My Trading Group
    ID: -1001234567890 | Full ID: -1001234567890
    Members: 56 | Unread: 3
```

### 🗑️ Message Deleter Deep Dive

```bash
$ python3 delete_messages.py
```

**Process Flow:**
1. 🔐 Connects using bot token
2. ✅ Verifies chat access and permissions
3. ⚠️ Shows safety warning
4. 🔄 Continuous deletion loop:
   - Fetches messages in batches of 100
   - Deletes each message with progress tracking
   - Continues until no messages remain
5. 📊 Shows final deletion statistics

**Sample Output:**
```
🗑️  Starting continuous message deletion...
⚠️  Press Ctrl+C to stop the deletion process at any time.

📦 Processing batch of 100 messages...
✅ Deleted message 1 (ID: 12345)
✅ Deleted message 2 (ID: 12346)
...
📊 Batch complete: 100/100 deleted. Total deleted: 100

🎉 All messages have been deleted! No more messages found.
🏁 Final count: 1,247 messages deleted.
```

---

## 🔧 Configuration

### 📁 Environment Variables

| Variable | Description | Required | Example |
|----------|-------------|----------|----------|
| `TELEGRAM_API_ID` | Your Telegram API ID | ✅ | `12345678` |
| `TELEGRAM_API_HASH` | Your Telegram API Hash | ✅ | `abcdef1234567890` |
| `TELEGRAM_BOT_TOKEN` | Your bot token (for deletion) | ✅ | `123456:ABC-DEF...` |
| `TELEGRAM_CHAT_ID` | Target chat ID | ✅ | `-1002401040043` |

### 🎛️ Customization Options

**In `delete_messages.py`:**
- `batch_size = 100` - Messages per batch
- `await asyncio.sleep(0.1)` - Delay between deletions
- `await asyncio.sleep(1)` - Delay between batches

---

## ⚠️ Important Notes

### 🔒 Security
- 🚫 **Never commit your `.env` file** - it contains sensitive credentials
- 🔐 Keep your API credentials secure
- 🗑️ Session files are automatically excluded from Git

### 🛡️ Permissions
- 👑 You need **admin rights** in the target channel/group
- 🗑️ **"Delete Messages"** permission is required
- 📱 For chat detection, use your personal account (not bot)

### ⚡ Rate Limits
- 🐌 Built-in delays prevent API rate limiting
- 📊 Batch processing optimizes performance
- ⏸️ You can always stop with `Ctrl+C`

### 🔄 Recovery
- ❌ **Message deletion is permanent** - no undo!
- 💾 Consider backing up important messages first
- 🎯 Test with a small group before using on large channels

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. 🍴 Fork the repository
2. 🌿 Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🔄 Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🆘 Support

If you encounter any issues or have questions:

1. 📖 Check this README thoroughly
2. 🔍 Search existing issues
3. 🆕 Create a new issue with detailed information

---

<div align="center">

**⭐ If this project helped you, please give it a star! ⭐**

*Made with ❤️ for the Telegram community*

</div>