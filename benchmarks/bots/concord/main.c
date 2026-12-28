/* Counts events, and answers /ping with the counts. Concord doesn't know new entries of the audit log, so it has one kind less. */
#include <concord/discord.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { CREATED, UPDATED, DELETED, MEMBER, VOICE, REACTION, KINDS };
static const char *const names[KINDS] = {
    "MESSAGE_CREATE", "MESSAGE_UPDATE", "MESSAGE_DELETE", "GUILD_MEMBER_UPDATE", "VOICE_STATE_UPDATE", "MESSAGE_REACTION_ADD",
};
/* Concord handles all events on one thread. */
static uint64_t counts[KINDS], characters;

static void read_message(const struct discord_message *m) {
    if (m->content && !(m->author && m->author->bot)) characters += strlen(m->content);
}

static void on_message(struct discord *client, const struct discord_message *m) { read_message(m); counts[CREATED]++; }
static void on_edit(struct discord *client, const struct discord_message *m) { read_message(m); counts[UPDATED]++; }
static void on_delete(struct discord *client, const struct discord_message_delete *e) { counts[DELETED]++; }
static void on_member(struct discord *client, const struct discord_guild_member_update *e) { counts[MEMBER]++; }
static void on_voice(struct discord *client, const struct discord_voice_state *e) { counts[VOICE]++; }
static void on_reaction(struct discord *client, const struct discord_message_reaction_add *e) { counts[REACTION]++; }

static void on_command(struct discord *client, const struct discord_interaction *i) {
    if (i->type != DISCORD_INTERACTION_APPLICATION_COMMAND || strcmp(i->data->name, "ping")) return;
    char text[512];
    size_t at = 0;
    for (int k = 0; k < KINDS; k++) at += snprintf(text + at, sizeof text - at, "%s%s=%" PRIu64, k ? " " : "", names[k], counts[k]);
    struct discord_interaction_response answer = {
        .type = DISCORD_INTERACTION_CHANNEL_MESSAGE_WITH_SOURCE,
        .data = &(struct discord_interaction_callback_data){ .content = text },
    };
    discord_create_interaction_response(client, i->id, i->token, &answer, NULL);
}

int main(void) {
    const char *cache = getenv("CACHE");
    ccord_global_init();
    struct discord *client = discord_config_init("/bot/config.json");
    /* It keeps servers without their channels and roles. */
    if (cache && !strcmp(cache, "same")) discord_cache_enable(client, DISCORD_CACHE_GUILDS);
    discord_add_intents(client, DISCORD_GATEWAY_GUILDS | DISCORD_GATEWAY_GUILD_MEMBERS | DISCORD_GATEWAY_GUILD_BANS
        | DISCORD_GATEWAY_GUILD_VOICE_STATES | DISCORD_GATEWAY_GUILD_MESSAGES | DISCORD_GATEWAY_GUILD_MESSAGE_REACTIONS
        | DISCORD_GATEWAY_MESSAGE_CONTENT);
    discord_set_on_message_create(client, on_message);
    discord_set_on_message_update(client, on_edit);
    discord_set_on_message_delete(client, on_delete);
    discord_set_on_guild_member_update(client, on_member);
    discord_set_on_voice_state_update(client, on_voice);
    discord_set_on_message_reaction_add(client, on_reaction);
    discord_set_on_interaction_create(client, on_command);
    discord_run(client);
    discord_cleanup(client);
    ccord_global_cleanup();
}
