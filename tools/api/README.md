# Following Discord's API

The files in `discord/model/generated` and `discord/rest/generated` are written by this package. It doesn't depend on the library, so that it still runs when the library doesn't compile. It reads two public repositories of Discord, at the commits in `pins.json`:

- [discord-api-spec](https://github.com/discord/discord-api-spec) for types, enums and requests
- [discord-api-docs](https://github.com/discord/discord-api-docs) for events, intents and flags

```sh
cd tools/api
blood run -- generate          # writes the files
blood run -- generate --check  # fails if they are out of date
blood run -- update            # goes to Discord's newest commits, with a new version and changelog
blood run -- reference         # writes docs/docs and the files for AI tools, from the comments in the code
blood run -- archive           # keeps the reference of this version, before you raise it by hand
blood test
```

`.github/workflows/discord-api.yml` runs `update` every day and opens a pull request. If the job fails, its log says which question a person has to answer, usually with a line in `rules.toml`. Add it to the branch `discord-api` if a pull request is open: the next run takes it over.

The generator also writes tests, in `types_tests.blood` and `requests_tests.blood`. `samples.blood` fills in what the OpenAPI file describes. Each type from there has to read that, also with each value as an unexpected `null`, and each request has to arrive where Discord expects it. A request that is written by hand needs a test by hand: `coverage_tests.blood` fails without one.

| File | |
|---|---|
| `rules.toml` | Our names for Discord's schemas, and everything that isn't as the generator would do it |
| `comments.json` | Our comments on types and fields. Without one, a field gets the spec's description. An empty one leaves it out. The fields of a type come in the order they have here, which is also the order of their JSON |
| `first_fields.json` | The fields that each type had at first. A field that came later is never required. The generator adds to it |

## The website

GitHub Pages builds it from `docs`: the start page is `docs/index.md`, the guides are in `docs/guides`, and the reference is in `docs/docs`. The reference of the newest version is written again with each change. Older versions keep theirs in a folder such as `docs/docs/0.4.0`, and the version menu lists what is there.

Before you raise the first or second number of the version by hand, run `blood run -- archive`. `update` does it by itself, and `reference --check` fails in CI if one is missing. A release that raises only the last number replaces the pages of the one before it.

## Common changes

- **Another name for a type:** a line in `[types]` or `[enums]`.
- **A field should have another type or default:** a line in `[fields.Type]`, such as `name = 'str = ""'`.
- **Another name for a generated request:** a line in `[request_names]`, and for an id in its address in `[arguments]`.
- **A type to make or change something:** call it `New..` or `..Edit`. The generator then knows what needs an `Option`, and that empty text removes a text.
- **A request needs more than its address and options,** such as files or a reason: write the method in `discord/rest`, and add the operation to `by_hand` in `[requests]`.
- **A kind of component is new:** it arrives as `Component.Other` until somebody adds it to `discord/model/component.blood`. Components, messages to send and interactions are written by hand.
