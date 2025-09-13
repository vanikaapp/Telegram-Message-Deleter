#!/usr/bin/env python3
"""
Telegram Message Deleter
Deletes messages from the verified CryptoG0D channel using the correct chat ID.
"""

import os
import asyncio
from telethon import TelegramClient
from telethon.errors import ChannelPrivateError, ChatAdminRequiredError, MessageDeleteForbiddenError
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get credentials from environment
api_id_raw = os.getenv('TELEGRAM_API_ID', '')
api_hash = os.getenv('TELEGRAM_API_HASH', '')
chat_id = os.getenv('TELEGRAM_CHAT_ID', '')

# Clean API ID
api_id = ''.join(filter(str.isdigit, api_id_raw))
if not api_id:
    print("❌ Error: TELEGRAM_API_ID is missing or invalid in .env file")
    exit(1)

api_id = int(api_id)
print(f"Using API_ID: {api_id}")
print(f"Target Chat ID: {chat_id}")

if not api_hash or not chat_id:
    print("❌ Error: Missing TELEGRAM_API_HASH or TELEGRAM_CHAT_ID in .env file")
    exit(1)

print("\n🗑️  Telegram Message Deleter")
print("=" * 30)
print(f"Target: CryptoG0D Channel ({chat_id})")
print("\n⚠️  WARNING: This will delete messages permanently!")
print("⚠️  Make sure you have admin rights in the channel.\n")

async def delete_messages():
    # Use the existing session from chat detection
    client = TelegramClient('user_phone_session', api_id, api_hash)
    
    try:
        await client.start()
        print("✅ Connected to Telegram successfully!\n")
        
        # Get the chat entity
        try:
            chat = await client.get_entity(int(chat_id))
            print(f"📍 Found chat: {getattr(chat, 'title', 'Unknown')}")
            print(f"   ID: {chat.id}")
            print(f"   Type: {type(chat).__name__}\n")
        except Exception as e:
            print(f"❌ Error finding chat: {e}")
            return
        
        # Fetch and delete messages continuously
        print("\n📥 Starting continuous message deletion...")
        print("⚠️  Press Ctrl+C to stop the deletion process at any time.")
        
        total_deleted = 0
        batch_size = 100  # Process in batches for better performance
        
        # Confirmation before starting continuous deletion
        print("\n⚠️  WARNING: This will continuously delete ALL messages until stopped!")
        confirmation = input("\nType 'DELETE' to confirm continuous deletion: ")
        
        if confirmation != 'DELETE':
            print("❌ Deletion cancelled.")
            return
        
        # Continuous deletion loop
        print("\n🗑️  Starting continuous message deletion...")
        
        try:
            while True:
                # Fetch a batch of messages
                messages = []
                async for message in client.iter_messages(chat, limit=batch_size):
                    messages.append(message)
                
                if not messages:
                    print("\n🎉 All messages have been deleted! No more messages found.")
                    break
                
                print(f"\n📦 Processing batch of {len(messages)} messages...")
                batch_deleted = 0
                
                # Delete messages in current batch
                for i, message in enumerate(messages):
                    try:
                        await client.delete_messages(chat, message.id)
                        batch_deleted += 1
                        total_deleted += 1
                        print(f"✅ Deleted message {total_deleted} (ID: {message.id})")
                        
                        # Rate limiting - wait a bit between deletions
                        await asyncio.sleep(0.1)
                        
                    except Exception as e:
                        print(f"❌ Failed to delete message {message.id}: {e}")
                
                print(f"📊 Batch complete: {batch_deleted}/{len(messages)} deleted. Total deleted: {total_deleted}")
                
                # Small delay between batches
                await asyncio.sleep(1)
        
        except KeyboardInterrupt:
            print(f"\n⏹️  Deletion stopped by user. Total messages deleted: {total_deleted}")
        except Exception as e:
            print(f"\n❌ Error during deletion: {e}")
            print(f"📊 Total messages deleted before error: {total_deleted}")
        
        print(f"\n🏁 Final count: {total_deleted} messages deleted.")
        
    except ChannelPrivateError:
        print("❌ Error: Channel is private or you don't have access")
    except ChatAdminRequiredError:
        print("❌ Error: Admin rights required to delete messages")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure you're an admin in the CryptoG0D channel")
        print("2. Ensure you have 'Delete Messages' permission")
        print("3. Try running the chat detector script first to refresh your session")
    
    finally:
        await client.disconnect()

if __name__ == '__main__':
    asyncio.run(delete_messages())