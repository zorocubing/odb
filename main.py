from discord import Intents, Client, Message
from responses import get_response
import os
from dotenv import load_dotenv

load_dotenv()

#Paste your DC token as a string below
TOKEN = os.getenv("TOKEN")

#Bot Setup
#1.Configure default intent, allow your bot to read user messages
intents = Intents.default() 
intents.message_content = True
client = Client(intents=intents) 


#To-do actions every time your bot goes online
@client.event
async def on_ready():
   print(f'{client.user} is now running')


#Handle incoming message
@client.event
async def on_message(message):
   #if bot is reading its own message, exit the function
   if message.author == client.user: 
       return
 
   username = message.author 
   user_message = message.content 
   channel = str(message.channel) 


   print(f'[{channel}] {username} : "{user_message}"')
   await send_message(message, user_message)


#Reply
async def send_message(message, user_message):
   if not user_message:
       print("Message was empty")
       return
 
   try:
       response = get_response(user_message)
       await message.channel.send(response)
   except Exception as e:
       print(e)


#Execution
client.run(token=TOKEN)
