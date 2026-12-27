// Made-up servers and events in the shape that Discord's documentation gives them. Everything follows from the
// number of the server or event, so each library gets the same.
package main

import (
	"math"
	"math/rand/v2"
	"strconv"
	"time"
)

const discordEpoch = 1420070400000

// A server's id decides its shard: `id >> 22` modulo the number of shards is `number` modulo the shards.
var guildBase uint64

func guildID(n int) uint64      { return (guildBase + uint64(n)) << 22 }
func channelID(n, c int) uint64 { return guildID(n) + 1 + uint64(c) }
func roleID(n, r int) uint64    { return guildID(n) + 1000*uint64(min(r, 1)) + uint64(r) }
func userID(n, u int) uint64    { return (90_000_000_000 + uint64(n)*100_000 + uint64(u)) << 22 }
func snowflake(t time.Time) uint64 {
	return uint64(t.UnixMilli()-discordEpoch)<<22 | uint64(rand.IntN(1<<22))
}

// Sizes of one server.
type sizes struct{ channels, roles, emojis, members int }

func bell(r *rand.Rand, middle, spread float64, low, high int) int {
	return max(low, min(high, int(middle*math.Exp(r.NormFloat64()*spread))))
}

func sizesOf(n int) sizes {
	r := rand.New(rand.NewPCG(7, uint64(n)))
	return sizes{
		channels: bell(r, 22, 0.8, 4, 500),
		roles:    bell(r, 14, 0.9, 1, 250),
		emojis:   bell(r, 5, 1.2, 0, 250),
		members:  max(3, int(200_000/math.Pow(float64(n+1), 0.6))+bell(r, 40, 1.2, 0, 5000)),
	}
}

type out struct{ b []byte }

func (o *out) s(text string) *out { o.b = append(o.b, text...); return o }
func (o *out) n(n int) *out       { o.b = strconv.AppendInt(o.b, int64(n), 10); return o }
func (o *out) id(n uint64) *out {
	o.b = append(o.b, '"')
	o.b = strconv.AppendUint(o.b, n, 10)
	o.b = append(o.b, '"')
	return o
}
func (o *out) flag(b bool) *out { o.b = strconv.AppendBool(o.b, b); return o }

var words = []string{"the", "server", "event", "tonight", "please", "check", "rules", "channel", "music", "welcome",
	"anyone", "here", "game", "ready", "later", "maybe", "thanks", "really", "great", "question", "role", "update",
	"why", "does", "this", "happen", "again", "über", "naïve", "👍", "café", "日本", "let's", "go", "with", "it"}

func (o *out) text(r *rand.Rand, count int) *out {
	for i := range count {
		if i > 0 {
			o.b = append(o.b, ' ')
		}
		o.s(words[r.IntN(len(words))])
	}
	return o
}

func (o *out) hash(r *rand.Rand) *out {
	const digits = "0123456789abcdef"
	for range 32 {
		o.b = append(o.b, digits[r.IntN(16)])
	}
	return o
}

func (o *out) when(t time.Time) *out {
	o.b = append(o.b, '"')
	o.b = t.UTC().AppendFormat(o.b, "2006-01-02T15:04:05.000000+00:00")
	o.b = append(o.b, '"')
	return o
}

func (o *out) user(r *rand.Rand, id uint64, bot bool) *out {
	o.s(`{"id":`).id(id).s(`,"username":"user`).n(int(id >> 22 % 1_000_000)).s(`","avatar":"`).hash(r)
	o.s(`","discriminator":"0","public_flags":0,"flags":0,"banner":null,"accent_color":null,"global_name":"User `).n(int(id >> 22 % 1_000_000))
	o.s(`","avatar_decoration_data":null,"collectibles":null,"display_name_styles":null,"banner_color":null,"clan":null,"primary_guild":null`)
	if bot {
		o.s(`,"bot":true`)
	}
	return o.s(`}`)
}

func (o *out) roles(r *rand.Rand, g int, s sizes) *out {
	o.s(`[`)
	for i := range min(r.IntN(6), s.roles-1) {
		if i > 0 {
			o.s(`,`)
		}
		o.id(roleID(g, 1+(i*3+r.IntN(3))%max(1, s.roles-1)))
	}
	return o.s(`]`)
}

