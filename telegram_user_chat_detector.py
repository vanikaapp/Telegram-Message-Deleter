#!/usr/bin/env python3
"""
Telegram User Chat Detector
Uses ONLY user authentication (phone number) to list all chats with detailed information.
This script explicitly avoids bot authentication.
"""

import os
import json
from telethon import TelegramClient
from telethon.tl.types import (
    Channel, Chat, User, 
    PeerChannel, PeerChat, PeerUser,
    ChannelParticipantsAdmins
)
from telethon.errors import ChannelPrivateError, ChatAdminRequiredError
import asyncio
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get credentials from environment
api_id_raw = os.getenv('TELEGRAM_API_ID', '')
api_hash = os.getenv('TELEGRAM_API_HASH', '')
target_chat_id = os.getenv('TELEGRAM_CHAT_ID', '')

# Clean API ID (remove any non-numeric characters)
api_id = ''.join(filter(str.isdigit, api_id_raw))
if not api_id:
    print("❌ Error: TELEGRAM_API_ID is missing or invalid in .env file")
    exit(1)

api_id = int(api_id)
print(f"Using API_ID: {api_id}")

if not api_hash:
    print("❌ Error: TELEGRAM_API_HASH is missing in .env file")
    exit(1)

print("\n🔐 Telegram User Chat Detector")
print("=" * 35)
print("This script will list ALL your Telegram chats with detailed information.")
print("⚠️  IMPORTANT: You MUST authenticate with your PERSONAL phone number.")
print("⚠️  DO NOT use bot tokens - this requires USER authentication only.\n")

async def main():
    # Create the client with a clean session name
    client = TelegramClient('user_phone_session', api_id, api_hash)
    
    try:
        # Force user authentication by providing a phone number prompt
        print("📱 Please enter your personal phone number (with country code, e.g., +1234567890):")
        phone = input("> ").strip()
        
        if not phone:
            print("❌ Phone number is required for user authentication.")
            return
        
        # Connect and authenticate as USER (not bot)
        await client.start(phone=phone)
        print("✅ Connected to Telegram successfully!\n")
        
        # Get user info
        me = await client.get_me()
        print(f"👤 Logged in as: {me.first_name} {me.last_name or ''} (@{me.username or 'no username'})")
        print(f"📱 Phone: {me.phone}")
        print(f"🤖 Is Bot: {me.bot}\n")
        
        if me.bot:
            print("❌ ERROR: You're still authenticated as a bot!")
            print("Please delete all .session files and try again with your personal phone number.")
            return
        
        print("🔍 Scanning all your Telegram chats...\n")
        
        # Get all dialogs (chats)
        dialogs = await client.get_dialogs()
        
        if not dialogs:
            print("❌ No chats found.")
            return
        
        # Organize chats by type
        chats_data = {
            'private_chats': [],
            'groups': [],
            'channels': [],
            'supergroups': [],
            'bots': []
        }
        
        total_chats = len(dialogs)
        print(f"📊 Found {total_chats} chats total\n")
        
        target_found = False
        
        for i, dialog in enumerate(dialogs, 1):
            entity = dialog.entity
            chat_info = {
                'id': entity.id,
                'name': getattr(entity, 'title', None) or getattr(entity, 'first_name', 'Unknown'),
                'username': getattr(entity, 'username', None),
                'type': type(entity).__name__,
                'unread_count': dialog.unread_count,
                'last_message_date': dialog.date.strftime('%Y-%m-%d %H:%M:%S') if dialog.date else 'Unknown'
            }
            
            # Add additional info based on chat type
            if isinstance(entity, Channel):
                chat_info.update({
                    'is_broadcast': entity.broadcast,
                    'is_megagroup': entity.megagroup,
                    'is_verified': getattr(entity, 'verified', False),
                    'is_scam': getattr(entity, 'scam', False),
                    'participants_count': getattr(entity, 'participants_count', 'Unknown')
                })
                
                if entity.broadcast:
                    chats_data['channels'].append(chat_info)
                else:
                    chats_data['supergroups'].append(chat_info)
                    
            elif isinstance(entity, Chat):
                chat_info.update({
                    'participants_count': getattr(entity, 'participants_count', 'Unknown'),
                    'is_deactivated': getattr(entity, 'deactivated', False)
                })
                chats_data['groups'].append(chat_info)
                
            elif isinstance(entity, User):
                chat_info.update({
                    'is_bot': entity.bot,
                    'is_verified': getattr(entity, 'verified', False),
                    'is_scam': getattr(entity, 'scam', False),
                    'last_name': getattr(entity, 'last_name', None)
                })
                
                if entity.bot:
                    chats_data['bots'].append(chat_info)
                else:
                    chats_data['private_chats'].append(chat_info)
            
            # Check if this is our target chat
            if target_chat_id:
                # Try different ID formats
                target_variations = [
                    target_chat_id,
                    target_chat_id.replace('-100', ''),
                    f"-100{entity.id}" if not str(entity.id).startswith('-') else str(entity.id)
                ]
                
                if str(entity.id) in target_variations or target_chat_id in target_variations:
                    target_found = True
                    print(f"🎯 TARGET CHAT FOUND: {chat_info['name']} (ID: {entity.id})")
                    print(f"   Full ID: -100{entity.id} | Short ID: {entity.id}")
            
            # Progress indicator
            if i % 10 == 0 or i == total_chats:
                print(f"⏳ Processed {i}/{total_chats} chats...")
        
        print("\n" + "=" * 60)
        print("📋 DETAILED CHAT LIST")
        print("=" * 60)
        
        # Display detailed list
        for chat_type, chats in chats_data.items():
            if chats:
                type_name = chat_type.replace('_', ' ').title()
                print(f"\n🔹 {type_name} ({len(chats)}):")
                
                for chat in chats:
                    username_str = f" (@{chat['username']})" if chat['username'] else ""
                    print(f"   • {chat['name']}{username_str}")
                    print(f"     ID: {chat['id']} | Full ID: -100{chat['id']} | Unread: {chat['unread_count']}")
                    if 'participants_count' in chat:
                        print(f"     Members: {chat['participants_count']}")
                    print()
        
        # Save detailed data to JSON
        output_file = 'telegram_user_chats.json'
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(chats_data, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"💾 Detailed chat data saved to: {output_file}")
        
        # Check target chat
        if target_chat_id:
            print(f"\n🎯 Target Chat Check:")
            print(f"   Looking for: {target_chat_id}")
            if target_found:
                print("   ✅ Target chat found in your chats!")
            else:
                print("   ❌ Target chat NOT found. Possible reasons:")
                print("      - You're not a member of this chat")
                print("      - The chat ID is incorrect")
                print("      - The chat is private and you don't have access")
                print("      - Try using a different ID format from the list above")
        
        print("\n✅ Chat detection completed!")
        print("\n💡 TIP: Use the 'Full ID' format (-100xxxxxxxxx) for message deletion scripts.")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Delete all .session files and try again")
        print("2. Make sure you're using your PERSONAL phone number, not a bot token")
        print("3. Ensure your .env file has correct TELEGRAM_API_ID and TELEGRAM_API_HASH")
        print("4. Check your internet connection")
    
    finally:
        await client.disconnect()

if __name__ == '__main__':
    # Clean up any existing sessions to force fresh authentication
    session_files = ['user_phone_session.session', 'user_session.session', 'chat_detector_session.session']
    for session_file in session_files:
        if os.path.exists(session_file):
            os.remove(session_file)
            print(f"🗑️  Removed old session: {session_file}")
    
    asyncio.run(main())