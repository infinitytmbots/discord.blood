// Counts events, and answers /ping with the counts.
using Discord;
using Discord.WebSocket;

string[] names = ["MESSAGE_CREATE", "MESSAGE_UPDATE", "MESSAGE_DELETE", "GUILD_MEMBER_UPDATE", "VOICE_STATE_UPDATE", "MESSAGE_REACTION_ADD", "GUILD_AUDIT_LOG_ENTRY_CREATE"];
long[] counts = new long[names.Length];
long characters = 0;

// It always keeps servers, channels, roles, and the people it hears of. So there is nothing to choose here.
var client = new DiscordShardedClient(new DiscordSocketConfig
{
    GatewayIntents = GatewayIntents.Guilds | GatewayIntents.GuildMembers | GatewayIntents.GuildBans | GatewayIntents.GuildVoiceStates
        | GatewayIntents.GuildMessages | GatewayIntents.GuildMessageReactions | GatewayIntents.MessageContent,
    IdentifyMaxConcurrency = 16,
    // Otherwise it refuses to answer a command that is older than three seconds, and with events at full speed, some are.
    UseInteractionSnowflakeDate = false,
    LogLevel = LogSeverity.Warning,
});

Task Add(int which) { Interlocked.Increment(ref counts[which]); return Task.CompletedTask; }
Task Read(SocketMessage m, int which) { if (!m.Author.IsBot) Interlocked.Add(ref characters, m.Content?.Length ?? 0); return Add(which); }

client.Log += m => { Console.Error.WriteLine(m.ToString()); return Task.CompletedTask; };
client.MessageReceived += m => Read(m, 0);
client.MessageUpdated += (_, m, _) => Read(m, 1);
client.MessageDeleted += (_, _) => Add(2);
client.GuildMemberUpdated += (_, _) => Add(3);
client.UserVoiceStateUpdated += (_, _, _) => Add(4);
client.ReactionAdded += (_, _, _) => Add(5);
client.AuditLogCreated += (_, _) => Add(6);
client.SlashCommandExecuted += c =>
{
    if (c.CommandName == "ping") _ = Answer(c);
    return Task.CompletedTask;
};
async Task Answer(SocketSlashCommand c)
{
    try { await c.RespondAsync(string.Join(' ', names.Select((name, i) => $"{name}={Interlocked.Read(ref counts[i])}"))); }
    catch (Exception e) { Console.Error.WriteLine(e.Message); }
}

await client.LoginAsync(TokenType.Bot, Environment.GetEnvironmentVariable("DISCORD_TOKEN"));
await client.StartAsync();
await Task.Delay(Timeout.Infinite);