// `user` is left out where Discord leaves it out, which is in messages.
func (o *out) member(r *rand.Rand, g int, s sizes, user uint64) *out {
	o.s(`{"roles":`).roles(r, g, s).s(`,"premium_since":null,"pending":false,"nick":`)
	if r.IntN(3) == 0 {
		o.s(`"`).text(r, 2).s(`"`)
	} else {
		o.s(`null`)
	}
	o.s(`,"mute":false,"joined_at":"2025-03-04T10:11:12.345000+00:00","flags":0,"deaf":false,"communication_disabled_until":null,"banner":null,"avatar":null`)
	if user != 0 {
		o.s(`,"user":`).user(r, user, false)
	}
	return o.s(`}`)
}

func (o *out) channel(r *rand.Rand, g, c int) *out {
	// One category for every eight channels, and a voice channel for every four.
	kind := 0
	if c%8 == 0 {
		kind = 4
	} else if c%4 == 3 {
		kind = 2
	}
	o.s(`{"id":`).id(channelID(g, c)).s(`,"type":`).n(kind).s(`,"name":"`).s(words[r.IntN(27)]).s(`-`).n(c).s(`","position":`).n(c).s(`,"flags":0,"parent_id":`)
	if kind == 4 {
		o.s(`null`)
	} else {
		o.id(channelID(g, c/8*8))
	}
	o.s(`,"permission_overwrites":[`)
	for i := range r.IntN(4) {
		if i > 0 {
			o.s(`,`)
		}
		o.s(`{"id":`).id(roleID(g, i)).s(`,"type":0,"allow":"1024","deny":"2048"}`)
	}
	o.s(`]`)
	switch kind {
	case 0:
		o.s(`,"topic":`)
		if r.IntN(2) == 0 {
			o.s(`"`).text(r, 8).s(`"`)
		} else {
			o.s(`null`)
		}
		o.s(`,"rate_limit_per_user":0,"nsfw":false,"last_message_id":`).id(guildID(g) + 1<<40 + uint64(c)).s(`,"last_pin_timestamp":null,"icon_emoji":null,"theme_color":null`)
	case 2:
		o.s(`,"topic":null,"rate_limit_per_user":0,"nsfw":false,"last_message_id":null,"bitrate":64000,"user_limit":0,"rtc_region":null,"status":null,"voice_start_time":null`)
	}
	return o
}

func (o *out) role(r *rand.Rand, g, i int) *out {
	o.s(`{"id":`).id(roleID(g, i)).s(`,"name":"`)
	if i == 0 {
		o.s(`@everyone`)
	} else {
		o.text(r, 2)
	}
	color := r.IntN(1 << 24)
	return o.s(`","description":null,"permissions":"2248473465835073","position":`).n(i).s(`,"color":`).n(color).s(`,"colors":{"primary_color":`).n(color).
		s(`,"secondary_color":null,"tertiary_color":null},"hoist":`).flag(r.IntN(3) == 0).s(`,"managed":false,"mentionable":false,"icon":null,"unicode_emoji":null,"flags":0}`)
}

