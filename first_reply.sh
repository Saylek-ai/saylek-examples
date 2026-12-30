#!/usr/bin/env bash
# Bash, curl 7.84+ and jq. Keep the key out of curl's command line.
set -euo pipefail
: "${SAYLEK_API_KEY:?Set SAYLEK_API_KEY first}"
: "${SAYLEK_MODEL:?Set SAYLEK_MODEL first}"
[[ "$SAYLEK_API_KEY" != *$'\n'* && "$SAYLEK_API_KEY" != *$'\r'* ]] || exit 1
payload=$(jq -nc --arg model "$SAYLEK_MODEL" \
  '{model:$model,messages:[{role:"user",content:"What is a GPU? Answer in one sentence."}]}')
result=$(printf 'Authorization: Bearer %s\n' "$SAYLEK_API_KEY" |
  curl -q --silent --show-error --fail --max-time 180 --header @- \
    --header 'Content-Type: application/json' --data "$payload" \
    --write-out '\n%{response_code}:%header{x-saylek-served-model}' \
    https://api.saylek.com/v1/chat/completions)
metadata=${result##*$'\n'}
[[ "$metadata" == 2[0-9][0-9]:* ]] || { echo "Unexpected HTTP status" >&2; exit 1; }
printf '%s' "${result%$'\n'*}" | jq -e --arg served "${metadata#*:}" '
  .choices[0].message.content | select(type=="string" and test("\\S")) |
  {answer:., served_model:(if $served=="" then null else $served end)}'
