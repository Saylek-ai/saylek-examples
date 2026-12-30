# Use a local AI model from another device

Run a model on one computer and get an answer in Python, Node.js or curl on another. [Saylek](https://saylek.com) connects your app to a model you run or someone shares with you. The computer running the model needs to be online. Your app needs no Saylek installation.

**Want to change models without editing your app?** Get [one reply](#get-one-reply) first, then [try the Coder alias](#switch-models-without-changing-your-code).

## Get one reply

1. **Choose a chat model.** [Connect Ollama, LM Studio, llama.cpp or vLLM](https://saylek.com/docs/use-your-existing-runtime), or [accept an invitation](https://saylek.com/docs/share-and-use-access). Copy the exact model ID from [Models](https://saylek.com/models).
2. **Create your own key** in [Applications](https://saylek.com/applications). Even when someone shares their model, use your own key.
3. **Download these examples** and open the folder.

```bash
git clone https://github.com/Saylek-ai/saylek-examples.git
cd saylek-examples
```

### Set up your terminal

Pick one shell. Enter the key at the hidden prompt. Keep this terminal open.

**Bash** on macOS or Linux · if your terminal uses zsh, run `bash` first

```bash
read -rsp "Saylek key: " SAYLEK_API_KEY
echo
export SAYLEK_API_KEY
read -rp "Model ID: " SAYLEK_MODEL
export SAYLEK_MODEL
```

**PowerShell 7.1+** · the hidden prompt requires a newer shell than Windows PowerShell 5.1

```powershell
$env:SAYLEK_API_KEY = Read-Host "Saylek key" -MaskInput
$env:SAYLEK_MODEL = Read-Host "Model ID"
```

### Run one example

Each sends the same public question, “What is a GPU? Answer in one sentence.” Requests go through Saylek to the serving computer. [Check how requests are handled](https://saylek.com/docs/privacy-and-egress) before using private data. Keep keys out of screenshots, source files and agent prompts. Inspect replies and model identifiers for private details before sharing any output.

**[Python 3.10+](first_reply.py)** · standard library

```bash
python3 first_reply.py
```

On Windows with the Python launcher:

```powershell
py first_reply.py
```

**[Node.js 22+](first_reply.mjs)** · run in a terminal, never embed a key in a browser app

```bash
node first_reply.mjs
```

**[Bash](first_reply.sh)** · curl 7.84+ and jq

```bash
bash first_reply.sh
```

The first reply can take longer while the model loads. Each example waits up to three minutes. Look for a nonempty `answer`. A direct model request normally has no alias header, so `served_model` is null. Example output:

```json
{
  "answer": "A GPU is a processor that handles many calculations at once.",
  "served_model": null
}
```

## Switch models without changing your code

With one chat model, you can verify an alias through step 3. To see a switch, you need two different chat models available to your account. Your app keeps requesting `Coder` while you change the selection on Saylek.

1. In [Models](https://saylek.com/models), choose **Add alias**. Pick an unused name such as **Coder** and select one chat model. If that name is already a model ID or alias, use another name throughout.
2. Set the model in the same terminal. In Bash use `export SAYLEK_MODEL=Coder`. In PowerShell use `$env:SAYLEK_MODEL = "Coder"`.
3. Run your example again. Check for a nonempty answer and the expected model in `served_model`, read from the `X-Saylek-Served-Model` response header. Bash retains URL encoding. This header identifies a model, not a computer. A missing header cannot confirm a switch.
4. In **Models**, open your alias and choose **Edit models**. Select the second model, clear the first and save. Wait a few seconds. Repeat the same command. Check that you received an answer and `served_model` now identifies the second model.

If you leave multiple models selected, any eligible one can answer. Selection order does not set priority. The alias belongs to your account. [See the API contract](https://saylek.com/docs/api-reference#model-ids-and-your-aliases).

## Connect a tool

[Step-by-step examples for Claude Code, Open WebUI and Ollama](tools.md)

| Goal | Start here |
| --- | --- |
| Use Claude Code with a tool-capable model | [CLI setup and sign-in](https://saylek.com/docs/connect-anthropic) |
| Use Open WebUI | [Add a connection and verify one reply](https://saylek.com/docs/first-answer-in-an-app) |
| Connect an OpenAI-compatible client | [Chat Completions setup and limitations](https://saylek.com/docs/connect-openai) |
| Let a teammate use your Ollama model | [Choose models and invite someone](https://saylek.com/docs/share-and-use-access) |

The base URL is `https://api.saylek.com/v1`. These examples use Chat Completions. A client that requires stored Responses API conversations, including Codex CLI, cannot use this endpoint directly. Text chat alone does not establish tool support.

## Check the examples offline

No key or model is required for this check. On macOS, Linux or WSL2 with Python 3.10+, Node.js 22+, Bash, curl 7.84+ and jq installed, run:

```bash
python3 verify.py
```

The script runs temporary copies of the clients against a local test server. It checks requests, example replies, alias headers and common failures. Live model availability and tool compatibility require separate verification.

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| 401 or 403 | Check your own application key and account access. Rotate an exposed key immediately. |
| 404 or no model | Check the exact ID and whether your account can use the model. |
| 429 | Wait before trying again. Respect the service’s retry interval. |
| 503 or timeout | Check that the model is online and available. Avoid repeated automatic requests. |
| Unchanged serving ID | Confirm the alias has exactly one new selection. Compare the header, not the chat text. |

Close the terminal when done. Environment variables are visible to child processes. Remove test aliases you created and revoke disposable keys in Applications.

[More help](https://saylek.com/docs/troubleshooting) · [Report a problem privately](https://saylek.com/support) · [MIT license](LICENSE)

The MIT license covers this repository's examples and documentation. It does not license Saylek's service, other software or trademarks.
