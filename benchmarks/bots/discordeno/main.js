// Counts events, and answers /ping with the counts.
import { createBot, createDesiredPropertiesObject, Intents as I } from '@discordeno/bot';

const counts = { MESSAGE_CREATE: 0, MESSAGE_UPDATE: 0, MESSAGE_DELETE: 0, GUILD_MEMBER_UPDATE: 0, VOICE_STATE_UPDATE: 0, MESSAGE_REACTION_ADD: 0, GUILD_AUDIT_LOG_ENTRY_CREATE: 0 };
let characters = 0;
const same = process.env.CACHE === 'same';

const desiredProperties = createDesiredPropertiesObject({
  message: { id: true, content: true, author: true, channelId: true, guildId: true },
  user: { id: true, username: true, toggles: true },
  member: { id: true, guildId: true, roles: true },
  voiceState: { userId: true, channelId: true, guildId: true },
  interaction: { id: true, token: true, type: true, data: true },
  ...(same && {
    guild: { id: true, name: true, ownerId: true, icon: true, memberCount: true, roles: true, channels: true, toggles: true },
    channel: { id: true, name: true, type: true, position: true, topic: true, parentId: true, guildId: true, permissionOverwrites: true, internalOverwrites: true, toggles: true, rateLimitPerUser: true },
    role: { id: true, name: true, color: true, position: true, permissions: true, guildId: true, toggles: true },
  }),
}, false);

const bot = createBot({
  token: process.env.DISCORD_TOKEN,
  intents: I.Guilds | I.GuildMembers | I.GuildModeration | I.GuildVoiceStates | I.GuildMessages | I.GuildMessageReactions | I.MessageContent,
  desiredProperties,
});

const read = (m) => { if (!m.author?.bot) characters += m.content?.length ?? 0; };
bot.events = {
  messageCreate(m) { read(m); counts.MESSAGE_CREATE++; },
  messageUpdate(m) { read(m); counts.MESSAGE_UPDATE++; },
  messageDelete() { counts.MESSAGE_DELETE++; },
  guildMemberUpdate() { counts.GUILD_MEMBER_UPDATE++; },
  voiceStateUpdate() { counts.VOICE_STATE_UPDATE++; },
  reactionAdd() { counts.MESSAGE_REACTION_ADD++; },
  guildAuditLogEntryCreate() { counts.GUILD_AUDIT_LOG_ENTRY_CREATE++; },
  async interactionCreate(i) {
    if (i.data?.name === 'ping') await i.respond(Object.entries(counts).map(([k, v]) => `${k}=${v}`).join(' '));
  },
};

// Discordeno has no cache of its own. This is the plain one that a bot would write: servers with their channels and roles.
if (same) {
  const guilds = new Map();
  Object.assign(bot.events, {
    guildCreate(g) { guilds.set(g.id, g); },
    guildDelete(id) { guilds.delete(id); },
    channelCreate(c) { guilds.get(c.guildId)?.channels.set(c.id, c); },
    channelUpdate(c) { guilds.get(c.guildId)?.channels.set(c.id, c); },
    channelDelete(c) { guilds.get(c.guildId)?.channels.delete(c.id); },
    roleCreate(r) { guilds.get(r.guildId)?.roles.set(r.id, r); },
    roleUpdate(r) { guilds.get(r.guildId)?.roles.set(r.id, r); },
    roleDelete(r) { guilds.get(r.guildId)?.roles.delete(r.roleId); },
  });
}
await bot.start();
