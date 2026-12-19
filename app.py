import os
from openrouter import OpenRouter
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv

import logging; logging.basicConfig(level=logging.DEBUG)

load_dotenv()

app = App(token=os.environ["SLACK_BOT_TOKEN"])


@app.event("member_joined_channel")
def joined(event, say):
    if event["channel"] == os.environ["SLACK_CHANNEL"]:
        say(f'Yo wassup <@{event["user"]}>! Merry Christmas :christmassy:')

@app.command("/gimme-my-id")
def me(ack, respond, command):
    ack()
    respond(f':slack: Here is your *Slack ID*: `{command["user_id"]}`')

@app.command("/fortune-cookie")
def cookie(ack, respond, command):
    ack()
    respond(f':cat-derp: <@{command["user_id"]}> is opening the wrapper and smelling the cookie...')
    client = OpenRouter(
        api_key=os.environ["HACKCLUB_AI_API"],
        server_url="https://ai.hackclub.com/proxy/v1"
    )
    response = client.chat.send(
        model="deepseek/deepseek-v4.1-flash-1214",
        messages=[
            {"role": "user", "content": "Write a single fortune cookie message. Output only the message text, with no quotes, intro, or extra formatting."}
        ],
        stream=False
    )
    respond(f':fortune_cookie: <@{command["user_id"]}> *cracked* the fortune cookie and saw: _{response.choices[0].message.content}_')

if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()