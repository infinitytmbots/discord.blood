# Changelog

The six packages share a version. Upgrade the client and workers together when the store format changes.

## 0.1.0

First release for Blood 0.0.20. The [ping bot](examples/ping) registers a single server command separately from startup. It no longer replaces global commands when it connects.

### Client and gateway

- `discord` runs shards, dispatches events and caches servers, channels, members, messages, voice states and presences. `discord.Fake` records requests in offline tests.
- `discord.gateway` handles login, heartbeats, compression, close codes and session resume for a single shard. Scheduled heartbeats continue while reads are paused.
- `discord.store` keeps state in memory. `discord.redis` shares it across processes and can deliver events to workers.

### Messages and requests

- `discord.model` includes commands, interactions, permissions, intents, typed and raw events, and HTTP signature verification. Received messages retain file names, sizes, component and audio previews, media details and content scanning flags. The fake echoes sent components.
- `discord.rest` covers HTTP requests, webhooks, uploads and OAuth2. It limits requests per route and per bot, bounds retries and shares invalid-request counts. Requests that triggered a ten-minute pause expire from the count before traffic resumes.
- REST clients can upload invite target lists as CSV. Public OAuth2 clients can exchange codes with PKCE and refresh tokens without sending a client secret.

### Upgrading an earlier checkout

- `fetch_members` delivers its chunks directly to the caller. Use `request_guild_members` to receive chunk events in the main loop.
- The [ban example](docs/examples.md#commands-with-options) accepts either a user or a user ID and checks current permissions in both cases.
- `MessageUpdate` and `MessageCreate` both carry a `Message`. Localization maps on commands, options and choices are optional.
- Client gateway command helpers return a boolean. Check it or explicitly discard the result. Set `ignore_events` only for dispatches your code and caches do not need.
- Custom store layers now implement `increment_from` and `set_many`. Existing cache records will miss until refreshed. Use the same revision across workers.

---

[Versioning](https://semver.org/) · Minor releases may break compatibility before 1.0.