func guildCreate(o *out, g int) {
	r, s := rand.New(rand.NewPCG(11, uint64(g))), sizesOf(g)
	o.s(`{"id":`).id(guildID(g)).s(`,"name":"`).text(r, 3).s(`","icon":"`).hash(r).s(`","description":null,"home_header":null,"splash":null,"discovery_splash":null,"features":["COMMUNITY","NEWS","AUTO_MODERATION"],"banner":null,"owner_id":`).id(userID(g, 0))
	o.s(`,"application_id":null,"region":"deprecated","afk_channel_id":null,"afk_timeout":300,"system_channel_id":`).id(channelID(g, 1)).s(`,"system_channel_flags":0,"widget_enabled":false,"widget_channel_id":null,"verification_level":1`)
	o.s(`,"default_message_notifications":1,"mfa_level":0,"explicit_content_filter":2,"max_presences":null,"max_members":25000000,"max_stage_video_channel_users":50,"max_video_channel_users":25,"vanity_url_code":null,"premium_tier":1,"premium_subscription_count":3`)
	o.s(`,"preferred_locale":"en-US","rules_channel_id":`).id(channelID(g, 1)).s(`,"safety_alerts_channel_id":null,"public_updates_channel_id":`).id(channelID(g, 1)).s(`,"hub_type":null,"premium_progress_bar_enabled":false,"latest_onboarding_question_id":null,"nsfw":false,"nsfw_level":0,"incidents_data":null`)
	o.s(`,"joined_at":"2025-06-01T09:00:00.000000+00:00","large":`).flag(s.members > 50).s(`,"unavailable":false,"member_count":`).n(s.members)
	o.s(`,"version":1735225860000,"lazy":true,"embedded_activities":[],"activity_instances":[],"threads":[],"presences":[],"stage_instances":[],"guild_scheduled_events":[],"soundboard_sounds":[],"stickers":[]`)
	o.s(`,"emojis":[`)
	for i := range s.emojis {
		if i > 0 {
			o.s(`,`)
		}
		o.s(`{"id":`).id(guildID(g) + 5000 + uint64(i)).s(`,"name":"emoji_`).n(i).s(`","roles":[],"require_colons":true,"managed":false,"animated":`).flag(i%4 == 0).s(`,"available":true}`)
	}
	o.s(`],"roles":[`)
	for i := range s.roles {
		if i > 0 {
			o.s(`,`)
		}
		o.role(r, g, i)
	}
	o.s(`],"channels":[`)
	for i := range s.channels {
		if i > 0 {
			o.s(`,`)
		}
		o.channel(r, g, i).s(`}`)
	}
	// Without the presence intent, only the bot and the people in voice channels are here.
	o.s(`],"members":[`).member(r, g, s, botID).s(`],"voice_states":[]}`)
}

func (o *out) embed(r *rand.Rand) *out {
	return o.s(`{"type":"rich","url":"https://example.com/`).n(r.IntN(100000)).s(`","title":"`).text(r, 5).s(`","description":"`).text(r, 70).s(`","color":5793266,"timestamp":"2026-12-26T15:11:00.000000+00:00","fields":[{"name":"`).
		text(r, 2).s(`","value":"`).text(r, 8).s(`","inline":true},{"name":"`).text(r, 2).s(`","value":"`).text(r, 8).
		s(`","inline":true}],"footer":{"text":"`).text(r, 4).s(`"},"thumbnail":{"width":256,"url":"https://cdn.discordapp.com/icons/1/`).hash(r).s(`.png","proxy_url":"https://images-ext-1.discordapp.net/external/`).hash(r).
		s(`/https/cdn.discordapp.com/icons/1/a.png","placeholder_version":1,"placeholder":"abcdefghijklmnop","height":256,"flags":0},"content_scan_version":0}`)
}

func (o *out) message(r *rand.Rand, g int, s sizes, channel int, id uint64, now time.Time, edited, inner bool) *out {
	// Bots write about a third of all messages, and most of those that are edited.
	bot := r.IntN(3) == 0 || edited && r.IntN(3) > 0
	author := userID(g, person(r, s))
	o.s(`{"type":0,"tts":false,"timestamp":`).when(now).s(`,"pinned":false,"nonce":"`).n(int(id >> 22)).s(`","mentions":[`)
	if r.IntN(5) == 0 {
		o.user(r, userID(g, person(r, s)), false)
	}
	o.s(`],"mention_roles":[],"mention_everyone":false,"member":`).member(r, g, s, 0)
	o.s(`,"id":`).id(id).s(`,"flags":0,"embeds":[`)
	if bot {
		o.embed(r)
	}
	o.s(`],"edited_timestamp":`)
	if edited {
		o.when(now)
	} else {
		o.s(`null`)
	}
	o.s(`,"content":"`)
	if !bot {
		o.text(r, 1+r.IntN(24))
	}
	o.s(`","components":[`)
	if bot && r.IntN(3) == 0 {
		o.s(`{"type":1,"id":1,"components":[{"type":2,"style":1,"label":"Accept","id":2,"custom_id":"accept:`).n(r.IntN(1e9)).s(`"},{"type":2,"style":4,"label":"Decline","id":3,"custom_id":"decline:`).n(r.IntN(1e9)).s(`"},{"type":2,"style":5,"label":"Open","id":4,"url":"https://example.com/open"}]}`)
	}
	o.s(`],"channel_type":0,"channel_id":`).id(channelID(g, channel)).s(`,"author":`).user(r, author, bot).s(`,"attachments":[`)
	if !bot && r.IntN(8) == 0 {
		o.s(`{"width":1080,"url":"https://cdn.discordapp.com/attachments/1/2/image.png?ex=1&is=2&hm=`).hash(r).s(`","size":183742,"proxy_url":"https://media.discordapp.net/attachments/1/2/image.png?ex=1&is=2&hm=`).hash(r).
			s(`","placeholder_version":1,"placeholder":"abcdefghijklmnop","id":`).id(id + 1).s(`,"height":720,"filename":"image.png","content_type":"image/png","content_scan_version":1}`)
	}
	o.s(`]`)
	// A fifth of what people write answers another message, which comes along.
	if !bot && !inner && r.IntN(5) == 0 {
		o.s(`,"message_reference":{"type":0,"message_id":`).id(id-1<<30).s(`,"guild_id":`).id(guildID(g)).s(`,"channel_id":`).id(channelID(g, channel)).s(`},"referenced_message":`).message(r, g, s, channel, id-1<<30, now, false, true)
	}
	return o.s(`,"guild_id":`).id(guildID(g)).s(`}`)
}

