import os
import random
from openrouter import OpenRouter
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv

load_dotenv()

app = App(token=os.environ["SLACK_BOT_TOKEN"])

@app.event("member_joined_channel")
def joined(event, say):
    if event["channel"] == os.environ["SLACK_CHANNEL"]:
        say(f'Yo wassup <@{event["user"]}>! Merry Christmas :christmassy:')

@app.command("/walahi")
def walahi(ack, respond, command):
    ack()
    respond("wala hee hee")

@app.command("/gimme-ur-roblox-account")
def roblox(ack, respond, command):
    ack()
    respond("yo my account is dancejjjjjjjjjjjjjjj or dancejjjjjjjjjjnoVNG (to escape from VNG dictatorship)")

if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()