# Use a shared model in a tool

[Get access](https://saylek.com/docs/share-and-use-access) first. Use your own account. Choose a model suitable for the task and a provider you trust with the input.

## Claude Code

You need Claude Code, a model that can call tools and the [Saylek CLI](https://saylek.com/docs/connect-anthropic). Use WSL2 on Windows.

Sign in:

```bash
saylek login
```

In a project folder with only public sample files, replace MODEL_ID with the exact ID you chose in Models:

```bash
saylek claude --model MODEL_ID
```

The Saylek CLI creates its own key on first launch. For a first check, ask “Read README.md and name the first example file it links to. Do not edit anything.” Check the answer against the file and review any tool request before allowing it.

If you prefer manual setup, use the [Anthropic Messages instructions](https://saylek.com/docs/connect-anthropic). Keep any copied settings private.

## Open WebUI

On an instance you administer, open **Settings → Admin → Connections**. Add an OpenAI-compatible connection using the base URL below and a dedicated Saylek application key. On shared instances, check who can use the connection before saving.

```text
https://api.saylek.com/v1
```

Choose your model. Ask “What is a GPU? Answer in one sentence.” Verify the selected connection returned the answer. A model appearing in a list only confirms discovery. [More about app setup](https://saylek.com/docs/first-answer-in-an-app).

## Ollama

On the computer running Ollama, [connect your existing runtime](https://saylek.com/docs/use-your-existing-runtime). Keep it running. On the other device, sign into the same account or accept a model invitation on a separate account. Run [one example](README.md#get-one-reply) there with that account's own key. Never give a collaborator your key.
