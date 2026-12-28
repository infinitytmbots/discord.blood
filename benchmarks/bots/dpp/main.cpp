// Counts events, and answers /ping with the counts.
#include <dpp/dpp.h>
#include <array>
#include <atomic>
#include <cstdlib>
#include <iostream>
#include <string>

static constexpr std::array<const char*, 7> names{
    "MESSAGE_CREATE", "MESSAGE_UPDATE", "MESSAGE_DELETE", "GUILD_MEMBER_UPDATE", "VOICE_STATE_UPDATE", "MESSAGE_REACTION_ADD",
    "GUILD_AUDIT_LOG_ENTRY_CREATE",
};
static std::array<std::atomic<uint64_t>, 7> counts{};
static std::atomic<uint64_t> characters{0};

static void read(const dpp::message& m) {
    if (!m.author.is_bot()) characters.fetch_add(m.content.size(), std::memory_order_relaxed);
}

static void add(size_t which) { counts[which].fetch_add(1, std::memory_order_relaxed); }

int main() {
    const char* cache = std::getenv("CACHE");
    // `same` keeps servers, channels and roles, and nothing else.
    dpp::cache_policy_t policy = dpp::cache_policy::cpol_default;
    if (cache && std::string(cache) == "same") {
        policy = {dpp::cp_none, dpp::cp_none, dpp::cp_aggressive, dpp::cp_aggressive, dpp::cp_aggressive};
    }
    const uint32_t intents = dpp::i_guilds | dpp::i_guild_members | dpp::i_guild_bans | dpp::i_guild_voice_states
        | dpp::i_guild_messages | dpp::i_guild_message_reactions | dpp::i_message_content;
    dpp::cluster bot(std::getenv("DISCORD_TOKEN"), intents, 0, 0, 1, false, policy);

    bot.on_log([](const dpp::log_t& e) {
        if (e.severity >= dpp::ll_warning) std::cerr << e.message << std::endl;
    });
    bot.on_message_create([](const dpp::message_create_t& e) { read(e.msg); add(0); });
    bot.on_message_update([](const dpp::message_update_t& e) { read(e.msg); add(1); });
    bot.on_message_delete([](const dpp::message_delete_t&) { add(2); });
    bot.on_guild_member_update([](const dpp::guild_member_update_t&) { add(3); });
    bot.on_voice_state_update([](const dpp::voice_state_update_t&) { add(4); });
    bot.on_message_reaction_add([](const dpp::message_reaction_add_t&) { add(5); });
    bot.on_guild_audit_log_entry_create([](const dpp::guild_audit_log_entry_create_t&) { add(6); });
    bot.on_slashcommand([](const dpp::slashcommand_t& e) {
        if (e.command.get_command_name() != "ping") return;
        std::string text;
        for (size_t i = 0; i < names.size(); i++) {
            text += (i ? " " : "") + std::string(names[i]) + "=" + std::to_string(counts[i].load(std::memory_order_relaxed));
        }
        e.reply(text);
    });
    bot.start(dpp::st_wait);
}