// Few people write most of the messages.
func person(r *rand.Rand, s sizes) int {
	x := r.Float64()
	return 1 + int(x*x*x*float64(min(s.members, 20_000)-1))
}

// A text channel. A few of them have most of the messages.
func textChannel(r *rand.Rand, s sizes) int {
	x := r.Float64()
	c := 1 + int(x*x*float64(s.channels-1))
	if c%8 == 0 || c%4 == 3 {
		c--
	}
	if c%8 == 0 {
		c++
	}
	return min(c, s.channels-1)
}

// Writes the event's `d`. Changes mostly touch what earlier events have named.
func event(o *out, r *rand.Rand, kind string, g int, now time.Time) {
	s := sizesOf(g)
	guild := guildID(g)
	// Messages that are edited or deleted were written in the last minutes.
	recent := func() uint64 { return snowflake(now.Add(-time.Duration(r.IntN(600)) * time.Second)) }
	switch kind {
	case "MESSAGE_CREATE":
		o.message(r, g, s, textChannel(r, s), snowflake(now), now, false, false)
	case "MESSAGE_UPDATE":
		o.message(r, g, s, textChannel(r, s), recent(), now, true, false)
	case "MESSAGE_DELETE":
		o.s(`{"id":`).id(recent()).s(`,"channel_id":`).id(channelID(g, textChannel(r, s))).s(`,"guild_id":`).id(guild).s(`}`)
	case "MESSAGE_REACTION_ADD":
		u := userID(g, person(r, s))
		o.s(`{"user_id":`).id(u).s(`,"type":0,"message_id":`).id(recent()).s(`,"message_author_id":`).id(userID(g, person(r, s))).s(`,"member":`).member(r, g, s, u).
			s(`,"emoji":{"name":"👍","id":null},"channel_id":`).id(channelID(g, textChannel(r, s))).s(`,"burst":false,"guild_id":`).id(guild).s(`}`)
	case "MESSAGE_REACTION_REMOVE":
		o.s(`{"user_id":`).id(userID(g, person(r, s))).s(`,"type":0,"message_id":`).id(recent()).s(`,"emoji":{"name":"👍","id":null},"channel_id":`).id(channelID(g, textChannel(r, s))).s(`,"burst":false,"guild_id":`).id(guild).s(`}`)
	case "GUILD_MEMBER_ADD", "GUILD_MEMBER_UPDATE":
		o.member(r, g, s, userID(g, person(r, s)))
		o.b = o.b[:len(o.b)-1]
		o.s(`,"guild_id":`).id(guild).s(`}`)
	case "GUILD_MEMBER_REMOVE", "GUILD_BAN_ADD":
		o.s(`{"user":`).user(r, userID(g, person(r, s)), false).s(`,"guild_id":`).id(guild).s(`}`)
	case "GUILD_AUDIT_LOG_ENTRY_CREATE":
		o.s(`{"user_id":`).id(userID(g, 0)).s(`,"target_id":`).id(userID(g, person(r, s))).s(`,"id":`).id(snowflake(now)).s(`,"changes":[{"key":"$add","new_value":[{"name":"member","id":`).id(roleID(g, min(1, s.roles-1))).s(`}]}],"action_type":25,"guild_id":`).id(guild).s(`}`)
	case "VOICE_STATE_UPDATE":
		u := userID(g, person(r, s))
		o.s(`{"member":`).member(r, g, s, u).s(`,"user_id":`).id(u).s(`,"suppress":false,"session_id":"`).hash(r).s(`","self_video":false,"self_mute":`).flag(r.IntN(2) == 0).s(`,"self_deaf":false,"request_to_speak_timestamp":null,"mute":false,"deaf":false,"channel_id":`)
		if r.IntN(3) == 0 {
			o.s(`null`)
		} else {
			o.id(channelID(g, 3))
		}
		o.s(`,"guild_id":`).id(guild).s(`}`)
	case "CHANNEL_UPDATE":
		o.channel(r, g, r.IntN(s.channels)).s(`,"guild_id":`).id(guild).s(`}`)
	case "CHANNEL_CREATE", "CHANNEL_DELETE":
		o.channel(r, g, 600+r.IntN(50)).s(`,"guild_id":`).id(guild).s(`}`)
	case "GUILD_ROLE_UPDATE", "GUILD_ROLE_CREATE":
		i := r.IntN(s.roles)
		if kind == "GUILD_ROLE_CREATE" {
			i = 600 + r.IntN(50)
		}
		o.s(`{"role":`).role(r, g, i).s(`,"guild_id":`).id(guild).s(`}`)
	case "VOICE_CHANNEL_STATUS_UPDATE":
		o.s(`{"status":"`).text(r, 3).s(`","id":`).id(channelID(g, 3)).s(`,"guild_id":`).id(guild).s(`}`)
	case "VOICE_CHANNEL_START_TIME_UPDATE":
		o.s(`{"voice_start_time":`).when(now).s(`,"id":`).id(channelID(g, 3)).s(`,"guild_id":`).id(guild).s(`}`)
	case "GUILD_INTEGRATIONS_UPDATE":
		o.s(`{"guild_id":`).id(guild).s(`}`)
	case "INTEGRATION_UPDATE":
		o.s(`{"type":"discord","name":"Helper","id":`).id(guild + 9000).s(`,"enabled":true,"account":{"name":"Helper","id":"1"},"application":{"id":"1","name":"Helper","icon":null,"description":""},"guild_id":`).id(guild).s(`}`)
	case "WEBHOOKS_UPDATE":
		o.s(`{"guild_id":`).id(guild).s(`,"channel_id":`).id(channelID(g, 1)).s(`}`)
	case "CHANNEL_PINS_UPDATE":
		o.s(`{"last_pin_timestamp":`).when(now).s(`,"channel_id":`).id(channelID(g, 1)).s(`,"guild_id":`).id(guild).s(`}`)
	default:
		panic("no payload for " + kind)
	}
}

// Someone uses /ping. `token` finds the answer again.
func interaction(o *out, r *rand.Rand, g int, token string, now time.Time) {
	s := sizesOf(g)
	u := userID(g, person(r, s))
	o.s(`{"version":1,"type":2,"token":"`).s(token).s(`","member":`).member(r, g, s, u)
	o.b = o.b[:len(o.b)-1]
	o.s(`,"permissions":"2248473465835073"},"locale":"en-US","id":`).id(snowflake(now)).s(`,"guild_locale":"en-US","guild_id":`).id(guildID(g)).s(`,"guild":{"locale":"en-US","id":`).id(guildID(g)).s(`,"features":[]},"entitlements":[],"entitlement_sku_ids":[],"data":{"type":1,"name":"ping","id":"1100000000000000002"},"context":0,"channel_id":`).id(channelID(g, 1))
	o.s(`,"channel":`).channel(r, g, 1).s(`,"guild_id":`).id(guildID(g)).s(`,"permissions":"2248473465835073"},"attachment_size_limit":10485760,"authorizing_integration_owners":{"0":`).id(guildID(g)).s(`},"application_id":`).id(botID).s(`,"app_permissions":"2248473465835073"}`)
}
