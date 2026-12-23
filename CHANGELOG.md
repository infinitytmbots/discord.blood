# Changelog

Versions follow [Semantic Versioning](https://semver.org). Before 1.0, a minor version may contain breaking changes. All packages in this repository share one version.

## 0.1.0

First release, for Blood 0.0.20.

- `discord`: a client that runs shards, reports events, replies to messages and answers interactions. It can wait for events, fetch members, and cache servers, channels, members, messages, voice states and presences. `Fake` stands in for Discord in tests.
- `discord.model`: messages, embeds, components with layouts, commands, interactions, typed and raw gateway events, intents and permissions, and a check for interactions over HTTP.
- `discord.rest`: typed calls for the HTTP API, webhooks and OAuth2, with rate limits per route and for the whole bot, bounded retries, file uploads and shared invalid-request limits.
- `discord.gateway`: shards with login, heartbeats, resuming, compression and close codes.
- `discord.store` and `discord.redis`: what a bot remembers, in memory or shared between processes. Through Redis, one process can also hand events to workers.
- Received messages keep file names and byte sizes, component and audio previews, media details and content scanning flags. The fake returns the components sent to it.
- REST clients can upload invite target lists as CSV and exchange OAuth2 codes with PKCE without sending a client secret. Public clients can also refresh without a secret.

### Before upgrading a checkout

- Busy shards continue sending scheduled heartbeats while reads are paused. Invalid requests that caused a ten-minute pause expire before requests resume.
- `fetch_members` delivers its chunks directly to the caller. Use `request_guild_members` to receive chunk events in the main loop.
- The README ban command accepts either a user or a user ID and checks current permissions in both cases.
- `MessageUpdate` and `MessageCreate` both carry a `Message`. Localization maps on commands, options and choices are optional.
- Client gateway command helpers return a boolean. Check it or explicitly discard the result. Set `ignore_events` only for dispatches your code and caches do not need.
- Custom store layers now implement `increment_from` and `set_many`. Existing cache records will miss until refreshed. Use the same revision across workers.
- The starter registers one guild command with a separate `register` argument. It no longer overwrites global commands at launch.
