# Auto Reply Chatbot

A small chatbot that answers your messages by itself, in English and Hinglish. It matches words in your message to a list of replies. It needs Python 3 and nothing else.

```
python chatbot.py
```

```
You: hey, how are you?
Bot: Badhiya! Tum batao?
```

## Teach it new answers

Open `replies.json` and add a line to `rules`:

```json
{ "words": ["pizza", "momo"], "replies": ["Yes please!"] }
```

`{time}` and `{date}` in a reply turn into the current time and date.

## Also here

`time_capsule.py` locks a secret message until a time you choose. The message is saved as plain text in `time_capsule.txt`, so anyone who opens that file can read it early.
