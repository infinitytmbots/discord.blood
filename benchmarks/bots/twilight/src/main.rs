//! Counts events, and answers /ping with the counts.
use std::sync::{
    Arc,
    atomic::{AtomicU64, Ordering::Relaxed},
};
use twilight_cache_inmemory::{DefaultInMemoryCache, ResourceType};
use twilight_gateway::{ConfigBuilder, Event, EventTypeFlags, Intents, StreamExt as _};
use twilight_http::Client;
use twilight_model::application::interaction::InteractionData;
use twilight_model::http::interaction::{InteractionResponse, InteractionResponseData, InteractionResponseType};

const NAMES: [&str; 7] = [
    "MESSAGE_CREATE", "MESSAGE_UPDATE", "MESSAGE_DELETE", "GUILD_MEMBER_UPDATE", "VOICE_STATE_UPDATE", "MESSAGE_REACTION_ADD",
    "GUILD_AUDIT_LOG_ENTRY_CREATE",
];

#[derive(Default)]
struct Seen {
    counts: [AtomicU64; 7],
    characters: AtomicU64,
}

impl Seen {
    fn add(&self, which: usize) {
        self.counts[which].fetch_add(1, Relaxed);
    }
    fn read(&self, bot: bool, content: &str) {
        if !bot {
            self.characters.fetch_add(content.len() as u64, Relaxed);
        }
    }
    fn show(&self) -> String {
        NAMES.iter().zip(&self.counts).map(|(name, n)| format!("{name}={}", n.load(Relaxed))).collect::<Vec<_>>().join(" ")
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    rustls::crypto::ring::default_provider().install_default().unwrap();
    let token = std::env::var("DISCORD_TOKEN")?;
    let same = std::env::var("CACHE").is_ok_and(|x| x == "same");
    let http = Arc::new(Client::builder().token(token.clone()).build());
    let intents = Intents::GUILDS | Intents::GUILD_MEMBERS | Intents::GUILD_MODERATION | Intents::GUILD_VOICE_STATES
        | Intents::GUILD_MESSAGES | Intents::GUILD_MESSAGE_REACTIONS | Intents::MESSAGE_CONTENT;
    let config = ConfigBuilder::new(token, intents).build();
    let shards = twilight_gateway::create_recommended(&http, config, |_, builder| builder.build()).await?;

    let mut wanted = EventTypeFlags::MESSAGE_CREATE | EventTypeFlags::MESSAGE_UPDATE | EventTypeFlags::MESSAGE_DELETE
        | EventTypeFlags::MEMBER_UPDATE | EventTypeFlags::VOICE_STATE_UPDATE | EventTypeFlags::REACTION_ADD
        | EventTypeFlags::GUILD_AUDIT_LOG_ENTRY_CREATE | EventTypeFlags::INTERACTION_CREATE;
    // Twilight's cache is a package of its own, which a bot adds if it wants one.
    let cache = same.then(|| {
        wanted |= EventTypeFlags::GUILD_CREATE | EventTypeFlags::GUILD_UPDATE | EventTypeFlags::GUILD_DELETE
            | EventTypeFlags::CHANNEL_CREATE | EventTypeFlags::CHANNEL_UPDATE | EventTypeFlags::CHANNEL_DELETE
            | EventTypeFlags::ROLE_CREATE | EventTypeFlags::ROLE_UPDATE | EventTypeFlags::ROLE_DELETE;
        Arc::new(DefaultInMemoryCache::builder().resource_types(ResourceType::GUILD | ResourceType::CHANNEL | ResourceType::ROLE).build())
    });
    let seen = Arc::new(Seen::default());

    let mut tasks = Vec::new();
    for mut shard in shards {
        let (http, seen, cache) = (http.clone(), seen.clone(), cache.clone());
        tasks.push(tokio::spawn(async move {
            while let Some(item) = shard.next_event(wanted).await {
                let event = match item {
                    Ok(event) => event,
                    Err(e) => {
                        eprintln!("{e}: {:?}", std::error::Error::source(&e));
                        continue;
                    }
                };
                if let Some(cache) = &cache {
                    cache.update(&event);
                }
                match event {
                    Event::MessageCreate(m) => {
                        seen.read(m.author.bot, &m.content);
                        seen.add(0);
                    }
                    Event::MessageUpdate(m) => {
                        seen.read(m.author.bot, &m.content);
                        seen.add(1);
                    }
                    Event::MessageDelete(_) => seen.add(2),
                    Event::MemberUpdate(_) => seen.add(3),
                    Event::VoiceStateUpdate(_) => seen.add(4),
                    Event::ReactionAdd(_) => seen.add(5),
                    Event::GuildAuditLogEntryCreate(_) => seen.add(6),
                    Event::InteractionCreate(i) => {
                        let (http, seen) = (http.clone(), seen.clone());
                        tokio::spawn(async move {
                            let Some(InteractionData::ApplicationCommand(data)) = &i.data else { return };
                            if data.name != "ping" {
                                return;
                            }
                            let response = InteractionResponse {
                                kind: InteractionResponseType::ChannelMessageWithSource,
                                data: Some(InteractionResponseData { content: Some(seen.show()), ..Default::default() }),
                            };
                            if let Err(e) = http.interaction(i.application_id).create_response(i.id, &i.token, &response).await {
                                eprintln!("{e}");
                            }
                        });
                    }
                    _ => {}
                }
            }
        }));
    }
    for task in tasks {
        task.await?;
    }
    Ok(())
}
