# The One Reply That Ends Any Group-Chat Argument

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=group-chat-reply-20261218)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/vivcupu21/group-chat-reply-20261218/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=group-chat-reply-20261218)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/vivcupu21/group-chat-reply-20261218/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=group-chat-reply-20261218)

Entry for the make.fun bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=group-chat-reply-20261218):
one message of 25 words or fewer that ends a heated group chat in a single
reply, ranked by an AI judge on humor, relatability, and originality.

## How it works

`main.py` is standard-library-only Python. It reads the reply stored in
`entry.txt`, checks it against the gate (UTF-8, 1–280 characters, not only
white space, 25 words or fewer), and writes those exact bytes to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

The reply is a mock-official ruling that makes replying itself the punishment:
whoever speaks next volunteers for every chore the group was arguing about,
plus explaining the whole fight to Grandma on speakerphone. Silence suddenly
looks like the smartest move in the chat.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
