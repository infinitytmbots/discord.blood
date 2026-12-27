// Counts events, and answers /ping with the counts.
import { Client, Events, GatewayIntentBits as I, Options, Partials } from 'discord.js';

const counts = { MESSAGE_CREATE: 0, MESSAGE_UPDATE: 0, MESSAGE_DELETE: 0, GUILD_MEMBER_UPDATE: 0, VOICE_STATE_UPDATE: 0, MESSAGE_REACTION_ADD: 0, GUILD_AUDIT_LOG_ENTRY_CREATE: 0 };
let characters = 0;

// `same` keeps servers, channels and roles, and nothing else. discord.js can't leave those out.
const none = { maxSize: 0 };
const own = { maxSize: 0, keepOverLimit: (x) => x.id === x.client.user.id };
const same = {
  makeCache: Options.cacheWithLimits({
    ApplicationCommandManager: none, ApplicationEmojiManager: none, AutoModerationRuleManager: none, BaseGuildEmojiManager: none, DMMessageManager: none, EntitlementManager: none,
    GuildBanManager: none, GuildEmojiManager: none, GuildForumThreadManager: none, GuildInviteManager: none, GuildMemberManager: own, GuildMessageManager: none,
    GuildScheduledEventManager: none, GuildSoundboardSoundManager: none, GuildStickerManager: none, GuildTextThreadManager: none, MessageManager: none, PresenceManager: none, ReactionManager: none,
    ReactionUserManager: none, StageInstanceManager: none, ThreadManager: none, ThreadMemberManager: none, UserManager: own, VoiceStateManager: none,
  }),
};

const client = new Client({
  intents: [I.Guilds, I.GuildMembers, I.GuildModeration, I.GuildVoiceStates, I.GuildMessages, I.GuildMessageReactions, I.MessageContent],
  // Without these, changes to messages from before the start don't arrive.
  partials: [Partials.Message, Partials.Channel, Partials.Reaction, Partials.User, Partials.GuildMember],
  shards: 'auto',
  ...(process.env.CACHE === 'same' ? same : {}),
});

const read = (m) => { if (!m.author?.bot) characters += m.content?.length ?? 0; };
client.on(Events.MessageCreate, (m) => { read(m); counts.MESSAGE_CREATE++; });
client.on(Events.MessageUpdate, (_, m) => { read(m); counts.MESSAGE_UPDATE++; });
client.on(Events.MessageDelete, () => { counts.MESSAGE_DELETE++; });
client.on(Events.GuildMemberUpdate, () => { counts.GUILD_MEMBER_UPDATE++; });
client.on(Events.VoiceStateUpdate, () => { counts.VOICE_STATE_UPDATE++; });
client.on(Events.MessageReactionAdd, () => { counts.MESSAGE_REACTION_ADD++; });
client.on(Events.GuildAuditLogEntryCreate, () => { counts.GUILD_AUDIT_LOG_ENTRY_CREATE++; });
client.on(Events.InteractionCreate, async (i) => {
  if (i.isChatInputCommand() && i.commandName === 'ping') await i.reply(Object.entries(counts).map(([k, v]) => `${k}=${v}`).join(' '));
});
client.on(Events.Error, console.error);
await client.login(process.env.DISCORD_TOKEN);
