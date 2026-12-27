//! Counts events, and answers /ping with the counts.
use serenity::all::*;
use std::sync::atomic::{AtomicU64, Ordering::Relaxed};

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
}

#[async_trait]
impl EventHandler for Seen {
    async fn message(&self, _: Context, m: Message) {
        self.read(m.author.bot, &m.content);
        self.add(0);
    }
    async fn message_update(&self, _: Context, _: Option<Message>, _: Option<Message>, m: MessageUpdateEvent) {
        self.read(m.author.is_some_and(|a| a.bot), m.content.as_deref().unwrap_or_default());
        self.add(1);
    }
    async fn message_delete(&self, _: Context, _: ChannelId, _: MessageId, _: Option<GuildId>) {
        self.add(2);
    }
    async fn guild_member_update(&self, _: Context, _: Option<Member>, _: Option<Member>, _: GuildMemberUpdateEvent) {
        self.add(3);
    }
    async fn voice_state_update(&self, _: Context, _: Option<VoiceState>, _: VoiceState) {
        self.add(4);
    }
    async fn reaction_add(&self, _: Context, _: Reaction) {
        self.add(5);
    }
    async fn guild_audit_log_entry_create(&self, _: Context, _: AuditLogEntry, _: GuildId) {
        self.add(6);
    }
    async fn interaction_create(&self, ctx: Context, i: Interaction) {
        let Interaction::Command(c) = i else { return };
        if c.data.name != "ping" {
            return;
        }
        let text = NAMES.iter().zip(&self.counts).map(|(name, n)| format!("{name}={}", n.load(Relaxed))).collect::<Vec<_>>().join(" ");
        let message = CreateInteractionResponseMessage::new().content(text);
        if let Err(e) = c.create_response(&ctx.http, CreateInteractionResponse::Message(message)).await {
            eprintln!("{e}");
        }
    }
}

#[tokio::main]
async fn main() {
    let token = std::env::var("DISCORD_TOKEN").unwrap();
    let same = std::env::var("CACHE").is_ok_and(|x| x == "same");
    let intents = GatewayIntents::GUILDS | GatewayIntents::GUILD_MEMBERS | GatewayIntents::GUILD_MODERATION
        | GatewayIntents::GUILD_VOICE_STATES | GatewayIntents::GUILD_MESSAGES | GatewayIntents::GUILD_MESSAGE_REACTIONS
        | GatewayIntents::MESSAGE_CONTENT;
    let http = HttpBuilder::new(token).build();
    let mut settings = serenity::cache::Settings::default();
    // Servers, channels, roles, emojis and members come together. Only the users can be left out.
    settings.cache_users = !same;
    let mut client = ClientBuilder::new_with_http(http, intents).event_handler(Seen::default()).cache_settings(settings).await.unwrap();
    client.start_autosharded().await.unwrap();
}
