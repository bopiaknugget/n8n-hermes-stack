# n8n HTTP Request Node

## Call Hermes route endpoint

Method:

```text
POST
```

URL:

```text
http://hermes:3000/route
```

Headers:

```json
{
  "Authorization": "Bearer CHANGE_THIS_INTERNAL_HERMES_TOKEN",
  "Content-Type": "application/json"
}
```

Body:

```json
{
  "user_id": "={{ $json.body.events[0].source.userId }}",
  "reply_token": "={{ $json.body.events[0].replyToken }}",
  "message": "={{ $json.body.events[0].message.text }}",
  "channel": "line"
}
```

## Switch node

Switch on:

```text
{{ $json.route }}
```

Cases:

```text
get_file
create_lead
ask_info
human_approval
unknown
```

## Confidence IF node

Expression:

```text
{{ $json.confidence >= 0.85 }}
```
