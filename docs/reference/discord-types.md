---
title: discord types
description: "Reference for discord types in Blood: messages, embeds, components, events and permissions."
parent: Reference
nav_order: 2
---

<!-- Written by .github/scripts/api_docs.py. Change the comments in the code instead. -->

{% raw %}

# discord types

Guide: [Options](../commands.html) · [Replies](../messages.html) · [Events](../events.html)

Messages, embeds, components, events and permissions.

**Contents:** [`Application`](#application), [`InstallParams`](#installparams), [`IntegrationTypeConfig`](#integrationtypeconfig), [`Team`](#team), [`TeamMember`](#teammember), [`ApplicationEdit`](#applicationedit), [`CommandPermissions`](#commandpermissions), [`CommandPermission`](#commandpermission), [`RoleConnectionMetadata`](#roleconnectionmetadata), [`RoleConnection`](#roleconnection), [`Connection`](#connection), [`AccessToken`](#accesstoken), [`Authorization`](#authorization), [`ActivityInstance`](#activityinstance), [`ActivityLocation`](#activitylocation), [`invite_url`](#invite-url), [`authorization_url`](#authorization-url), [`AuditLogAction`](#auditlogaction), [`AuditLogEntry`](#auditlogentry), [`AuditLogChange`](#auditlogchange), [`AuditLog`](#auditlog), [`AutoModerationTrigger`](#automoderationtrigger), [`AutoModerationActionType`](#automoderationactiontype), [`AutoModerationRule`](#automoderationrule), [`AutoModerationFilter`](#automoderationfilter), [`AutoModerationAction`](#automoderationaction), [`AutoModerationActionOptions`](#automoderationactionoptions), [`AutoModerationRuleOptions`](#automoderationruleoptions), [`AutoModerationExecution`](#automoderationexecution), [`ChannelType`](#channeltype), [`Channel`](#channel), [`ThreadMetadata`](#threadmetadata), [`ThreadMember`](#threadmember), [`ThreadList`](#threadlist), [`ThreadListSync`](#threadlistsync), [`ThreadMembersUpdate`](#threadmembersupdate), [`ForumTag`](#forumtag), [`DefaultReaction`](#defaultreaction), [`ChannelOptions`](#channeloptions), [`NewThread`](#newthread), [`ForumPost`](#forumpost), [`FollowedChannel`](#followedchannel), [`CommandType`](#commandtype), [`OptionType`](#optiontype), [`Command`](#command), [`CommandOption`](#commandoption), [`Choice`](#choice), [`ChoiceValue`](#choicevalue), [`Component`](#component), [`MediaItem`](#mediaitem), [`MediaMetadata`](#mediametadata), [`ContentScanMetadata`](#contentscanmetadata), [`CollapsibleItem`](#collapsibleitem), [`MenuGroup`](#menugroup), [`MenuAction`](#menuaction), [`FileUpload`](#fileupload), [`OptionGroup`](#optiongroup), [`ButtonStyle`](#buttonstyle), [`Button`](#button), [`StringSelect`](#stringselect), [`SelectOption`](#selectoption), [`EntityKind`](#entitykind), [`EntitySelect`](#entityselect), [`DefaultValue`](#defaultvalue), [`TextInput`](#textinput), [`Modal`](#modal), [`Embed`](#embed), [`EmbedAudio`](#embedaudio), [`EmbedProvider`](#embedprovider), [`EmbedFooter`](#embedfooter), [`EmbedImage`](#embedimage), [`EmbedAuthor`](#embedauthor), [`EmbedField`](#embedfield), [`Error`](#error), [`ApiError`](#apierror), [`bot_id_of`](#bot-id-of), [`Event`](#event), [`Ready`](#ready), [`ReadyApplication`](#readyapplication), [`GuildCreate`](#guildcreate), [`MessageDelete`](#messagedelete), [`MessageDeleteBulk`](#messagedeletebulk), [`MessageReaction`](#messagereaction), [`MessageReactionRemoveAll`](#messagereactionremoveall), [`GuildMember`](#guildmember), [`GuildUser`](#guilduser), [`GuildRole`](#guildrole), [`GuildRoleDelete`](#guildroledelete), [`MessageReactionRemoveEmoji`](#messagereactionremoveemoji), [`GuildEmojis`](#guildemojis), [`GuildStickers`](#guildstickers), [`GuildSounds`](#guildsounds), [`SoundDelete`](#sounddelete), [`OnlyGuild`](#onlyguild), [`ChannelPins`](#channelpins), [`WebhooksUpdate`](#webhooksupdate), [`GatewayRateLimit`](#gatewayratelimit), [`GatewayRateLimitMeta`](#gatewayratelimitmeta), [`GuildMembersChunk`](#guildmemberschunk), [`TypingStart`](#typingstart), [`Guild`](#guild), [`Role`](#role), [`RoleTags`](#roletags), [`Emoji`](#emoji), [`RoleColors`](#rolecolors), [`RoleOptions`](#roleoptions), [`GuildEdit`](#guildedit), [`ChannelPosition`](#channelposition), [`RolePosition`](#roleposition), [`Ban`](#ban), [`BulkBan`](#bulkban), [`GuildPreview`](#guildpreview), [`Integration`](#integration), [`IntegrationAccount`](#integrationaccount), [`IntegrationDelete`](#integrationdelete), [`WelcomeScreen`](#welcomescreen), [`WelcomeChannel`](#welcomechannel), [`WelcomeScreenEdit`](#welcomescreenedit), [`Onboarding`](#onboarding), [`OnboardingPrompt`](#onboardingprompt), [`OnboardingOption`](#onboardingoption), [`WidgetSettings`](#widgetsettings), [`Widget`](#widget), [`WidgetChannel`](#widgetchannel), [`WidgetMember`](#widgetmember), [`IncidentActions`](#incidentactions), [`GuildTemplate`](#guildtemplate), [`GuildJoinRequest`](#guildjoinrequest), [`GuildJoinRequests`](#guildjoinrequests), [`Snowflake`](#snowflake), [`ApplicationId`](#applicationid), [`AttachmentId`](#attachmentid), [`AuditLogEntryId`](#auditlogentryid), [`AutoModerationRuleId`](#automoderationruleid), [`ChannelId`](#channelid), [`CommandId`](#commandid), [`EmojiId`](#emojiid), [`EntitlementId`](#entitlementid), [`ForumTagId`](#forumtagid), [`GuildId`](#guildid), [`IntegrationId`](#integrationid), [`InteractionId`](#interactionid), [`MessageId`](#messageid), [`RoleId`](#roleid), [`ScheduledEventId`](#scheduledeventid), [`SkuId`](#skuid), [`SoundId`](#soundid), [`StageInstanceId`](#stageinstanceid), [`StickerId`](#stickerid), [`StickerPackId`](#stickerpackid), [`SubscriptionId`](#subscriptionid), [`UserId`](#userid), [`WebhookId`](#webhookid), [`user_mention`](#user-mention), [`channel_mention`](#channel-mention), [`role_mention`](#role-mention), [`command_mention`](#command-mention), [`TimeStyle`](#timestyle), [`time_mention`](#time-mention), [`escape_markdown`](#escape-markdown), [`data_uri`](#data-uri), [`Token`](#token), [`Intent`](#intent), [`intent_bits`](#intent-bits), [`Interaction`](#interaction), [`InteractionData`](#interactiondata), [`CommandData`](#commanddata), [`OptionData`](#optiondata), [`OptionValue`](#optionvalue), [`Resolved`](#resolved), [`ComponentData`](#componentdata), [`ModalData`](#modaldata), [`ModalField`](#modalfield), [`Invite`](#invite), [`InviteCreate`](#invitecreate), [`InviteDelete`](#invitedelete), [`NewInvite`](#newinvite), [`Message`](#message), [`MessageSnapshot`](#messagesnapshot), [`ForwardedMessage`](#forwardedmessage), [`InteractionMetadata`](#interactionmetadata), [`ChannelMention`](#channelmention), [`MessageActivity`](#messageactivity), [`MessageCall`](#messagecall), [`RoleSubscriptionData`](#rolesubscriptiondata), [`ClientTheme`](#clienttheme), [`ReferencedMessage`](#referencedmessage), [`MessageReference`](#messagereference), [`Attachment`](#attachment), [`Reaction`](#reaction), [`ReactionCounts`](#reactioncounts), [`MessageOptions`](#messageoptions), [`MessageEdit`](#messageedit), [`File`](#file), [`AllowedMentions`](#allowedmentions), [`IntoMessage`](#intomessage), [`IntoEdit`](#intoedit), [`WebhookOptions`](#webhookoptions), [`Permission`](#permission), [`Permissions`](#permissions), [`Overwrite`](#overwrite), [`permissions_in`](#permissions-in), [`is_timed_out`](#is-timed-out), [`Poll`](#poll), [`PollMedia`](#pollmedia), [`PollAnswer`](#pollanswer), [`PollResults`](#pollresults), [`PollAnswerCount`](#pollanswercount), [`NewPoll`](#newpoll), [`NewPollAnswer`](#newpollanswer), [`PollVote`](#pollvote), [`SkuType`](#skutype), [`Sku`](#sku), [`Entitlement`](#entitlement), [`Subscription`](#subscription), [`Status`](#status), [`ActivityType`](#activitytype), [`Presence`](#presence), [`PresenceUpdate`](#presenceupdate), [`OnlyUserId`](#onlyuserid), [`ClientStatus`](#clientstatus), [`Activity`](#activity), [`ActivityTimestamps`](#activitytimestamps), [`ActivityParty`](#activityparty), [`ActivityAssets`](#activityassets), [`ActivitySecrets`](#activitysecrets), [`ScheduledEventType`](#scheduledeventtype), [`ScheduledEventStatus`](#scheduledeventstatus), [`ScheduledEvent`](#scheduledevent), [`ScheduledEventPlace`](#scheduledeventplace), [`RecurrenceRule`](#recurrencerule), [`NthWeekday`](#nthweekday), [`ScheduledEventOptions`](#scheduledeventoptions), [`ScheduledEventUser`](#scheduledeventuser), [`ScheduledEventInterest`](#scheduledeventinterest), [`ScheduledEventException`](#scheduledeventexception), [`ScheduledEventExceptionOptions`](#scheduledeventexceptionoptions), [`Sticker`](#sticker), [`StickerItem`](#stickeritem), [`StickerPack`](#stickerpack), [`StickerEdit`](#stickeredit), [`User`](#user), [`AvatarDecoration`](#avatardecoration), [`Collectibles`](#collectibles), [`Nameplate`](#nameplate), [`PrimaryGuild`](#primaryguild), [`Member`](#member), [`MemberEdit`](#memberedit), [`CurrentMemberEdit`](#currentmemberedit), [`CurrentUserEdit`](#currentuseredit), [`Verifier`](#verifier), [`VoiceState`](#voicestate), [`VoiceRegion`](#voiceregion), [`VoiceServerUpdate`](#voiceserverupdate), [`VoiceChannelEffect`](#voicechanneleffect), [`VoiceChannelInfo`](#voicechannelinfo), [`ChannelInfo`](#channelinfo), [`StageInstance`](#stageinstance), [`Sound`](#sound), [`NewSound`](#newsound), [`SoundEdit`](#soundedit), [`WebhookType`](#webhooktype), [`Webhook`](#webhook), [`SourceGuild`](#sourceguild), [`SourceChannel`](#sourcechannel), [`parse_webhook_url`](#parse-webhook-url), [`WebhookEdit`](#webhookedit)

<h2 id="application">Application</h2>

```rust
pub struct Application {
    pub id: ApplicationId,
    pub name: str = "",
    pub icon: Option<str> = .None,
    pub description: str = "",
    /// False if only the owner can add the bot.
    pub bot_public: bool = true,
    pub bot: Option<User> = .None,
    pub owner: Option<User> = .None,
    pub team: Option<Team> = .None,
    /// Checks interactions that arrive over HTTP: see Verifier.
    pub verify_key: str = "",
    pub flags: u64 = 0,
    pub approximate_guild_count: Option<u64> = .None,
    pub approximate_user_install_count: Option<u64> = .None,
    pub interactions_endpoint_url: Option<str> = .None,
    pub tags: Vec<str> = [],
    /// The app's support server.
    pub guild_id: Option<GuildId> = .None,
    /// What it sells, if it is a game.
    pub primary_sku_id: Option<SkuId> = .None,
    pub slug: Option<str> = .None,
    pub cover_image: Option<str> = .None,
    pub terms_of_service_url: Option<str> = .None,
    pub privacy_policy_url: Option<str> = .None,
    pub rpc_origins: Vec<str> = [],
    pub bot_require_code_grant: bool = false,
    pub redirect_uris: Vec<str> = [],
    pub approximate_user_authorization_count: Option<u64> = .None,
    pub role_connections_verification_url: Option<str> = .None,
    pub event_webhooks_url: Option<str> = .None,
    /// 1 off, 2 on, 3 turned off by Discord.
    pub event_webhooks_status: Option<u64> = .None,
    pub event_webhooks_types: Vec<str> = [],
    pub install_params: Option<InstallParams> = .None,
    /// By where the app is installed: `0` in servers, `1` for users.
    pub integration_types_config: Map<str, IntegrationTypeConfig> = Map.new(),
    pub custom_install_url: Option<str> = .None,
}
```

An app.

<h2 id="installparams">InstallParams</h2>

```rust
pub struct InstallParams { pub scopes: Vec<str> = [], pub permissions: Permissions = Permissions {} }
```

What the link that adds the app asks for.

<h2 id="integrationtypeconfig">IntegrationTypeConfig</h2>

```rust
pub struct IntegrationTypeConfig { @std.Json(omit_empty) pub oauth2_install_params: Option<InstallParams> = .None }
```

What the app asks for in one kind of installation.

<h2 id="team">Team</h2>

```rust
pub struct Team {
    pub id: Snowflake,
    pub name: str = "",
    pub owner_user_id: Option<UserId> = .None,
    pub members: Vec<TeamMember> = [],
    pub icon: Option<str> = .None,
}
```

The team that owns an app.

<h2 id="teammember">TeamMember</h2>

```rust
pub struct TeamMember {
    pub user: User,
    pub role: str = "",
    /// 1 invited, 2 accepted.
    pub membership_state: u64 = 2,
}
```

Someone in a [`Team`](#team).

<h2 id="applicationedit">ApplicationEdit</h2>

```rust
pub struct ApplicationEdit {
    pub description: Option<str> = .None,
    /// From data_uri. `.Some(.None)` removes it.
    pub icon: Option<Option<str>> = .None,
    /// Where Discord sends interactions, instead of to the gateway.
    pub interactions_endpoint_url: Option<str> = .None,
    pub tags: Option<Vec<str>> = .None,
    pub cover_image: Option<Option<str>> = .None,
    pub custom_install_url: Option<str> = .None,
    pub role_connections_verification_url: Option<str> = .None,
    pub install_params: Option<InstallParams> = .None,
    pub integration_types_config: Option<Map<str, IntegrationTypeConfig>> = .None,
    /// Only the limited versions of the privileged intents can be set.
    pub flags: Option<u64> = .None,
    pub event_webhooks_url: Option<str> = .None,
    /// 1 off, 2 on.
    pub event_webhooks_status: Option<u64> = .None,
    pub event_webhooks_types: Option<Vec<str>> = .None,
}
```

Changes to the app. `.None` leaves a part as it is.

<h2 id="commandpermissions">CommandPermissions</h2>

```rust
pub struct CommandPermissions {
    /// The command's id, or the application's for all commands without settings of their own.
    pub id: Snowflake,
    pub application_id: ApplicationId,
    pub guild_id: GuildId,
    pub permissions: Vec<CommandPermission> = [],
}
```

Who may use a command in a server.

<h2 id="commandpermission">CommandPermission</h2>

```rust
pub struct CommandPermission {
    /// The role, user or channel.
    pub id: Snowflake,
    /// 1 for a role, 2 for a user, 3 for a channel.
    pub kind: u64,
    pub permission: bool,
}
```

Whether a role, user or channel may use a command.

<h2 id="roleconnectionmetadata">RoleConnectionMetadata</h2>

```rust
pub struct RoleConnectionMetadata {
    /// 1 at most, 2 at least, 3 equal, 4 different, 5 a date before, 6 a date after, 7 true, 8 false.
    pub kind: u64,
    pub key: str,
    pub name: str,
    pub description: str,
}
```

One of the facts that a server can ask of members for a linked role.

<h2 id="roleconnection">RoleConnection</h2>

```rust
pub struct RoleConnection {
    pub platform_name: Option<str> = .None,
    pub platform_username: Option<str> = .None,
    pub metadata: Map<str, str> = Map.new(),
}
```

What an app knows about a user, for linked roles.

<h2 id="connection">Connection</h2>

```rust
pub struct Connection {
    pub id: str,
    pub name: str = "",
    /// Such as `github`.
    pub kind: str = "",
    pub verified: bool = false,
    pub revoked: bool = false,
    pub friend_sync: bool = false,
    pub show_activity: bool = false,
    pub two_way_link: bool = false,
    /// 0 only for the user, 1 for everyone.
    pub visibility: u64 = 0,
    pub integrations: Vec<Integration> = [],
}
```

An account that a user has linked.

<h2 id="accesstoken">AccessToken</h2>

```rust
pub struct AccessToken {
    pub access_token: Token,
    /// Seconds.
    pub expires_in: u64 = 0,
    /// Gets a new access token. Missing for tokens of the app itself.
    pub refresh_token: Option<Token> = .None,
    /// What it allows, separated by spaces.
    pub scope: str = "",
}
```

Lets an app act for a user, from OAuth2.

<h2 id="authorization">Authorization</h2>

```rust
pub struct Authorization {
    pub application: Application,
    pub scopes: Vec<str> = [],
    /// ISO 8601.
    pub expires: str = "",
    pub user: Option<User> = .None,
}
```

What an access token belongs to.

<h2 id="activityinstance">ActivityInstance</h2>

```rust
pub struct ActivityInstance {
    pub application_id: ApplicationId,
    pub instance_id: str,
    pub launch_id: Snowflake,
    pub location: ActivityLocation,
    pub users: Vec<UserId> = [],
}
```

A running activity of the app.

<h2 id="activitylocation">ActivityLocation</h2>

```rust
pub struct ActivityLocation {
    pub id: str,
    /// `gc` in a server, `pc` in a direct message.
    pub kind: str = "",
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
}
```

Where an activity runs.

<h2 id="invite-url">invite_url</h2>

```rust
pub fn invite_url(app: ApplicationId, permissions: Permissions, scopes: Vec<str> = ["bot", "applications.commands"]) -> str
```

Where someone adds the bot to a server. `scopes` are usually `bot` and `applications.commands`.

<h2 id="authorization-url">authorization_url</h2>

```rust
pub fn authorization_url(app: ApplicationId, redirect_uri: str, scopes: Vec<str>, state: str, code_challenge: str = "") -> str
```

Where a user allows an app to act for them. Discord sends them back to `redirect_uri` with a
`code` for `exchange_code`, and with `state`.

`state` must be random and tied to the user's browser session. Check it when they come back, or
someone else could slip in their own login. `code_challenge` is for PKCE: the SHA-256 of a random
`code_verifier`, in URL-safe Base64 without padding.

<h2 id="auditlogaction">AuditLogAction</h2>

```rust
pub enum AuditLogAction {
    GuildUpdate,
    ChannelCreate,
    ChannelUpdate,
    ChannelDelete,
    ChannelOverwriteCreate,
    ChannelOverwriteUpdate,
    ChannelOverwriteDelete,
    ChannelPositionUpdate,
    MemberKick,
    MemberPrune,
    MemberBanAdd,
    MemberBanRemove,
    MemberUpdate,
    MemberRoleUpdate,
    MemberMove,
    MemberDisconnect,
    BotAdd,
    RoleCreate,
    RoleUpdate,
    RoleDelete,
    RolePositionUpdate,
    InviteCreate,
    InviteUpdate,
    InviteDelete,
    WebhookCreate,
    WebhookUpdate,
    WebhookDelete,
    EmojiCreate,
    EmojiUpdate,
    EmojiDelete,
    MessageDelete,
    MessageBulkDelete,
    MessagePin,
    MessageUnpin,
    IntegrationCreate,
    IntegrationUpdate,
    IntegrationDelete,
    StageInstanceCreate,
    StageInstanceUpdate,
    StageInstanceDelete,
    StickerCreate,
    StickerUpdate,
    StickerDelete,
    ScheduledEventCreate,
    ScheduledEventUpdate,
    ScheduledEventDelete,
    ThreadCreate,
    ThreadUpdate,
    ThreadDelete,
    CommandPermissionUpdate,
    SoundCreate,
    SoundUpdate,
    SoundDelete,
    AutoModerationRuleCreate,
    AutoModerationRuleUpdate,
    AutoModerationRuleDelete,
    AutoModerationBlockMessage,
    AutoModerationFlagToChannel,
    AutoModerationTimeout,
    AutoModerationQuarantine,
    /// Another one, by Discord's number for it.
    Other(u64),
}
```

What was done.

<h2 id="auditlogentry">AuditLogEntry</h2>

```rust
pub struct AuditLogEntry {
    pub id: AuditLogEntryId,
    /// Only in Event.GuildAuditLogEntryCreate.
    pub guild_id: Option<GuildId> = .None,
    /// What was changed. What the id belongs to depends on `action_type`.
    pub target_id: Option<str> = .None,
    /// Who changed it.
    pub user_id: Option<UserId> = .None,
    pub action_type: AuditLogAction,
    pub changes: Vec<AuditLogChange> = [],
    /// More about some actions, as JSON.
    pub options: str = "null",
    pub reason: Option<str> = .None,
}
```

One change.

<h2 id="auditlogchange">AuditLogChange</h2>

```rust
pub struct AuditLogChange {
    /// The field, such as `name`.
    pub key: str,
    /// As JSON. `null` if there was none.
    pub old_value: str = "null",
    pub new_value: str = "null",
}
```

One thing that was changed, before and after.

<h2 id="auditlog">AuditLog</h2>

```rust
pub struct AuditLog {
    pub audit_log_entries: Vec<AuditLogEntry> = [],
    pub users: Vec<User> = [],
    pub webhooks: Vec<Webhook> = [],
    pub threads: Vec<Channel> = [],
    pub guild_scheduled_events: Vec<ScheduledEvent> = [],
    pub auto_moderation_rules: Vec<AutoModerationRule> = [],
    pub application_commands: Vec<Command> = [],
    pub integrations: Vec<Integration> = [],
}
```

Part of a server's audit log, newest first, with the people and things it names.

<h2 id="automoderationtrigger">AutoModerationTrigger</h2>

```rust
pub enum AutoModerationTrigger {
    Keyword,
    Spam,
    /// Words from Discord's own lists.
    KeywordPreset,
    MentionSpam,
    MemberProfile,
    /// One this version doesn't know.
    Other(u64),
}
```

What a rule reacts to.

<h2 id="automoderationactiontype">AutoModerationActionType</h2>

```rust
pub enum AutoModerationActionType {
    BlockMessage,
    SendAlertMessage,
    Timeout,
    BlockMemberInteraction,
    /// One this version doesn't know.
    Other(u64),
}
```

What a rule does.

<h2 id="automoderationrule">AutoModerationRule</h2>

```rust
pub struct AutoModerationRule {
    pub id: AutoModerationRuleId,
    pub guild_id: GuildId,
    pub name: str = "",
    pub creator_id: UserId,
    /// 1 when a message is sent or edited, 2 when a member changes their profile.
    pub event_type: u64 = 1,
    pub trigger_type: AutoModerationTrigger,
    pub trigger_metadata: AutoModerationFilter = AutoModerationFilter {},
    pub actions: Vec<AutoModerationAction> = [],
    pub enabled: bool = false,
    pub exempt_roles: Vec<RoleId> = [],
    pub exempt_channels: Vec<ChannelId> = [],
}
```

A rule.

<h2 id="automoderationfilter">AutoModerationFilter</h2>

```rust
pub struct AutoModerationFilter {
    /// Words, with `*` for any other letters: `cat*`, `*cat`, `*cat*`.
    pub keyword_filter: Vec<str> = [],
    /// Regular expressions, as in Rust.
    pub regex_patterns: Vec<str> = [],
    /// Discord's own lists: 1 swearing, 2 sexual content, 3 slurs.
    pub presets: Vec<u64> = [],
    /// Words that are fine after all.
    pub allow_list: Vec<str> = [],
    /// Different users and roles that one message may mention.
    pub mention_total_limit: Option<u64> = .None,
    pub mention_raid_protection_enabled: Option<bool> = .None,
}
```

What a rule looks for. Which fields count depends on the trigger.

<h2 id="automoderationaction">AutoModerationAction</h2>

```rust
pub struct AutoModerationAction {
    pub kind: AutoModerationActionType,
    pub metadata: AutoModerationActionOptions = AutoModerationActionOptions {},
}
```

What happens when a rule finds something.

<h2 id="automoderationactionoptions">AutoModerationActionOptions</h2>

```rust
pub struct AutoModerationActionOptions {
    /// Where to send alerts.
    pub channel_id: Option<ChannelId> = .None,
    /// Of a timeout, at most four weeks.
    pub duration_seconds: Option<u64> = .None,
    /// Shown to someone whose message was blocked.
    pub custom_message: Option<str> = .None,
}
```

The details of an [`AutoModerationAction`](#automoderationaction).

<h2 id="automoderationruleoptions">AutoModerationRuleOptions</h2>

```rust
pub struct AutoModerationRuleOptions {
    pub name: Option<str> = .None,
    pub event_type: Option<u64> = .None,
    pub trigger_type: Option<AutoModerationTrigger> = .None,
    pub trigger_metadata: Option<AutoModerationFilter> = .None,
    pub actions: Option<Vec<AutoModerationAction>> = .None,
    pub enabled: Option<bool> = .None,
    pub exempt_roles: Option<Vec<RoleId>> = .None,
    pub exempt_channels: Option<Vec<ChannelId>> = .None,
}
```

A rule to make, or changes to one. `.None` leaves a part as it is.

A new one needs `name`, `event_type`, `trigger_type` and `actions`. The trigger can't be changed later.

<h2 id="automoderationexecution">AutoModerationExecution</h2>

```rust
pub struct AutoModerationExecution {
    pub guild_id: GuildId,
    pub action: AutoModerationAction,
    pub rule_id: AutoModerationRuleId,
    pub rule_trigger_type: AutoModerationTrigger,
    pub user_id: UserId,
    pub channel_id: Option<ChannelId> = .None,
    /// Missing if the message was blocked.
    pub message_id: Option<MessageId> = .None,
    pub alert_system_message_id: Option<MessageId> = .None,
    /// Empty without the Intent.MessageContent intent.
    pub content: str = "",
    pub matched_keyword: Option<str> = .None,
    pub matched_content: Option<str> = .None,
}
```

A rule did something.

<h2 id="channeltype">ChannelType</h2>

```rust
pub enum ChannelType {
    GuildText, Dm, GuildVoice, GroupDm, GuildCategory, GuildAnnouncement,
    AnnouncementThread, PublicThread, PrivateThread,
    GuildStageVoice, GuildDirectory, GuildForum, GuildMedia,
    /// One this version doesn't know.
    Other(u64),
}
```

What sort of channel it is.

<h2 id="channel">Channel</h2>

```rust
pub struct Channel {
    pub id: ChannelId,
    pub kind: ChannelType,
    /// Missing in direct messages.
    pub guild_id: Option<GuildId> = .None,
    pub name: Option<str> = .None,
    pub topic: Option<str> = .None,
    /// The category, or the channel a thread is in.
    pub parent_id: Option<ChannelId> = .None,
    pub position: Option<i64> = .None,
    pub nsfw: bool = false,
    pub permission_overwrites: Vec<Overwrite> = [],
    /// Seconds between messages of one user.
    pub rate_limit_per_user: Option<u64> = .None,
    pub last_message_id: Option<MessageId> = .None,
    /// Who started a thread.
    pub owner_id: Option<UserId> = .None,
    /// The other people in a direct message.
    pub recipients: Vec<User> = [],
    /// Bits, such as 2 for a pinned forum post. See Channel.is_obfuscated.
    pub flags: u64 = 0,
    /// Of voice channels, in bits per second.
    pub bitrate: Option<u64> = .None,
    pub user_limit: Option<u64> = .None,
    /// `.None` picks one automatically.
    pub rtc_region: Option<str> = .None,
    /// Only for threads.
    pub thread_metadata: Option<ThreadMetadata> = .None,
    pub message_count: Option<u64> = .None,
    pub member_count: Option<u64> = .None,
    /// The tags of a forum post.
    pub applied_tags: Vec<ForumTagId> = [],
    /// The tags a forum has.
    pub available_tags: Vec<ForumTag> = [],
    pub default_reaction_emoji: Option<DefaultReaction> = .None,
    pub default_auto_archive_duration: Option<u64> = .None,
    /// What the user and the bot may do there. Only in interactions.
    pub permissions: Option<Permissions> = .None,
    pub app_permissions: Option<Permissions> = .None,
    /// Of a group direct message.
    pub icon: Option<str> = .None,
    /// The bot that made a group direct message.
    pub application_id: Option<ApplicationId> = .None,
    pub managed: bool = false,
    /// ISO 8601.
    pub last_pin_timestamp: Option<str> = .None,
    /// 1 automatic, 2 720p.
    pub video_quality_mode: Option<u64> = .None,
    /// The bot's own membership, if it is in the thread.
    pub member: Option<ThreadMember> = .None,
    /// Like `message_count`, but counts deleted ones too.
    pub total_message_sent: Option<u64> = .None,
    /// What new threads start with, in seconds.
    pub default_thread_rate_limit_per_user: Option<u64> = .None,
    /// Of forum posts: 0 by latest activity, 1 by age.
    pub default_sort_order: Option<u64> = .None,
    /// 1 as a list, 2 as a gallery.
    pub default_forum_layout: Option<u64> = .None,
}
```

A channel in a server, a thread, or a direct message.

<h3 id="channel-mention">Channel.mention</h3>

```rust
pub fn Channel.mention(c: Channel) -> str
```

Text that links to the channel.

<h3 id="channel-is-thread">Channel.is_thread</h3>

```rust
pub fn Channel.is_thread(c: Channel) -> bool
```

True for the three kinds of thread.

<h3 id="channel-is-obfuscated">Channel.is_obfuscated</h3>

```rust
pub fn Channel.is_obfuscated(c: Channel) -> bool
```

True if the bot can't view the channel. Discord then hides its name and settings, so don't show
or copy them.

<h2 id="threadmetadata">ThreadMetadata</h2>

```rust
pub struct ThreadMetadata {
    pub archived: bool = false,
    /// Minutes without a message until the thread is hidden.
    pub auto_archive_duration: u64 = 1440,
    /// ISO 8601.
    pub archive_timestamp: str = "",
    /// True if only moderators can open it again.
    pub locked: bool = false,
    pub invitable: Option<bool> = .None,
    pub create_timestamp: Option<str> = .None,
}
```

The state of a thread.

<h2 id="threadmember">ThreadMember</h2>

```rust
pub struct ThreadMember {
    /// The thread.
    pub id: Option<ChannelId> = .None,
    pub user_id: Option<UserId> = .None,
    /// Only in Event.ThreadMemberUpdate.
    pub guild_id: Option<GuildId> = .None,
    /// ISO 8601.
    pub join_timestamp: str = "",
    /// Only if asked for.
    pub member: Option<Member> = .None,
    pub flags: u64 = 0,
}
```

Someone who is in a thread.

<h2 id="threadlist">ThreadList</h2>

```rust
pub struct ThreadList {
    pub threads: Vec<Channel> = [],
    pub members: Vec<ThreadMember> = [],
    /// True if there are more to ask for.
    pub has_more: bool = false,
}
```

Threads, with the bot's own membership in those it has joined.

<h2 id="threadlistsync">ThreadListSync</h2>

```rust
pub struct ThreadListSync {
    pub guild_id: GuildId,
    /// Empty for the whole server.
    pub channel_ids: Vec<ChannelId> = [],
    pub threads: Vec<Channel> = [],
    pub members: Vec<ThreadMember> = [],
}
```

The bot can see a channel it couldn't before, and these are its threads.

<h2 id="threadmembersupdate">ThreadMembersUpdate</h2>

```rust
pub struct ThreadMembersUpdate {
    pub id: ChannelId,
    pub guild_id: GuildId,
    /// Stops at 50.
    pub member_count: u64 = 0,
    pub added_members: Vec<ThreadMember> = [],
    pub removed_member_ids: Vec<UserId> = [],
}
```

People were added to a thread or removed from it.

<h2 id="forumtag">ForumTag</h2>

```rust
pub struct ForumTag {
    /// Leave it out for a new tag.
    pub id: Option<ForumTagId> = .None,
    pub name: str,
    /// True if only moderators can use it.
    pub moderated: bool = false,
    pub emoji_id: Option<EmojiId> = .None,
    pub emoji_name: Option<str> = .None,
}
```

A label for the posts of a forum.

<h2 id="defaultreaction">DefaultReaction</h2>

```rust
pub struct DefaultReaction { pub emoji_id: Option<EmojiId> = .None, pub emoji_name: Option<str> = .None }
```

The emoji that a forum suggests for posts.

<h2 id="channeloptions">ChannelOptions</h2>

```rust
pub struct ChannelOptions {
    pub name: Option<str> = .None,
    pub kind: Option<ChannelType> = .None,
    pub topic: Option<Option<str>> = .None,
    pub nsfw: Option<bool> = .None,
    /// The category.
    pub parent_id: Option<Option<ChannelId>> = .None,
    pub position: Option<u64> = .None,
    /// All that should apply.
    pub permission_overwrites: Option<Vec<Overwrite>> = .None,
    /// Seconds between messages of one user, at most six hours.
    pub rate_limit_per_user: Option<u64> = .None,
    /// For voice channels.
    pub bitrate: Option<u64> = .None,
    pub user_limit: Option<u64> = .None,
    pub rtc_region: Option<Option<str>> = .None,
    /// For forums.
    pub available_tags: Option<Vec<ForumTag>> = .None,
    pub default_reaction_emoji: Option<Option<DefaultReaction>> = .None,
    pub default_auto_archive_duration: Option<u64> = .None,
    /// 0 by latest activity, 1 by age.
    pub default_sort_order: Option<u64> = .None,
    /// 1 as a list, 2 as a gallery.
    pub default_forum_layout: Option<u64> = .None,
    pub flags: Option<u64> = .None,
    /// For threads, like the rest.
    pub archived: Option<bool> = .None,
    /// 60, 1440, 4320 or 10080 minutes.
    pub auto_archive_duration: Option<u64> = .None,
    pub locked: Option<bool> = .None,
    pub invitable: Option<bool> = .None,
    pub applied_tags: Option<Vec<ForumTagId>> = .None,
    /// For voice channels: 1 automatic, 2 720p.
    pub video_quality_mode: Option<u64> = .None,
    /// What new threads start with, in seconds.
    pub default_thread_rate_limit_per_user: Option<u64> = .None,
}
```

A channel to make, or changes to one or to a thread. `.None` leaves a part as it is, and
`.Some(.None)` removes it.

A new channel needs a `name`.

<h2 id="newthread">NewThread</h2>

```rust
pub struct NewThread {
    pub name: str,
    /// Only for a thread without a message. ChannelType.PrivateThread unless you say otherwise.
    pub kind: Option<ChannelType> = .None,
    /// 60, 1440, 4320 or 10080 minutes.
    pub auto_archive_duration: Option<u64> = .None,
    pub rate_limit_per_user: Option<u64> = .None,
    /// Whether members can add others to a private thread.
    pub invitable: Option<bool> = .None,
}
```

A thread to start.

<h2 id="forumpost">ForumPost</h2>

```rust
pub struct ForumPost {
    pub name: str,
    pub message: MessageOptions,
    pub applied_tags: Vec<ForumTagId> = [],
    pub auto_archive_duration: Option<u64> = .None,
    /// Seconds between messages of one user.
    pub rate_limit_per_user: Option<u64> = .None,
}
```

A post in a forum.

<h3 id="forumpost-to-body">ForumPost.to_body</h3>

```rust
pub fn ForumPost.to_body(p: ForumPost) -> str
```

The post as Discord's API takes it, without the contents of files.

<h2 id="followedchannel">FollowedChannel</h2>

```rust
pub struct FollowedChannel { pub channel_id: ChannelId, pub webhook_id: WebhookId }
```

The messages of an announcement channel now also go to another channel, through this webhook.

<h2 id="commandtype">CommandType</h2>

```rust
pub enum CommandType {
    /// A slash command.
    ChatInput,
    /// In the menu of a user.
    User,
    /// In the menu of a message.
    Message,
    /// Opens the app's activity. See `handler`.
    PrimaryEntryPoint,
    Other(u64),
}
```

Where a command shows up.

<h2 id="optiontype">OptionType</h2>

```rust
pub enum OptionType { SubCommand, SubCommandGroup, String, Integer, Boolean, User, Channel, Role, Mentionable, Number, Attachment, Other(u64) }
```

What an option takes.

<h2 id="command">Command</h2>

```rust
pub struct Command {
    /// Set by Discord.
    pub id: Option<CommandId> = .None,
    pub kind: CommandType = .ChatInput,
    /// 1 to 32 characters. Slash commands are lowercase, without spaces.
    pub name: str,
    /// 1 to 100 characters. Empty for user and message commands.
    pub description: str = "",
    pub options: Vec<CommandOption> = [],
    /// Who sees the command, unless the server's admins change it. `.None` is everyone.
    pub default_member_permissions: Option<Permissions> = .None,
    /// Where it can be used: 0 in servers, 1 in direct messages with the bot, 2 in other direct
    /// messages. `.None` is everywhere the app is installed.
    pub contexts: Option<Vec<u64>> = .None,
    /// Where the app must be installed: 0 in the server, 1 for the user. `.None` is as the app is set up.
    pub integration_types: Option<Vec<u64>> = .None,
    /// The name and description in other languages, such as `de`.
    pub name_localizations: Option<Map<str, str>> = .None,
    pub description_localizations: Option<Map<str, str>> = .None,
    pub nsfw: bool = false,
    /// For CommandType.PrimaryEntryPoint: 1 to answer yourself, 2 to let Discord open the activity.
    pub handler: Option<u64> = .None,
    /// Set by Discord, like the rest.
    pub application_id: Option<ApplicationId> = .None,
    /// Set if it is only for one server.
    pub guild_id: Option<GuildId> = .None,
    /// Changes with the command.
    pub version: Option<Snowflake> = .None,
}
```

A command to register, or one that Discord has.

```rust
discord.Command.new("echo", "Repeats what you say")
    .with_option(discord.CommandOption.new(.String, "text", "What to repeat").required())
```

<h3 id="command-new">Command.new</h3>

```rust
pub fn Command.new(name: str, description: str) -> Command
```

A slash command.

<h3 id="command-with-option">Command.with_option</h3>

```rust
pub fn Command.with_option(move c: Command, option: CommandOption) -> Command
```

Adds an option. Required options come before the others.

<h3 id="command-with-default-member-permissions">Command.with_default_member_permissions</h3>

```rust
pub fn Command.with_default_member_permissions(move c: Command, list: Vec<Permission>) -> Command
```

Shows the command only to members with all of these permissions. The server's admins can change it.

<h3 id="command-for-user">Command.for_user</h3>

```rust
pub fn Command.for_user(name: str) -> Command
```

A command in the menu of users.

<h3 id="command-for-message">Command.for_message</h3>

```rust
pub fn Command.for_message(name: str) -> Command
```

A command in the menu of messages.

<h3 id="command-validate">Command.validate</h3>

```rust
pub fn Command.validate(command: Command) fails { Error }
```

Checks slash command names, descriptions, option order, nesting and choice counts.

<h2 id="commandoption">CommandOption</h2>

```rust
pub struct CommandOption {
    pub kind: OptionType,
    pub name: str,
    pub description: str = "",
    pub name_localizations: Option<Map<str, str>> = .None,
    pub description_localizations: Option<Map<str, str>> = .None,
    pub required: bool = false,
    /// If there are any, only these values are allowed.
    pub choices: Vec<Choice> = [],
    /// The options of a subcommand, or the subcommands of a group.
    pub options: Vec<CommandOption> = [],
    /// Kinds of channel to offer.
    pub channel_types: Vec<ChannelType> = [],
    pub min_value: Option<ChoiceValue> = .None,
    pub max_value: Option<ChoiceValue> = .None,
    pub min_length: Option<u64> = .None,
    pub max_length: Option<u64> = .None,
    /// For attachments: `image`, `video`, `audio` or endings such as `.pdf`.
    pub file_types: Vec<str> = [],
    /// Asks the bot for suggestions while the user types.
    pub autocomplete: bool = false,
}
```

An option of a command, or a subcommand.

<h3 id="commandoption-new">CommandOption.new</h3>

```rust
pub fn CommandOption.new(kind: OptionType, name: str, description: str) -> CommandOption
```

An option that people can leave out. [`CommandOption.required`](#commandoption-required) changes that.

<h3 id="commandoption-required">CommandOption.required</h3>

```rust
pub fn CommandOption.required(move o: CommandOption) -> CommandOption
```

The user can't leave this option out.

<h3 id="commandoption-with-choice">CommandOption.with_choice</h3>

```rust
pub fn CommandOption.with_choice(move o: CommandOption, name: str, value: ChoiceValue) -> CommandOption
```

Adds a value to pick from.

<h3 id="commandoption-with-option">CommandOption.with_option</h3>

```rust
pub fn CommandOption.with_option(move o: CommandOption, inner: CommandOption) -> CommandOption
```

Adds an option to a subcommand, or a subcommand to a group.

<h2 id="choice">Choice</h2>

```rust
pub struct Choice {
    pub name: str,
    pub value: ChoiceValue,
    pub name_localizations: Option<Map<str, str>> = .None,
}
```

A value to pick from, or a suggestion.

<h2 id="choicevalue">ChoiceValue</h2>

```rust
pub enum ChoiceValue { String(str), Integer(i64), Number(f64) }
```

What a choice stands for.

<h2 id="component">Component</h2>

```rust
pub enum Component {
    /// Up to five buttons and overflow menus, or one menu.
    ActionRow(Vec<Component>),
    Button(Button),
    StringSelect(StringSelect),
    /// A menu that Discord fills with users, roles or channels.
    EntitySelect(EntitySelect),
    /// A button that opens a small menu of actions.
    OverflowMenu(Vec<MenuGroup>),

    /// Layout: text with Discord's formatting. A layout can have 4000 characters in all.
    TextDisplay(str),
    /// Layout: one to three texts, with a button, thumbnail or overflow menu next to them.
    Section { texts: Vec<str>, accessory: Component },
    /// A small picture next to a section.
    Thumbnail(MediaItem),
    /// Layout: one to ten pictures or videos.
    MediaGallery(Vec<MediaItem>),
    /// Layout: a file that is sent with the message, as `attachment://name`.
    /// Received files may include the file `name` and its `size` in bytes.
    File { url: str, spoiler: bool = false, name: Option<str> = .None, size: Option<u64> = .None, metadata: MediaMetadata = MediaMetadata {} },
    /// Layout: space, with a line unless `divider` is false.
    Separator { divider: bool = true, large: bool = false },
    /// Layout: a frame around other parts, with a stripe in `accent_color`.
    Container { components: Vec<Component>, accent_color: Option<u64> = .None, spoiler: bool = false },
    /// Layout: parts that people can open and close.
    Collapsible(Vec<CollapsibleItem>),

    /// In modals: a name for the input inside.
    Label { label: str, description: Option<str> = .None, component: Component },
    TextInput(TextInput),
    FileUpload(FileUpload),
    /// In modals: exactly one of two to ten options.
    RadioGroup(OptionGroup),
    /// In modals: any of one to ten options.
    CheckboxGroup(OptionGroup),
    Checkbox { custom_id: str, selected: bool = false },
    /// In modals: a color, as a number.
    ColorPicker { custom_id: str, selected: Option<u64> = .None, required: bool = true },

    /// One this version doesn't know, as JSON. It can be sent too.
    Other { kind: u64, json: str },
}
```

A part of a message or modal.

A message holds either text and embeds, with action rows under them, or a layout: text displays,
sections, containers and the like. With a layout, `content` and `embeds` must stay empty.
A modal holds labels, with one input each, and text displays.

<h3 id="component-buttons">Component.buttons</h3>

```rust
pub fn Component.buttons(list: Vec<Button>) -> Component
```

An action row of up to five buttons.

<h3 id="component-validate">Component.validate</h3>

```rust
pub fn Component.validate(part: Component) fails { Error }
```

Checks the size of rows, buttons, select menus and sections.

<h2 id="mediaitem">MediaItem</h2>

```rust
pub struct MediaItem {
    pub url: str,
    /// Alternative text for people who can't see it.
    pub description: Option<str> = .None,
    pub spoiler: bool = false,
    /// Only for thumbnails: 0 large, 2 medium and 4 small. 1 and 3 are 0 and 2 without shrinking on
    /// narrow screens.
    pub size: u64 = 0,
    /// Set by Discord on received media.
    pub metadata: MediaMetadata = MediaMetadata {},
}
```

A picture or video. `url` is `https://..`, or `attachment://name` for a file sent with the message.

<h2 id="mediametadata">MediaMetadata</h2>

```rust
pub struct MediaMetadata {
    pub proxy_url: Option<str> = .None,
    pub height: Option<u64> = .None,
    pub width: Option<u64> = .None,
    pub placeholder: Option<str> = .None,
    pub placeholder_version: Option<u64> = .None,
    pub content_type: Option<str> = .None,
    pub flags: Option<u64> = .None,
    pub attachment_id: Option<AttachmentId> = .None,
    /// A missing scan does not tell you whether the file is safe.
    pub content_scan_metadata: Option<ContentScanMetadata> = .None,
}
```

Details Discord supplies for a file, thumbnail or gallery item.

<h2 id="contentscanmetadata">ContentScanMetadata</h2>

```rust
pub struct ContentScanMetadata { pub flags: u64 }
```

What Discord found when it looked at a file.

<h2 id="collapsibleitem">CollapsibleItem</h2>

```rust
pub struct CollapsibleItem {
    pub label: str,
    pub components: Vec<Component>,
    pub description: Option<str> = .None,
    /// Open from the start.
    pub expanded: bool = false,
}
```

One part of a `Component.Collapsible`.

<h2 id="menugroup">MenuGroup</h2>

```rust
pub struct MenuGroup { pub label: str = "", pub actions: Vec<MenuAction> }
```

Actions in an `Component.OverflowMenu`, with a header if `label` isn't empty.

<h2 id="menuaction">MenuAction</h2>

```rust
pub struct MenuAction {
    pub label: str,
    /// Comes back in the interaction. Empty for links.
    pub custom_id: str = "",
    /// Opens a page instead.
    pub url: str = "",
    /// Shown as something that can't be undone.
    pub danger: bool = false,
    pub description: Option<str> = .None,
    pub emoji: Option<Emoji> = .None,
    pub disabled: bool = false,
}
```

One action in a [`MenuGroup`](#menugroup).

<h2 id="fileupload">FileUpload</h2>

```rust
pub struct FileUpload {
    pub custom_id: str,
    pub min_values: u64 = 1,
    /// At most ten.
    pub max_values: u64 = 1,
    pub required: bool = true,
    /// `image`, `video`, `audio` or endings such as `.pdf`. Discord only looks at the name, so check
    /// what is in the file.
    pub file_types: Vec<str> = [],
}
```

Lets people upload files in a modal. The interaction has their ids, and `resolved` the files.

<h2 id="optiongroup">OptionGroup</h2>

```rust
pub struct OptionGroup {
    pub custom_id: str,
    pub options: Vec<SelectOption>,
    pub required: bool = true,
    /// Only for checkboxes.
    pub min_values: Option<u64> = .None,
    pub max_values: Option<u64> = .None,
}
```

Radio buttons or checkboxes in a form.

<h2 id="buttonstyle">ButtonStyle</h2>

```rust
pub enum ButtonStyle { Primary, Secondary, Success, Danger, Link, Premium, Other(u64) }
```

The look of a button.

<h2 id="button">Button</h2>

```rust
pub struct Button {
    pub style: ButtonStyle,
    pub label: str = "",
    pub emoji: Option<Emoji> = .None,
    /// Comes back in the interaction when someone clicks. Empty for links.
    pub custom_id: str = "",
    /// Where a link button leads.
    pub url: str = "",
    pub disabled: bool = false,
    /// What a ButtonStyle.Premium button sells.
    pub sku_id: Option<SkuId> = .None,
}
```

A button. Make one with [`Button.new`](#button-new) or [`Button.link`](#button-link).

<h3 id="button-new">Button.new</h3>

```rust
pub fn Button.new<I: CustomId>(style: ButtonStyle, custom_id: I, label: str) -> Button
```

A button that sends your bot an interaction. Its id is a text of 1 to 100 characters, or an enum
with `Components`.

<h3 id="button-link">Button.link</h3>

```rust
pub fn Button.link(url: str, label: str) -> Button
```

A button that opens a page. Your bot isn't told about clicks.

<h3 id="button-premium">Button.premium</h3>

```rust
pub fn Button.premium(sku: SkuId) -> Button
```

A button that sells something. Discord writes the label.

<h2 id="stringselect">StringSelect</h2>

```rust
pub struct StringSelect {
    pub custom_id: str,
    pub options: Vec<SelectOption>,
    /// Shown until something is picked.
    pub placeholder: str = "",
    pub min_values: u64 = 1,
    pub max_values: u64 = 1,
    pub disabled: bool = false,
    /// In modals: whether something must be picked.
    pub required: bool = true,
}
```

A menu with your own options.

<h2 id="selectoption">SelectOption</h2>

```rust
pub struct SelectOption {
    pub label: str,
    /// What your bot receives.
    pub value: str,
    pub description: Option<str> = .None,
    pub emoji: Option<Emoji> = .None,
    /// Picked from the start.
    pub selected: bool = false,
}
```

One line of a menu.

<h2 id="entitykind">EntityKind</h2>

```rust
pub enum EntityKind { User, Role, Mentionable, Channel }
```

What an [`EntitySelect`](#entityselect) offers.

<h2 id="entityselect">EntitySelect</h2>

```rust
pub struct EntitySelect {
    pub kind: EntityKind,
    pub custom_id: str,
    pub placeholder: str = "",
    pub min_values: u64 = 1,
    pub max_values: u64 = 1,
    pub disabled: bool = false,
    /// In modals: whether something must be picked.
    pub required: bool = true,
    /// Which kinds of channel to offer. Empty for all.
    pub channel_types: Vec<ChannelType> = [],
    /// What is picked from the start.
    pub default_values: Vec<DefaultValue> = [],
}
```

A menu that Discord fills with users, roles or channels.

<h2 id="defaultvalue">DefaultValue</h2>

```rust
pub struct DefaultValue {
    pub id: Snowflake,
    /// `user`, `role` or `channel`.
    pub kind: str,
}
```

Something that is picked from the start in an [`EntitySelect`](#entityselect).

<h2 id="textinput">TextInput</h2>

```rust
pub struct TextInput {
    pub custom_id: str,
    /// Several lines instead of one.
    pub paragraph: bool = false,
    pub placeholder: str = "",
    /// Text that is there from the start.
    pub value: str = "",
    pub min_length: Option<u64> = .None,
    pub max_length: Option<u64> = .None,
    pub required: bool = true,
}
```

A box for text in a modal. Put it in a `Component.Label`.

<h2 id="modal">Modal</h2>

```rust
pub struct Modal {
    pub custom_id: str,
    pub title: str,
    /// One to five labels and text displays.
    pub components: Vec<Component>,
}
```

A form that opens over Discord, in answer to a command or a click.

<h3 id="modal-new">Modal.new</h3>

```rust
pub fn Modal.new(custom_id: str, title: str) -> Modal
```

An empty form.

<h3 id="modal-with-text-input">Modal.with_text_input</h3>

```rust
pub fn Modal.with_text_input(move m: Modal, label: str, input: TextInput) -> Modal
```

Adds a text input with a label over it.

<h3 id="modal-with-component">Modal.with_component</h3>

```rust
pub fn Modal.with_component(move m: Modal, label: str, input: Component) -> Modal
```

Adds another input with a label over it.

<h2 id="embed">Embed</h2>

```rust
pub struct Embed {
    pub title: Option<str> = .None,
    pub description: Option<str> = .None,
    /// Where the title links to.
    pub url: Option<str> = .None,
    /// ISO 8601. Shown next to the footer.
    pub timestamp: Option<str> = .None,
    /// The stripe's color, such as `0x5865F2`.
    pub color: Option<u64> = .None,
    pub footer: Option<EmbedFooter> = .None,
    pub image: Option<EmbedImage> = .None,
    pub thumbnail: Option<EmbedImage> = .None,
    pub author: Option<EmbedAuthor> = .None,
    pub fields: Vec<EmbedField> = [],
    /// The type of preview Discord created, such as `rich`, `video` or `components`.
    pub kind: Option<str> = .None,
    pub video: Option<EmbedImage> = .None,
    pub provider: Option<EmbedProvider> = .None,
    /// Layout of a `components` link preview. Only Discord can generate these.
    pub components: Vec<Component> = [],
    pub audio: Option<EmbedAudio> = .None,
    /// Content scanning can add flags in a later message update.
    pub flags: Option<u64> = .None,
}
```

A framed block under a message, with a title, text, fields and images.

```rust
let embed = discord.Embed.new()
    .with_title("Weather")
    .with_description("Sunny, 21 °C")
    .with_color(0xF5C400)
    .with_field("Wind", "8 km/h", true)
```

Discord allows 10 embeds in a message and 25 fields in an embed.

<h3 id="embed-new">Embed.new</h3>

```rust
pub fn Embed.new() -> Embed
```

An empty embed.

<h3 id="embed-with-title">Embed.with_title</h3>

```rust
pub fn Embed.with_title(move e: Embed, title: str) -> Embed
```

Sets the title, up to 256 characters.

<h3 id="embed-with-description">Embed.with_description</h3>

```rust
pub fn Embed.with_description(move e: Embed, text: str) -> Embed
```

Sets the text, up to 4096 characters.

<h3 id="embed-with-url">Embed.with_url</h3>

```rust
pub fn Embed.with_url(move e: Embed, url: str) -> Embed
```

Links the title.

<h3 id="embed-with-color">Embed.with_color</h3>

```rust
pub fn Embed.with_color(move e: Embed, color: u64) -> Embed
```

Sets the color of the stripe, such as `0x5865F2`.

<h3 id="embed-with-timestamp">Embed.with_timestamp</h3>

```rust
pub fn Embed.with_timestamp(move e: Embed, at: std.time.Timestamp) -> Embed
```

Shows a time next to the footer.

<h3 id="embed-with-footer">Embed.with_footer</h3>

```rust
pub fn Embed.with_footer(move e: Embed, text: str) -> Embed
```

Sets the small text at the bottom.

<h3 id="embed-with-author">Embed.with_author</h3>

```rust
pub fn Embed.with_author(move e: Embed, name: str) -> Embed
```

Sets the line above the title.

<h3 id="embed-with-image">Embed.with_image</h3>

```rust
pub fn Embed.with_image(move e: Embed, url: str) -> Embed
```

Shows a large picture.

<h3 id="embed-with-thumbnail">Embed.with_thumbnail</h3>

```rust
pub fn Embed.with_thumbnail(move e: Embed, url: str) -> Embed
```

A small image in the corner.

<h3 id="embed-with-field">Embed.with_field</h3>

```rust
pub fn Embed.with_field(move e: Embed, name: str, value: str, inline: bool = false) -> Embed
```

Up to three `inline` fields share a row.

<h2 id="embedaudio">EmbedAudio</h2>

```rust
pub struct EmbedAudio {
    pub url: Option<str> = .None,
    pub proxy_url: Option<str> = .None,
    pub content_type: Option<str> = .None,
    pub description: Option<str> = .None,
}
```

A received audio link preview.

<h2 id="embedprovider">EmbedProvider</h2>

```rust
pub struct EmbedProvider {
    pub name: Option<str> = .None,
    pub url: Option<str> = .None,
}
```

The website that a link's preview is from.

<h2 id="embedfooter">EmbedFooter</h2>

```rust
pub struct EmbedFooter {
    pub text: str = "",
    pub icon_url: Option<str> = .None,
    pub proxy_icon_url: Option<str> = .None,
}
```

The small text at the bottom of an embed.

<h2 id="embedimage">EmbedImage</h2>

```rust
pub struct EmbedImage {
    /// `https://..`, or `attachment://name.png` for a file sent with the message.
    pub url: str = "",
    /// Discord's copy. Set by Discord, like the size.
    pub proxy_url: Option<str> = .None,
    pub width: Option<u64> = .None,
    pub height: Option<u64> = .None,
    pub description: Option<str> = .None,
    pub content_type: Option<str> = .None,
    pub placeholder: Option<str> = .None,
    pub placeholder_version: Option<u64> = .None,
    pub flags: Option<u64> = .None,
}
```

A picture in an embed.

<h2 id="embedauthor">EmbedAuthor</h2>

```rust
pub struct EmbedAuthor {
    pub name: str = "",
    pub url: Option<str> = .None,
    pub icon_url: Option<str> = .None,
    pub proxy_icon_url: Option<str> = .None,
}
```

The line above the title of an embed.

<h2 id="embedfield">EmbedField</h2>

```rust
pub struct EmbedField {
    pub name: str = "",
    pub value: str = "",
    pub inline: bool = false,
}
```

A name with a value in an embed.

<h2 id="error">Error</h2>

```rust
pub enum Error {
    /// The bot says no to a person, who gets to read why. Fail with this in a command, as in
    /// `fail .Refused("The queue is full.")`. It isn't logged, because nothing went wrong.
    Refused(str),
    /// The token doesn't look like one, or an option is wrong.
    Config(str),
    /// Discord refused the token. Nothing more is sent after this.
    Unauthorized,
    /// Discord understood the request and refused it.
    Api(ApiError),
    /// Waiting for the rate limit would take longer than the client is allowed to wait.
    RateLimited { route: str, retry_after_ms: u64 },
    /// The connection failed. `sent` is true if the request may have reached Discord, and so may
    /// have worked.
    Network { reason: str, sent: bool },
    /// Discord's answer wasn't as documented. The request itself worked.
    Decode { route: str, reason: str },
    /// Discord closed the gateway connection for a reason that trying again can't fix.
    Closed { code: u64, reason: str },
    /// The bot has connected too often today. Discord resets the token of a bot that goes over the
    /// limit, so the client stops first.
    SessionLimit { reset_after_ms: u64 },
    /// The shared store failed where going on without it would be unsafe.
    Store(str),
}
```

Every failure in this library. None of them contains the bot's token or an interaction's.

<h3 id="error-code">Error.code</h3>

```rust
pub fn Error.code(e: Error) -> Option<u64>
```

Discord's code, if it refused the request with one.

<h3 id="error-is-missing-permissions">Error.is_missing_permissions</h3>

```rust
pub fn Error.is_missing_permissions(e: Error) -> bool
```

True if the bot isn't allowed to do this, or can't see the channel.

<h3 id="error-is-not-found">Error.is_not_found</h3>

```rust
pub fn Error.is_not_found(e: Error) -> bool
```

True if the message, channel, member or the like doesn't exist.

<h3 id="error-is-outcome-unknown">Error.is_outcome_unknown</h3>

```rust
pub fn Error.is_outcome_unknown(e: Error) -> bool
```

True if the request may have worked although it failed. Check before you repeat something that
must not happen twice.

<h2 id="apierror">ApiError</h2>

```rust
pub struct ApiError {
    /// Such as `POST /channels/1/messages`. Tokens in the path are left out.
    pub route: str,
    /// The HTTP status.
    pub status: u64,
    /// Discord's code, such as 50013 for missing permissions. 0 if it sent none.
    pub code: u64,
    pub message: str,
    /// What is wrong with which field, as JSON. Empty if Discord sent no details.
    pub details: str,
}
```

Discord's reason for refusing a request.

<h2 id="bot-id-of">bot_id_of</h2>

```rust
pub fn bot_id_of(token: std.Redacted<str>) -> UserId fails { Error }
```

The bot's id, which is the first part of its token and isn't secret. Fails if `token` can't be a
bot token, without repeating it.

<h2 id="event">Event</h2>

```rust
pub enum Event {
    /// A shard has connected. Its servers follow as Event.GuildCreate.
    Ready(Ready),
    /// A shard is back after a broken connection, and has caught up on what it missed.
    Resumed { shard: u64 },
    /// A shard lost its connection. It reconnects by itself, and resumes if it can.
    Disconnected { shard: u64, reason: str },
    MessageCreate(Message),
    MessageUpdate(Message),
    MessageDelete(MessageDelete),
    MessageDeleteBulk(MessageDeleteBulk),
    MessageReactionAdd(MessageReaction),
    MessageReactionRemove(MessageReaction),
    MessageReactionRemoveAll(MessageReactionRemoveAll),
    InteractionCreate(Interaction),
    /// The bot joined a server, or a server it is in became available. After connecting there is
    /// one for each.
    GuildCreate(GuildCreate),
    GuildUpdate(Guild),
    /// The bot left a server, or was removed from it. With `unavailable` it is only an outage.
    GuildDelete(Guild),
    GuildMemberAdd(GuildMember),
    GuildMemberUpdate(GuildMember),
    GuildMemberRemove(GuildUser),
    GuildBanAdd(GuildUser),
    GuildBanRemove(GuildUser),
    GuildRoleCreate(GuildRole),
    GuildRoleUpdate(GuildRole),
    GuildRoleDelete(GuildRoleDelete),
    GuildMembersChunk(GuildMembersChunk),
    ChannelCreate(Channel),
    ChannelUpdate(Channel),
    ChannelDelete(Channel),
    ThreadCreate(Channel),
    ThreadUpdate(Channel),
    /// Only the ids and the type are set.
    ThreadDelete(Channel),
    TypingStart(TypingStart),
    MessageReactionRemoveEmoji(MessageReactionRemoveEmoji),
    MessagePollVoteAdd(PollVote),
    MessagePollVoteRemove(PollVote),
    /// Someone changed something in a server. Needs the `ViewAuditLog` permission.
    GuildAuditLogEntryCreate(AuditLogEntry),
    /// All of the server's emojis, after a change.
    GuildEmojisUpdate(GuildEmojis),
    GuildStickersUpdate(GuildStickers),
    GuildIntegrationsUpdate(OnlyGuild),
    IntegrationCreate(Integration),
    IntegrationUpdate(Integration),
    IntegrationDelete(IntegrationDelete),
    ChannelPinsUpdate(ChannelPins),
    ChannelInfo(ChannelInfo),
    ThreadListSync(ThreadListSync),
    /// The bot itself joined a thread, or its settings there changed.
    ThreadMemberUpdate(ThreadMember),
    ThreadMembersUpdate(ThreadMembersUpdate),
    InviteCreate(InviteCreate),
    InviteDelete(InviteDelete),
    PresenceUpdate(PresenceUpdate),
    /// The bot itself changed.
    UserUpdate(User),
    /// Someone joined, left or moved between voice channels, or muted themselves.
    VoiceStateUpdate(VoiceState),
    VoiceServerUpdate(VoiceServerUpdate),
    VoiceChannelEffectSend(VoiceChannelEffect),
    VoiceChannelStatusUpdate(VoiceChannelInfo),
    VoiceChannelStartTimeUpdate(VoiceChannelInfo),
    StageInstanceCreate(StageInstance),
    StageInstanceUpdate(StageInstance),
    StageInstanceDelete(StageInstance),
    GuildScheduledEventCreate(ScheduledEvent),
    GuildScheduledEventUpdate(ScheduledEvent),
    GuildScheduledEventDelete(ScheduledEvent),
    GuildScheduledEventUserAdd(ScheduledEventInterest),
    GuildScheduledEventUserRemove(ScheduledEventInterest),
    GuildSoundboardSoundCreate(Sound),
    GuildSoundboardSoundUpdate(Sound),
    GuildSoundboardSoundDelete(SoundDelete),
    GuildSoundboardSoundsUpdate(GuildSounds),
    /// The answer to `request_soundboard_sounds`.
    SoundboardSounds(GuildSounds),
    AutoModerationRuleCreate(AutoModerationRule),
    AutoModerationRuleUpdate(AutoModerationRule),
    AutoModerationRuleDelete(AutoModerationRule),
    AutoModerationActionExecution(AutoModerationExecution),
    ApplicationCommandPermissionsUpdate(CommandPermissions),
    EntitlementCreate(Entitlement),
    EntitlementUpdate(Entitlement),
    EntitlementDelete(Entitlement),
    SubscriptionCreate(Subscription),
    SubscriptionUpdate(Subscription),
    SubscriptionDelete(Subscription),
    /// A channel's webhooks changed. Discord doesn't say how.
    WebhooksUpdate(WebhooksUpdate),
    /// Discord ignored a gateway command because there were too many.
    RateLimited(GatewayRateLimit),
    /// An event this version doesn't know, with Discord's name for it and its JSON.
    Other { name: str, json: str },
    /// An event that didn't look as documented. It is reported instead of being dropped silently.
    Malformed { name: str, reason: str },
}
```

Something that happened.

The names are Discord's. Match the ones you need and end with `_ => ()`.

<h3 id="event-name">Event.name</h3>

```rust
pub fn Event.name(e: Event) -> str
```

Discord's dispatch name. Formatting an event never prints its payload or tokens.

<h3 id="event-from-json">Event.from_json</h3>

```rust
pub fn Event.from_json(name: str, json: [u8]) -> Event
```

Reads the event that Discord calls `name`. Never fails: see `Event.Other` and
`Event.Malformed`.

<h2 id="ready">Ready</h2>

```rust
pub struct Ready {
    /// The bot itself.
    pub user: User,
    /// The servers on this shard. Only the ids are set.
    pub guilds: Vec<Guild> = [],
    /// `[shard, number of shards]`.
    pub shard: Vec<u64> = [0, 1],
    pub application: ReadyApplication,
}
```

The bot has logged in.

<h2 id="readyapplication">ReadyApplication</h2>

```rust
pub struct ReadyApplication { pub id: ApplicationId }
```

The app that the bot belongs to.

<h2 id="guildcreate">GuildCreate</h2>

```rust
pub struct GuildCreate {
    pub guild: Guild,
    pub channels: Vec<Channel> = [],
    pub threads: Vec<Channel> = [],
    /// With the `GuildVoiceStates` intent. `guild_id` is missing in them.
    pub voice_states: Vec<VoiceState> = [],
    /// The bot, and with the `GuildMembers` and `GuildPresences` intents those who are online.
    pub members: Vec<Member> = [],
    pub presences: Vec<PresenceUpdate> = [],
    pub stage_instances: Vec<StageInstance> = [],
    pub guild_scheduled_events: Vec<ScheduledEvent> = [],
    pub soundboard_sounds: Vec<Sound> = [],
    /// When the bot joined, in ISO 8601.
    pub joined_at: Option<str> = .None,
    /// True if `members` isn't complete because the server is large.
    pub large: bool = false,
}
```

A server with everything in it.

<h2 id="messagedelete">MessageDelete</h2>

```rust
pub struct MessageDelete { pub id: MessageId, pub channel_id: ChannelId, pub guild_id: Option<GuildId> = .None }
```

Which message was deleted.

<h2 id="messagedeletebulk">MessageDeleteBulk</h2>

```rust
pub struct MessageDeleteBulk { pub ids: Vec<MessageId>, pub channel_id: ChannelId, pub guild_id: Option<GuildId> = .None }
```

Which messages were deleted at once.

<h2 id="messagereaction">MessageReaction</h2>

```rust
pub struct MessageReaction {
    pub user_id: UserId,
    pub channel_id: ChannelId,
    pub message_id: MessageId,
    pub guild_id: Option<GuildId> = .None,
    pub emoji: Emoji,
    /// Only when a reaction is added in a server.
    pub member: Option<Member> = .None,
    /// Only when a reaction is added, like `burst_colors`.
    pub message_author_id: Option<UserId> = .None,
    /// True for a super reaction.
    pub burst: bool = false,
    pub burst_colors: Vec<str> = [],
}
```

Someone's reaction to a message.

<h2 id="messagereactionremoveall">MessageReactionRemoveAll</h2>

```rust
pub struct MessageReactionRemoveAll { pub message_id: MessageId, pub channel_id: ChannelId, pub guild_id: Option<GuildId> = .None }
```

All reactions to a message were removed.

<h2 id="guildmember">GuildMember</h2>

```rust
pub struct GuildMember {
    pub guild_id: GuildId,
    pub member: Member,
}
```

A member and their server.

<h2 id="guilduser">GuildUser</h2>

```rust
pub struct GuildUser { pub guild_id: GuildId, pub user: User }
```

A user and a server.

<h2 id="guildrole">GuildRole</h2>

```rust
pub struct GuildRole { pub guild_id: GuildId, pub role: Role }
```

A role and its server.

<h2 id="guildroledelete">GuildRoleDelete</h2>

```rust
pub struct GuildRoleDelete { pub guild_id: GuildId, pub role_id: RoleId }
```

Which role was deleted.

<h2 id="messagereactionremoveemoji">MessageReactionRemoveEmoji</h2>

```rust
pub struct MessageReactionRemoveEmoji { pub message_id: MessageId, pub channel_id: ChannelId, pub guild_id: Option<GuildId> = .None, pub emoji: Emoji }
```

All reactions with one emoji were removed.

<h2 id="guildemojis">GuildEmojis</h2>

```rust
pub struct GuildEmojis { pub guild_id: GuildId, pub emojis: Vec<Emoji> = [] }
```

All emojis of a server.

<h2 id="guildstickers">GuildStickers</h2>

```rust
pub struct GuildStickers { pub guild_id: GuildId, pub stickers: Vec<Sticker> = [] }
```

All stickers of a server.

<h2 id="guildsounds">GuildSounds</h2>

```rust
pub struct GuildSounds { pub guild_id: GuildId, pub soundboard_sounds: Vec<Sound> = [] }
```

All sounds of a server.

<h2 id="sounddelete">SoundDelete</h2>

```rust
pub struct SoundDelete { pub sound_id: SoundId, pub guild_id: GuildId }
```

Which sound was deleted.

<h2 id="onlyguild">OnlyGuild</h2>

```rust
pub struct OnlyGuild { pub guild_id: GuildId }
```

A server's id.

<h2 id="channelpins">ChannelPins</h2>

```rust
pub struct ChannelPins {
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
    /// ISO 8601. `.None` if nothing is pinned.
    pub last_pin_timestamp: Option<str> = .None,
}
```

When something was last pinned in a channel.

<h2 id="webhooksupdate">WebhooksUpdate</h2>

```rust
pub struct WebhooksUpdate { pub guild_id: GuildId, pub channel_id: ChannelId }
```

The channel whose webhooks changed.

<h2 id="gatewayratelimit">GatewayRateLimit</h2>

```rust
pub struct GatewayRateLimit {
    /// 8 for member requests.
    pub opcode: u64,
    /// Seconds.
    pub retry_after: f64 = 0.0,
    pub meta: GatewayRateLimitMeta = GatewayRateLimitMeta {},
}
```

The bot asked for something too often.

<h2 id="gatewayratelimitmeta">GatewayRateLimitMeta</h2>

```rust
pub struct GatewayRateLimitMeta { pub guild_id: Option<GuildId> = .None, pub nonce: str = "" }
```

Which request was refused.

<h2 id="guildmemberschunk">GuildMembersChunk</h2>

```rust
pub struct GuildMembersChunk {
    pub guild_id: GuildId,
    pub members: Vec<Member> = [],
    pub chunk_index: u64 = 0,
    pub chunk_count: u64 = 1,
    pub nonce: str = "",
    /// Ids that were asked for and aren't members.
    pub not_found: Vec<Snowflake> = [],
    pub presences: Vec<PresenceUpdate> = [],
}
```

Some of the members that were asked for with `request_guild_members`.

<h2 id="typingstart">TypingStart</h2>

```rust
pub struct TypingStart {
    pub channel_id: ChannelId,
    pub user_id: UserId,
    pub guild_id: Option<GuildId> = .None,
    /// In seconds since 1970.
    pub timestamp: u64 = 0,
    /// Only in servers.
    pub member: Option<Member> = .None,
}
```

Someone started typing.

<h2 id="guild">Guild</h2>

```rust
pub struct Guild {
    pub id: GuildId,
    /// Empty while the server is unavailable.
    pub name: str = "",
    pub owner_id: UserId = UserId.new(0),
    pub icon: Option<str> = .None,
    pub description: Option<str> = .None,
    pub roles: Vec<Role> = [],
    pub emojis: Vec<Emoji> = [],
    pub features: Vec<str> = [],
    pub preferred_locale: str = "en-US",
    pub stickers: Vec<Sticker> = [],
    pub banner: Option<str> = .None,
    /// How much new members must have proved, from 0 to 4.
    pub verification_level: u64 = 0,
    pub nsfw_level: u64 = 0,
    /// The boost level, from 0 to 3.
    pub premium_tier: u64 = 0,
    pub premium_subscription_count: Option<u64> = .None,
    pub afk_channel_id: Option<ChannelId> = .None,
    /// Where welcome messages go.
    pub system_channel_id: Option<ChannelId> = .None,
    pub rules_channel_id: Option<ChannelId> = .None,
    pub public_updates_channel_id: Option<ChannelId> = .None,
    pub vanity_url_code: Option<str> = .None,
    /// Only from `get_guild`.
    pub approximate_member_count: Option<u64> = .None,
    pub approximate_presence_count: Option<u64> = .None,
    pub member_count: Option<u64> = .None,
    /// True while Discord has an outage that affects this server.
    pub unavailable: bool = false,
    /// The picture behind an invite.
    pub splash: Option<str> = .None,
    pub discovery_splash: Option<str> = .None,
    /// Seconds until quiet members move to the AFK channel.
    pub afk_timeout: u64 = 0,
    /// 0 for all messages, 1 for mentions only.
    pub default_message_notifications: u64 = 0,
    /// 0 for nobody, 1 for members without roles, 2 for everyone.
    pub explicit_content_filter: u64 = 0,
    /// 1 if moderators need two-factor authentication.
    pub mfa_level: u64 = 0,
    /// Set if a bot made the server.
    pub application_id: Option<ApplicationId> = .None,
    /// Which system messages are off, as bits.
    pub system_channel_flags: u64 = 0,
    pub safety_alerts_channel_id: Option<ChannelId> = .None,
    pub widget_enabled: bool = false,
    pub widget_channel_id: Option<ChannelId> = .None,
    pub max_members: Option<u64> = .None,
    pub max_presences: Option<u64> = .None,
    pub max_video_channel_users: Option<u64> = .None,
    pub max_stage_video_channel_users: Option<u64> = .None,
    pub premium_progress_bar_enabled: bool = false,
    /// Only in invites.
    pub welcome_screen: Option<WelcomeScreen> = .None,
    /// What was stopped against a raid.
    pub incidents_data: Option<IncidentActions> = .None,
    /// Whether it is the user's own server. Only from `get_current_user_guilds`.
    pub owner: Option<bool> = .None,
    /// What the user may do there. Only from `get_current_user_guilds`.
    pub permissions: Option<Permissions> = .None,
}
```

A server.

<h3 id="guild-icon-url">Guild.icon_url</h3>

```rust
pub fn Guild.icon_url(g: Guild) -> Option<str>
```

Where the image of the server's icon is.

<h3 id="guild-banner-url">Guild.banner_url</h3>

```rust
pub fn Guild.banner_url(g: Guild) -> Option<str>
```

The address of the server's banner, if it has one.

<h3 id="guild-splash-url">Guild.splash_url</h3>

```rust
pub fn Guild.splash_url(g: Guild) -> Option<str>
```

The address of the picture behind an invite.

<h2 id="role">Role</h2>

```rust
pub struct Role {
    pub id: RoleId,
    pub name: str = "",
    pub permissions: Permissions = Permissions {},
    pub position: i64 = 0,
    pub color: u64 = 0,
    pub colors: Option<RoleColors> = .None,
    pub icon: Option<str> = .None,
    pub unicode_emoji: Option<str> = .None,
    pub flags: u64 = 0,
    /// True if its members are listed separately.
    pub hoist: bool = false,
    /// True if it belongs to a bot or another integration.
    pub managed: bool = false,
    pub mentionable: bool = false,
    /// What a managed role belongs to.
    pub tags: RoleTags = RoleTags {},
}
```

A role in a server.

<h3 id="role-mention">Role.mention</h3>

```rust
pub fn Role.mention(r: Role) -> str
```

Text that pings the role.

<h3 id="role-icon-url">Role.icon_url</h3>

```rust
pub fn Role.icon_url(r: Role) -> Option<str>
```

The address of the role's icon, if it has one.

<h2 id="roletags">RoleTags</h2>

```rust
pub struct RoleTags {
    pub bot_id: Option<UserId> = .None,
    pub integration_id: Option<IntegrationId> = .None,
    /// True for the role of those who boost the server.
    pub premium_subscriber: bool = false,
    pub subscription_listing_id: Option<SkuId> = .None,
    pub available_for_purchase: bool = false,
    /// True for a linked role.
    pub guild_connections: bool = false,
}
```

What a role belongs to.

<h2 id="emoji">Emoji</h2>

```rust
pub struct Emoji {
    /// Missing for Unicode emojis.
    pub id: Option<EmojiId> = .None,
    /// The character itself for Unicode emojis. Missing if a custom one was deleted.
    pub name: Option<str> = .None,
    pub animated: Option<bool> = .None,
    /// Who may use it. Empty for everyone.
    pub roles: Vec<RoleId> = [],
    /// Who uploaded it.
    pub user: Option<User> = .None,
    pub managed: Option<bool> = .None,
    /// False if the server has lost the boosts it needs.
    pub available: Option<bool> = .None,
}
```

An emoji: a Unicode one, or a server's own.

<h3 id="emoji-unicode">Emoji.unicode</h3>

```rust
pub fn Emoji.unicode(character: str) -> Emoji
```

A Unicode emoji, such as `Emoji.unicode("👍")`.

<h3 id="emoji-custom">Emoji.custom</h3>

```rust
pub fn Emoji.custom(name: str, id: EmojiId) -> Emoji
```

A server's own emoji.

<h3 id="emoji-mention">Emoji.mention</h3>

```rust
pub fn Emoji.mention(e: Emoji) -> str
```

How the emoji is written in a message.

<h3 id="emoji-reaction-key">Emoji.reaction_key</h3>

```rust
pub fn Emoji.reaction_key(e: Emoji) -> str
```

How the emoji is written in a URL, before encoding.

<h3 id="emoji-url">Emoji.url</h3>

```rust
pub fn Emoji.url(e: Emoji) -> Option<str>
```

Where the emoji's image is. `.None` for Unicode emojis.

<h2 id="rolecolors">RoleColors</h2>

```rust
pub struct RoleColors {
    pub primary_color: u64 = 0,
    pub secondary_color: Option<u64> = .None,
    pub tertiary_color: Option<u64> = .None,
}
```

One color, or two for a gradient.

<h2 id="roleoptions">RoleOptions</h2>

```rust
pub struct RoleOptions {
    pub name: Option<str> = .None,
    pub permissions: Option<Permissions> = .None,
    pub colors: Option<RoleColors> = .None,
    /// Lists the members separately.
    pub hoist: Option<bool> = .None,
    /// From data_uri.
    pub icon: Option<Option<str>> = .None,
    pub unicode_emoji: Option<Option<str>> = .None,
    pub mentionable: Option<bool> = .None,
}
```

A role to make, or changes to one. `.None` leaves a part as it is.

<h2 id="guildedit">GuildEdit</h2>

```rust
pub struct GuildEdit {
    pub name: Option<str> = .None,
    pub description: Option<Option<str>> = .None,
    /// From data_uri.
    pub icon: Option<Option<str>> = .None,
    pub banner: Option<Option<str>> = .None,
    pub splash: Option<Option<str>> = .None,
    pub verification_level: Option<u64> = .None,
    /// 0 for all messages, 1 for mentions only.
    pub default_message_notifications: Option<u64> = .None,
    /// 0 for nobody, 1 for members without roles, 2 for everyone.
    pub explicit_content_filter: Option<u64> = .None,
    pub afk_channel_id: Option<Option<ChannelId>> = .None,
    /// Seconds.
    pub afk_timeout: Option<u64> = .None,
    pub system_channel_id: Option<Option<ChannelId>> = .None,
    pub system_channel_flags: Option<u64> = .None,
    pub rules_channel_id: Option<Option<ChannelId>> = .None,
    pub public_updates_channel_id: Option<Option<ChannelId>> = .None,
    pub safety_alerts_channel_id: Option<Option<ChannelId>> = .None,
    pub preferred_locale: Option<str> = .None,
    /// All that should be on.
    pub features: Option<Vec<str>> = .None,
    pub premium_progress_bar_enabled: Option<bool> = .None,
    pub discovery_splash: Option<Option<str>> = .None,
}
```

Changes to a server. `.None` leaves a part as it is, and `.Some(.None)` removes it.

<h2 id="channelposition">ChannelPosition</h2>

```rust
pub struct ChannelPosition {
    pub id: ChannelId,
    pub position: u64,
    /// Takes over the permissions of a new category.
    pub lock_permissions: Option<bool> = .None,
    pub parent_id: Option<ChannelId> = .None,
}
```

A new place in the list, for a channel or a role.

<h2 id="roleposition">RolePosition</h2>

```rust
pub struct RolePosition { pub id: RoleId, pub position: u64 }
```

A new place for a role.

<h2 id="ban">Ban</h2>

```rust
pub struct Ban { pub reason: Option<str> = .None, pub user: User }
```

A banned user, and why.

<h2 id="bulkban">BulkBan</h2>

```rust
pub struct BulkBan { pub banned_users: Vec<UserId> = [], pub failed_users: Vec<UserId> = [] }
```

Which users of a list were banned.

<h2 id="guildpreview">GuildPreview</h2>

```rust
pub struct GuildPreview {
    pub id: GuildId,
    pub name: str = "",
    pub icon: Option<str> = .None,
    pub description: Option<str> = .None,
    pub emojis: Vec<Emoji> = [],
    pub stickers: Vec<Sticker> = [],
    pub features: Vec<str> = [],
    pub approximate_member_count: u64 = 0,
    pub approximate_presence_count: u64 = 0,
    pub splash: Option<str> = .None,
    pub discovery_splash: Option<str> = .None,
}
```

A server as everyone can see it, if it can be discovered.

<h2 id="integration">Integration</h2>

```rust
pub struct Integration {
    pub id: IntegrationId,
    /// Only in events.
    pub guild_id: Option<GuildId> = .None,
    pub name: str = "",
    /// `twitch`, `youtube`, `discord` or `guild_subscription`.
    pub kind: str = "",
    pub enabled: bool = false,
    pub role_id: Option<RoleId> = .None,
    pub user: Option<User> = .None,
    pub account: IntegrationAccount = IntegrationAccount {},
    pub scopes: Vec<str> = [],
    /// The app, if `kind` is `discord`.
    pub application: Option<Application> = .None,
    /// Only for Twitch and YouTube, like the rest.
    pub syncing: bool = false,
    pub enable_emoticons: bool = false,
    /// For those who stop subscribing: 0 removes the role, 1 kicks them.
    pub expire_behavior: Option<u64> = .None,
    /// Days until then.
    pub expire_grace_period: Option<u64> = .None,
    /// ISO 8601.
    pub synced_at: Option<str> = .None,
    pub subscriber_count: Option<u64> = .None,
    pub revoked: bool = false,
}
```

An app, or a Twitch or YouTube account, that is connected to a server.

<h2 id="integrationaccount">IntegrationAccount</h2>

```rust
pub struct IntegrationAccount { pub id: str = "", pub name: str = "" }
```

The account behind an integration.

<h2 id="integrationdelete">IntegrationDelete</h2>

```rust
pub struct IntegrationDelete { pub id: IntegrationId, pub guild_id: GuildId, pub application_id: Option<ApplicationId> = .None }
```

Which integration was removed.

<h2 id="welcomescreen">WelcomeScreen</h2>

```rust
pub struct WelcomeScreen {
    pub description: Option<str> = .None,
    /// Up to five.
    pub welcome_channels: Vec<WelcomeChannel> = [],
}
```

What new members see first.

<h2 id="welcomechannel">WelcomeChannel</h2>

```rust
pub struct WelcomeChannel {
    pub channel_id: ChannelId,
    pub description: str = "",
    pub emoji_id: Option<EmojiId> = .None,
    pub emoji_name: Option<str> = .None,
}
```

A channel on the welcome screen.

<h2 id="welcomescreenedit">WelcomeScreenEdit</h2>

```rust
pub struct WelcomeScreenEdit {
    pub enabled: Option<bool> = .None,
    pub description: Option<str> = .None,
    pub welcome_channels: Option<Vec<WelcomeChannel>> = .None,
}
```

Changes to the welcome screen. `.None` leaves a part as it is.

<h2 id="onboarding">Onboarding</h2>

```rust
pub struct Onboarding {
    pub guild_id: Option<GuildId> = .None,
    pub prompts: Vec<OnboardingPrompt> = [],
    pub default_channel_ids: Vec<ChannelId> = [],
    pub enabled: bool = false,
    /// 0 counts only the default channels towards Discord's minimum, 1 counts the questions too.
    pub mode: u64 = 0,
}
```

The questions that new members answer to get roles and channels.

<h3 id="onboarding-to-body">Onboarding.to_body</h3>

```rust
pub fn Onboarding.to_body(o: Onboarding) -> str
```

The settings as Discord takes them. It sends emojis as objects, but wants them in three fields.

<h2 id="onboardingprompt">OnboardingPrompt</h2>

```rust
pub struct OnboardingPrompt {
    pub id: Snowflake,
    /// 0 for buttons, 1 for a menu.
    pub kind: u64 = 0,
    pub title: str,
    pub options: Vec<OnboardingOption> = [],
    pub single_select: bool = false,
    pub required: bool = false,
    pub in_onboarding: bool = true,
}
```

A question for new members.

<h2 id="onboardingoption">OnboardingOption</h2>

```rust
pub struct OnboardingOption {
    pub id: Snowflake,
    pub title: str,
    pub description: Option<str> = .None,
    pub channel_ids: Vec<ChannelId> = [],
    pub role_ids: Vec<RoleId> = [],
    pub emoji: Option<Emoji> = .None,
}
```

An answer to an [`OnboardingPrompt`](#onboardingprompt).

<h2 id="widgetsettings">WidgetSettings</h2>

```rust
pub struct WidgetSettings { pub enabled: bool, pub channel_id: Option<ChannelId> = .None }
```

Whether the server has a widget, and for which channel.

<h2 id="widget">Widget</h2>

```rust
pub struct Widget {
    pub id: GuildId,
    pub name: str = "",
    pub instant_invite: Option<str> = .None,
    pub presence_count: u64 = 0,
    /// Voice channels that everyone can see.
    pub channels: Vec<WidgetChannel> = [],
    /// Up to 100 who are online.
    pub members: Vec<WidgetMember> = [],
}
```

What a server shows on other sites.

<h2 id="widgetchannel">WidgetChannel</h2>

```rust
pub struct WidgetChannel { pub id: ChannelId, pub name: str = "", pub position: i64 = 0 }
```

A voice channel in a widget.

<h2 id="widgetmember">WidgetMember</h2>

```rust
pub struct WidgetMember { pub id: str, pub username: str = "", pub status: str = "", pub avatar_url: str = "" }
```

Discord doesn't say who it is: the `id` is only a number in this list.

<h2 id="incidentactions">IncidentActions</h2>

```rust
pub struct IncidentActions {
    /// ISO 8601, at most 24 hours ahead. `.None` allows them again.
    pub invites_disabled_until: Option<str> = .None,
    pub dms_disabled_until: Option<str> = .None,
    /// Set by Discord, like the next one.
    pub dm_spam_detected_at: Option<str> = .None,
    pub raid_detected_at: Option<str> = .None,
}
```

Stops invites or direct messages during a raid.

<h2 id="guildtemplate">GuildTemplate</h2>

```rust
pub struct GuildTemplate {
    pub code: str,
    pub name: str = "",
    pub description: Option<str> = .None,
    pub usage_count: u64 = 0,
    pub creator: Option<User> = .None,
    /// ISO 8601.
    pub created_at: str = "",
    pub updated_at: str = "",
    pub source_guild_id: GuildId,
    /// True if the server has changed since.
    pub is_dirty: Option<bool> = .None,
    pub creator_id: Option<UserId> = .None,
    /// The server as it was, as JSON.
    pub serialized_source_guild: str = "null",
}
```

A copy of a server's channels, roles and settings.

<h2 id="guildjoinrequest">GuildJoinRequest</h2>

```rust
pub struct GuildJoinRequest {
    pub id: Snowflake,
    pub guild_id: GuildId,
    pub user_id: UserId,
    pub user: Option<User> = .None,
    pub created_at: str,
    pub application_status: str,
    pub reviewed_at: Option<str> = .None,
    pub rejection_reason: Option<str> = .None,
    pub actioned_by_user: Option<User> = .None,
    pub form_responses: str = "null",
}
```

An application to join a guild.

<h2 id="guildjoinrequests">GuildJoinRequests</h2>

```rust
pub struct GuildJoinRequests {
    pub total: u64 = 0,
    pub guild_join_requests: Vec<GuildJoinRequest> = [],
}
```

One part of the list of requests to join.

<h2 id="snowflake">Snowflake</h2>

```rust
pub struct Snowflake {}  // private fields
```

The id of anything on Discord. Most things have a type of their own for it, such as [`UserId`](#userid),
so that ids of different things can't be mixed up.

A snowflake holds the time it was made, and sorts by it.

<h3 id="snowflake-new">Snowflake.new</h3>

```rust
pub fn Snowflake.new(raw: u64) -> Snowflake
```

Makes an id from its number.

<h3 id="snowflake-from-str">Snowflake.from_str</h3>

```rust
pub fn Snowflake.from_str(text: str) -> Snowflake fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="snowflake-get">Snowflake.get</h3>

```rust
pub fn Snowflake.get(id: Snowflake) -> u64
```

The id as a number.

<h3 id="snowflake-created-at">Snowflake.created_at</h3>

```rust
pub fn Snowflake.created_at(id: Snowflake) -> std.time.Timestamp
```

When the thing was made.

<h2 id="applicationid">ApplicationId</h2>

```rust
pub struct ApplicationId {}  // private fields
```

The id of an app, and of its bot in most cases.

<h3 id="applicationid-new">ApplicationId.new</h3>

```rust
pub fn ApplicationId.new(raw: u64) -> ApplicationId
```

Makes the id from its number.

<h3 id="applicationid-from-str">ApplicationId.from_str</h3>

```rust
pub fn ApplicationId.from_str(text: str) -> ApplicationId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="applicationid-get">ApplicationId.get</h3>

```rust
pub fn ApplicationId.get(x: ApplicationId) -> u64
```

The id as a number.

<h3 id="applicationid-created-at">ApplicationId.created_at</h3>

```rust
pub fn ApplicationId.created_at(x: ApplicationId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="attachmentid">AttachmentId</h2>

```rust
pub struct AttachmentId {}  // private fields
```

The id of a file in a message.

<h3 id="attachmentid-new">AttachmentId.new</h3>

```rust
pub fn AttachmentId.new(raw: u64) -> AttachmentId
```

Makes the id from its number.

<h3 id="attachmentid-from-str">AttachmentId.from_str</h3>

```rust
pub fn AttachmentId.from_str(text: str) -> AttachmentId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="attachmentid-get">AttachmentId.get</h3>

```rust
pub fn AttachmentId.get(x: AttachmentId) -> u64
```

The id as a number.

<h3 id="attachmentid-created-at">AttachmentId.created_at</h3>

```rust
pub fn AttachmentId.created_at(x: AttachmentId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="auditlogentryid">AuditLogEntryId</h2>

```rust
pub struct AuditLogEntryId {}  // private fields
```

The id of an entry in an audit log.

<h3 id="auditlogentryid-new">AuditLogEntryId.new</h3>

```rust
pub fn AuditLogEntryId.new(raw: u64) -> AuditLogEntryId
```

Makes the id from its number.

<h3 id="auditlogentryid-from-str">AuditLogEntryId.from_str</h3>

```rust
pub fn AuditLogEntryId.from_str(text: str) -> AuditLogEntryId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="auditlogentryid-get">AuditLogEntryId.get</h3>

```rust
pub fn AuditLogEntryId.get(x: AuditLogEntryId) -> u64
```

The id as a number.

<h3 id="auditlogentryid-created-at">AuditLogEntryId.created_at</h3>

```rust
pub fn AuditLogEntryId.created_at(x: AuditLogEntryId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="automoderationruleid">AutoModerationRuleId</h2>

```rust
pub struct AutoModerationRuleId {}  // private fields
```

The id of an auto moderation rule.

<h3 id="automoderationruleid-new">AutoModerationRuleId.new</h3>

```rust
pub fn AutoModerationRuleId.new(raw: u64) -> AutoModerationRuleId
```

Makes the id from its number.

<h3 id="automoderationruleid-from-str">AutoModerationRuleId.from_str</h3>

```rust
pub fn AutoModerationRuleId.from_str(text: str) -> AutoModerationRuleId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="automoderationruleid-get">AutoModerationRuleId.get</h3>

```rust
pub fn AutoModerationRuleId.get(x: AutoModerationRuleId) -> u64
```

The id as a number.

<h3 id="automoderationruleid-created-at">AutoModerationRuleId.created_at</h3>

```rust
pub fn AutoModerationRuleId.created_at(x: AutoModerationRuleId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="channelid">ChannelId</h2>

```rust
pub struct ChannelId {}  // private fields
```

The id of a channel, thread or direct message.

<h3 id="channelid-new">ChannelId.new</h3>

```rust
pub fn ChannelId.new(raw: u64) -> ChannelId
```

Makes the id from its number.

<h3 id="channelid-from-str">ChannelId.from_str</h3>

```rust
pub fn ChannelId.from_str(text: str) -> ChannelId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="channelid-get">ChannelId.get</h3>

```rust
pub fn ChannelId.get(x: ChannelId) -> u64
```

The id as a number.

<h3 id="channelid-created-at">ChannelId.created_at</h3>

```rust
pub fn ChannelId.created_at(x: ChannelId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="commandid">CommandId</h2>

```rust
pub struct CommandId {}  // private fields
```

The id of a registered command.

<h3 id="commandid-new">CommandId.new</h3>

```rust
pub fn CommandId.new(raw: u64) -> CommandId
```

Makes the id from its number.

<h3 id="commandid-from-str">CommandId.from_str</h3>

```rust
pub fn CommandId.from_str(text: str) -> CommandId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="commandid-get">CommandId.get</h3>

```rust
pub fn CommandId.get(x: CommandId) -> u64
```

The id as a number.

<h3 id="commandid-created-at">CommandId.created_at</h3>

```rust
pub fn CommandId.created_at(x: CommandId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="emojiid">EmojiId</h2>

```rust
pub struct EmojiId {}  // private fields
```

The id of a server's own emoji.

<h3 id="emojiid-new">EmojiId.new</h3>

```rust
pub fn EmojiId.new(raw: u64) -> EmojiId
```

Makes the id from its number.

<h3 id="emojiid-from-str">EmojiId.from_str</h3>

```rust
pub fn EmojiId.from_str(text: str) -> EmojiId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="emojiid-get">EmojiId.get</h3>

```rust
pub fn EmojiId.get(x: EmojiId) -> u64
```

The id as a number.

<h3 id="emojiid-created-at">EmojiId.created_at</h3>

```rust
pub fn EmojiId.created_at(x: EmojiId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="entitlementid">EntitlementId</h2>

```rust
pub struct EntitlementId {}  // private fields
```

The id of an entitlement.

<h3 id="entitlementid-new">EntitlementId.new</h3>

```rust
pub fn EntitlementId.new(raw: u64) -> EntitlementId
```

Makes the id from its number.

<h3 id="entitlementid-from-str">EntitlementId.from_str</h3>

```rust
pub fn EntitlementId.from_str(text: str) -> EntitlementId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="entitlementid-get">EntitlementId.get</h3>

```rust
pub fn EntitlementId.get(x: EntitlementId) -> u64
```

The id as a number.

<h3 id="entitlementid-created-at">EntitlementId.created_at</h3>

```rust
pub fn EntitlementId.created_at(x: EntitlementId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="forumtagid">ForumTagId</h2>

```rust
pub struct ForumTagId {}  // private fields
```

The id of a tag of a forum.

<h3 id="forumtagid-new">ForumTagId.new</h3>

```rust
pub fn ForumTagId.new(raw: u64) -> ForumTagId
```

Makes the id from its number.

<h3 id="forumtagid-from-str">ForumTagId.from_str</h3>

```rust
pub fn ForumTagId.from_str(text: str) -> ForumTagId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="forumtagid-get">ForumTagId.get</h3>

```rust
pub fn ForumTagId.get(x: ForumTagId) -> u64
```

The id as a number.

<h3 id="forumtagid-created-at">ForumTagId.created_at</h3>

```rust
pub fn ForumTagId.created_at(x: ForumTagId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="guildid">GuildId</h2>

```rust
pub struct GuildId {}  // private fields
```

The id of a server.

<h3 id="guildid-new">GuildId.new</h3>

```rust
pub fn GuildId.new(raw: u64) -> GuildId
```

Makes the id from its number.

<h3 id="guildid-from-str">GuildId.from_str</h3>

```rust
pub fn GuildId.from_str(text: str) -> GuildId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="guildid-get">GuildId.get</h3>

```rust
pub fn GuildId.get(x: GuildId) -> u64
```

The id as a number.

<h3 id="guildid-created-at">GuildId.created_at</h3>

```rust
pub fn GuildId.created_at(x: GuildId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="integrationid">IntegrationId</h2>

```rust
pub struct IntegrationId {}  // private fields
```

The id of an integration.

<h3 id="integrationid-new">IntegrationId.new</h3>

```rust
pub fn IntegrationId.new(raw: u64) -> IntegrationId
```

Makes the id from its number.

<h3 id="integrationid-from-str">IntegrationId.from_str</h3>

```rust
pub fn IntegrationId.from_str(text: str) -> IntegrationId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="integrationid-get">IntegrationId.get</h3>

```rust
pub fn IntegrationId.get(x: IntegrationId) -> u64
```

The id as a number.

<h3 id="integrationid-created-at">IntegrationId.created_at</h3>

```rust
pub fn IntegrationId.created_at(x: IntegrationId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="interactionid">InteractionId</h2>

```rust
pub struct InteractionId {}  // private fields
```

The id of an interaction.

<h3 id="interactionid-new">InteractionId.new</h3>

```rust
pub fn InteractionId.new(raw: u64) -> InteractionId
```

Makes the id from its number.

<h3 id="interactionid-from-str">InteractionId.from_str</h3>

```rust
pub fn InteractionId.from_str(text: str) -> InteractionId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="interactionid-get">InteractionId.get</h3>

```rust
pub fn InteractionId.get(x: InteractionId) -> u64
```

The id as a number.

<h3 id="interactionid-created-at">InteractionId.created_at</h3>

```rust
pub fn InteractionId.created_at(x: InteractionId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="messageid">MessageId</h2>

```rust
pub struct MessageId {}  // private fields
```

The id of a message.

<h3 id="messageid-new">MessageId.new</h3>

```rust
pub fn MessageId.new(raw: u64) -> MessageId
```

Makes the id from its number.

<h3 id="messageid-from-str">MessageId.from_str</h3>

```rust
pub fn MessageId.from_str(text: str) -> MessageId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="messageid-get">MessageId.get</h3>

```rust
pub fn MessageId.get(x: MessageId) -> u64
```

The id as a number.

<h3 id="messageid-created-at">MessageId.created_at</h3>

```rust
pub fn MessageId.created_at(x: MessageId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="roleid">RoleId</h2>

```rust
pub struct RoleId {}  // private fields
```

The id of a role.

<h3 id="roleid-new">RoleId.new</h3>

```rust
pub fn RoleId.new(raw: u64) -> RoleId
```

Makes the id from its number.

<h3 id="roleid-from-str">RoleId.from_str</h3>

```rust
pub fn RoleId.from_str(text: str) -> RoleId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="roleid-get">RoleId.get</h3>

```rust
pub fn RoleId.get(x: RoleId) -> u64
```

The id as a number.

<h3 id="roleid-created-at">RoleId.created_at</h3>

```rust
pub fn RoleId.created_at(x: RoleId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="scheduledeventid">ScheduledEventId</h2>

```rust
pub struct ScheduledEventId {}  // private fields
```

The id of a scheduled event.

<h3 id="scheduledeventid-new">ScheduledEventId.new</h3>

```rust
pub fn ScheduledEventId.new(raw: u64) -> ScheduledEventId
```

Makes the id from its number.

<h3 id="scheduledeventid-from-str">ScheduledEventId.from_str</h3>

```rust
pub fn ScheduledEventId.from_str(text: str) -> ScheduledEventId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="scheduledeventid-get">ScheduledEventId.get</h3>

```rust
pub fn ScheduledEventId.get(x: ScheduledEventId) -> u64
```

The id as a number.

<h3 id="scheduledeventid-created-at">ScheduledEventId.created_at</h3>

```rust
pub fn ScheduledEventId.created_at(x: ScheduledEventId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="skuid">SkuId</h2>

```rust
pub struct SkuId {}  // private fields
```

The id of something an app sells.

<h3 id="skuid-new">SkuId.new</h3>

```rust
pub fn SkuId.new(raw: u64) -> SkuId
```

Makes the id from its number.

<h3 id="skuid-from-str">SkuId.from_str</h3>

```rust
pub fn SkuId.from_str(text: str) -> SkuId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="skuid-get">SkuId.get</h3>

```rust
pub fn SkuId.get(x: SkuId) -> u64
```

The id as a number.

<h3 id="skuid-created-at">SkuId.created_at</h3>

```rust
pub fn SkuId.created_at(x: SkuId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="soundid">SoundId</h2>

```rust
pub struct SoundId {}  // private fields
```

The id of a soundboard sound.

<h3 id="soundid-new">SoundId.new</h3>

```rust
pub fn SoundId.new(raw: u64) -> SoundId
```

Makes the id from its number.

<h3 id="soundid-from-str">SoundId.from_str</h3>

```rust
pub fn SoundId.from_str(text: str) -> SoundId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="soundid-get">SoundId.get</h3>

```rust
pub fn SoundId.get(x: SoundId) -> u64
```

The id as a number.

<h3 id="soundid-created-at">SoundId.created_at</h3>

```rust
pub fn SoundId.created_at(x: SoundId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="stageinstanceid">StageInstanceId</h2>

```rust
pub struct StageInstanceId {}  // private fields
```

The id of a live stage.

<h3 id="stageinstanceid-new">StageInstanceId.new</h3>

```rust
pub fn StageInstanceId.new(raw: u64) -> StageInstanceId
```

Makes the id from its number.

<h3 id="stageinstanceid-from-str">StageInstanceId.from_str</h3>

```rust
pub fn StageInstanceId.from_str(text: str) -> StageInstanceId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="stageinstanceid-get">StageInstanceId.get</h3>

```rust
pub fn StageInstanceId.get(x: StageInstanceId) -> u64
```

The id as a number.

<h3 id="stageinstanceid-created-at">StageInstanceId.created_at</h3>

```rust
pub fn StageInstanceId.created_at(x: StageInstanceId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="stickerid">StickerId</h2>

```rust
pub struct StickerId {}  // private fields
```

The id of a sticker.

<h3 id="stickerid-new">StickerId.new</h3>

```rust
pub fn StickerId.new(raw: u64) -> StickerId
```

Makes the id from its number.

<h3 id="stickerid-from-str">StickerId.from_str</h3>

```rust
pub fn StickerId.from_str(text: str) -> StickerId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="stickerid-get">StickerId.get</h3>

```rust
pub fn StickerId.get(x: StickerId) -> u64
```

The id as a number.

<h3 id="stickerid-created-at">StickerId.created_at</h3>

```rust
pub fn StickerId.created_at(x: StickerId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="stickerpackid">StickerPackId</h2>

```rust
pub struct StickerPackId {}  // private fields
```

The id of a pack of stickers.

<h3 id="stickerpackid-new">StickerPackId.new</h3>

```rust
pub fn StickerPackId.new(raw: u64) -> StickerPackId
```

Makes the id from its number.

<h3 id="stickerpackid-from-str">StickerPackId.from_str</h3>

```rust
pub fn StickerPackId.from_str(text: str) -> StickerPackId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="stickerpackid-get">StickerPackId.get</h3>

```rust
pub fn StickerPackId.get(x: StickerPackId) -> u64
```

The id as a number.

<h3 id="stickerpackid-created-at">StickerPackId.created_at</h3>

```rust
pub fn StickerPackId.created_at(x: StickerPackId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="subscriptionid">SubscriptionId</h2>

```rust
pub struct SubscriptionId {}  // private fields
```

The id of a subscription.

<h3 id="subscriptionid-new">SubscriptionId.new</h3>

```rust
pub fn SubscriptionId.new(raw: u64) -> SubscriptionId
```

Makes the id from its number.

<h3 id="subscriptionid-from-str">SubscriptionId.from_str</h3>

```rust
pub fn SubscriptionId.from_str(text: str) -> SubscriptionId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="subscriptionid-get">SubscriptionId.get</h3>

```rust
pub fn SubscriptionId.get(x: SubscriptionId) -> u64
```

The id as a number.

<h3 id="subscriptionid-created-at">SubscriptionId.created_at</h3>

```rust
pub fn SubscriptionId.created_at(x: SubscriptionId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="userid">UserId</h2>

```rust
pub struct UserId {}  // private fields
```

The id of a user, bots included.

<h3 id="userid-new">UserId.new</h3>

```rust
pub fn UserId.new(raw: u64) -> UserId
```

Makes the id from its number.

<h3 id="userid-from-str">UserId.from_str</h3>

```rust
pub fn UserId.from_str(text: str) -> UserId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="userid-get">UserId.get</h3>

```rust
pub fn UserId.get(x: UserId) -> u64
```

The id as a number.

<h3 id="userid-created-at">UserId.created_at</h3>

```rust
pub fn UserId.created_at(x: UserId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="webhookid">WebhookId</h2>

```rust
pub struct WebhookId {}  // private fields
```

The id of a webhook.

<h3 id="webhookid-new">WebhookId.new</h3>

```rust
pub fn WebhookId.new(raw: u64) -> WebhookId
```

Makes the id from its number.

<h3 id="webhookid-from-str">WebhookId.from_str</h3>

```rust
pub fn WebhookId.from_str(text: str) -> WebhookId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="webhookid-get">WebhookId.get</h3>

```rust
pub fn WebhookId.get(x: WebhookId) -> u64
```

The id as a number.

<h3 id="webhookid-created-at">WebhookId.created_at</h3>

```rust
pub fn WebhookId.created_at(x: WebhookId) -> std.time.Timestamp
```

When the thing was made.

<h2 id="user-mention">user_mention</h2>

```rust
pub fn user_mention(id: UserId) -> str
```

Text that pings a user.

<h2 id="channel-mention">channel_mention</h2>

```rust
pub fn channel_mention(id: ChannelId) -> str
```

Text that links to a channel.

<h2 id="role-mention">role_mention</h2>

```rust
pub fn role_mention(id: RoleId) -> str
```

Text that pings a role.

<h2 id="command-mention">command_mention</h2>

```rust
pub fn command_mention(name: str, id: CommandId) -> str
```

Text that runs a slash command when clicked. `name` can include a subcommand, such as `role add`.

<h2 id="timestyle">TimeStyle</h2>

```rust
pub enum TimeStyle {
    /// 16:20
    ShortTime,
    /// 16:20:30
    LongTime,
    /// 20/04/2026
    ShortDate,
    /// 20 April 2026
    LongDate,
    /// 20 April 2026 16:20
    ShortDateTime,
    /// Monday, 20 April 2026 16:20
    LongDateTime,
    /// in 2 months
    Relative,
}
```

How [`time_mention`](#time-mention) shows a time.

<h2 id="time-mention">time_mention</h2>

```rust
pub fn time_mention(at: std.time.Timestamp, style: TimeStyle) -> str
```

Text that shows a time in each reader's own time zone and language.

<h2 id="escape-markdown">escape_markdown</h2>

```rust
pub fn escape_markdown(text: str) -> str
```

`text` with a backslash before everything that Discord would format, so that it shows as written.
Mentions still work: see `AllowedMentions` for who they ping.

<h2 id="data-uri">data_uri</h2>

```rust
pub fn data_uri(bytes: [u8]) -> str
```

A picture or sound as Discord's API takes it, for avatars, icons, emojis and soundboard sounds.
The kind is read from the first bytes: PNG, JPEG, GIF, WebP, MP3 or Ogg.

<h2 id="token">Token</h2>

```rust
pub struct Token {}  // private fields
```

Text that must not end up in a log, such as a webhook's token. It shows as `<redacted>`.

<h3 id="token-new">Token.new</h3>

```rust
pub fn Token.new(text: str) -> Token
```

Wraps a token, so that it isn't printed by accident.

<h3 id="token-expose">Token.expose</h3>

```rust
pub fn Token.expose(t: Token) -> view str from { t }
```

The token itself. Keep it out of logs.

<h3 id="token-is-plain">Token.is_plain</h3>

```rust
pub fn Token.is_plain(t: Token) -> bool
```

True if the token only has letters, digits, `_`, `-` and dots between them, as Discord's do.

<h2 id="intent">Intent</h2>

```rust
pub enum Intent {
    /// Servers, roles, channels and threads.
    Guilds,
    /// Members joining, leaving and changing. **Privileged:** turn it on in the Developer Portal.
    GuildMembers,
    /// Bans and audit log entries.
    GuildModeration,
    GuildExpressions, GuildIntegrations, GuildWebhooks, GuildInvites, GuildVoiceStates,
    /// Who is online. **Privileged:** turn it on in the Developer Portal.
    GuildPresences,
    /// Messages in servers.
    GuildMessages,
    GuildMessageReactions, GuildMessageTyping,
    DirectMessages, DirectMessageReactions, DirectMessageTyping,
    /// The text of messages. Without it, `content` is empty in most of them.
    /// **Privileged:** turn it on in the Developer Portal.
    MessageContent,
    GuildScheduledEvents, AutoModerationConfiguration, AutoModerationExecution, GuildMessagePolls, DirectMessagePolls,
}
```

A group of events. Ask only for the ones you use.

<h2 id="intent-bits">intent_bits</h2>

```rust
pub fn intent_bits(list: Vec<Intent>) -> u64
```

The intents as the number Discord takes.

<h2 id="interaction">Interaction</h2>

```rust
pub struct Interaction {
    pub id: InteractionId,
    pub application_id: ApplicationId,
    pub data: InteractionData,
    /// Missing in direct messages.
    pub guild_id: Option<GuildId>,
    pub channel_id: Option<ChannelId>,
    /// Who did it. A verification Ping has no actor and uses id 0.
    pub user: User,
    /// Their membership, with `permissions` for this channel. Missing in direct messages.
    pub member: Option<Member>,
    /// The message with the component.
    pub message: Option<Message>,
    /// What the bot may do in this channel.
    pub app_permissions: Permissions,
    /// The user's language, such as `en-US`.
    pub locale: str,
    /// The server's language.
    pub guild_locale: Option<str>,
    /// The channel with its name and type, and what the user may do in it.
    pub channel: Option<Channel>,
    /// 0 in a server, 1 in the direct messages with the bot, 2 in other direct messages.
    pub context: Option<u64>,
    /// For whom the app was installed: `0` is the server's id, or 0 in direct messages with the bot,
    /// and `1` is a user's id.
    pub authorizing_integration_owners: Map<str, str>,
    /// What the user or the server has bought from the app.
    pub entitlements: Vec<Entitlement>,
    /// How large an uploaded file can be here, in bytes.
    pub attachment_size_limit: u64,
    /// Whoever has it can answer in the bot's name, so it isn't shown in text.
    pub token: std.Redacted<str>,
}
```

Someone used one of the bot's commands, buttons, menus or modals.

Discord wants an answer within 3 seconds. After that, or after `defer_reply`, the token works
for 15 minutes.

<h3 id="interaction-from-json">Interaction.from_json</h3>

```rust
pub fn Interaction.from_json(json: [u8]) -> Interaction fails { std.json.Bad }
```

Reads an interaction as Discord sends it.

<h2 id="interactiondata">InteractionData</h2>

```rust
pub enum InteractionData {
    Ping,
    Command(CommandData),
    /// The user is typing. Answer with suggestions.
    Autocomplete(CommandData),
    Component(ComponentData),
    ModalSubmit(ModalData),
    /// One this version doesn't know, by its number.
    Other(u64),
}
```

What was used.

<h2 id="commanddata">CommandData</h2>

```rust
pub struct CommandData {
    pub id: CommandId,
    pub name: str,
    pub kind: CommandType = .ChatInput,
    /// Of the subcommand, if one was used.
    pub options: Vec<OptionData> = [],
    /// The subcommand's name.
    pub subcommand: Option<str> = .None,
    /// The name of the group the subcommand is in.
    pub subcommand_group: Option<str> = .None,
    /// The user or message a menu command was used on.
    pub target_id: Option<Snowflake> = .None,
    pub resolved: Resolved = Resolved {},
}
```

A command as someone used it.

<h3 id="commanddata-get">CommandData.get</h3>

```rust
pub fn CommandData.get(c: CommandData, name: str) -> Option<OptionValue>
```

The value of option `name`, if the user gave it.

<h3 id="commanddata-get-string">CommandData.get_string</h3>

```rust
pub fn CommandData.get_string(c: CommandData, name: str) -> Option<str>
```

The text of option `name`. `.None` if it is missing or isn't text. The other getters work the
same way.

<h3 id="commanddata-get-integer">CommandData.get_integer</h3>

```rust
pub fn CommandData.get_integer(c: CommandData, name: str) -> Option<i64>
```

The whole number of option `name`.

<h3 id="commanddata-get-number">CommandData.get_number</h3>

```rust
pub fn CommandData.get_number(c: CommandData, name: str) -> Option<f64>
```

The number of option `name`.

<h3 id="commanddata-get-boolean">CommandData.get_boolean</h3>

```rust
pub fn CommandData.get_boolean(c: CommandData, name: str) -> Option<bool>
```

Whether option `name` is true.

<h3 id="commanddata-get-user">CommandData.get_user</h3>

```rust
pub fn CommandData.get_user(c: CommandData, name: str) -> Option<User>
```

The user picked for option `name`, or picked as a mentionable.

<h3 id="commanddata-get-member">CommandData.get_member</h3>

```rust
pub fn CommandData.get_member(c: CommandData, name: str) -> Option<Member>
```

The membership of the user picked for option `name`.

<h3 id="commanddata-get-channel">CommandData.get_channel</h3>

```rust
pub fn CommandData.get_channel(c: CommandData, name: str) -> Option<Channel>
```

The channel picked for option `name`.

<h3 id="commanddata-get-role">CommandData.get_role</h3>

```rust
pub fn CommandData.get_role(c: CommandData, name: str) -> Option<Role>
```

The role picked for option `name`, or picked as a mentionable.

<h3 id="commanddata-get-attachment">CommandData.get_attachment</h3>

```rust
pub fn CommandData.get_attachment(c: CommandData, name: str) -> Option<Attachment>
```

The file uploaded for option `name`.

<h3 id="commanddata-focused">CommandData.focused</h3>

```rust
pub fn CommandData.focused(c: CommandData) -> Option<OptionData>
```

The option the user is typing, in an autocomplete interaction.

<h3 id="commanddata-target-user">CommandData.target_user</h3>

```rust
pub fn CommandData.target_user(c: CommandData) -> Option<User>
```

The user a menu command was used on.

<h3 id="commanddata-target-message">CommandData.target_message</h3>

```rust
pub fn CommandData.target_message(c: CommandData) -> Option<Message>
```

The message a menu command was used on.

<h2 id="optiondata">OptionData</h2>

```rust
pub struct OptionData {
    pub name: str,
    pub value: OptionValue,
    /// True for the option being typed, in InteractionData.Autocomplete.
    pub focused: bool = false,
}
```

An option with the value the user gave.

<h2 id="optionvalue">OptionValue</h2>

```rust
pub enum OptionValue {
    String(str), Integer(i64), Number(f64), Boolean(bool),
    User(UserId), Channel(ChannelId), Role(RoleId), Attachment(AttachmentId),
    /// A user or a role.
    Mentionable(Snowflake),
    /// One this version doesn't know, as JSON.
    Other(str),
}
```

What someone filled in.

<h2 id="resolved">Resolved</h2>

```rust
pub struct Resolved {
    pub users: Map<str, User> = Map.new(),
    pub members: Map<str, Member> = Map.new(),
    pub roles: Map<str, Role> = Map.new(),
    pub channels: Map<str, Channel> = Map.new(),
    pub messages: Map<str, Message> = Map.new(),
    pub attachments: Map<str, Attachment> = Map.new(),
}
```

Discord's details on the things that an interaction names, by id.

<h2 id="componentdata">ComponentData</h2>

```rust
pub struct ComponentData {
    pub custom_id: str = "",
    /// The options' values, or ids for menus of users, roles and channels.
    pub values: Vec<str> = [],
    pub resolved: Resolved = Resolved {},
}
```

A button that was clicked, or a menu with what was picked.

<h2 id="modaldata">ModalData</h2>

```rust
pub struct ModalData {
    pub custom_id: str,
    pub fields: Vec<ModalField>,
    pub resolved: Resolved = Resolved {},
}
```

A modal that was sent.

<h3 id="modaldata-get-text">ModalData.get_text</h3>

```rust
pub fn ModalData.get_text(m: ModalData, custom_id: str) -> Option<str>
```

The text typed into input `custom_id`.

<h3 id="modaldata-get-values">ModalData.get_values</h3>

```rust
pub fn ModalData.get_values(m: ModalData, custom_id: str) -> Vec<str>
```

What was picked in menu `custom_id`.

<h3 id="modaldata-get-files">ModalData.get_files</h3>

```rust
pub fn ModalData.get_files(m: ModalData, custom_id: str) -> Vec<Attachment>
```

The files uploaded with input `custom_id`.

<h2 id="modalfield">ModalField</h2>

```rust
pub struct ModalField {
    pub custom_id: str,
    /// The text of a text input, the value of a radio button, `true` or `false` for a checkbox, or the
    /// number of a color. Empty if nothing was given.
    pub value: str = "",
    /// What was picked in a menu or in checkboxes, or the ids of uploaded files.
    pub values: Vec<str> = [],
}
```

One input of a modal.

<h2 id="invite">Invite</h2>

```rust
pub struct Invite {
    pub code: str,
    pub guild: Option<Guild> = .None,
    pub channel: Option<Channel> = .None,
    pub inviter: Option<User> = .None,
    pub target_user: Option<User> = .None,
    /// Only if asked for.
    pub approximate_member_count: Option<u64> = .None,
    pub approximate_presence_count: Option<u64> = .None,
    /// ISO 8601. `.None` if it never ends.
    pub expires_at: Option<str> = .None,
    pub guild_scheduled_event: Option<ScheduledEvent> = .None,
    /// Given to whoever accepts.
    pub roles: Vec<Role> = [],
    /// How often it was used. Only in lists of a server's or channel's invites, like the rest.
    pub uses: Option<u64> = .None,
    /// 0 for no limit.
    pub max_uses: Option<u64> = .None,
    /// Seconds. 0 for no end.
    pub max_age: Option<u64> = .None,
    pub temporary: Option<bool> = .None,
    pub created_at: Option<str> = .None,
    /// 0 for a server, 1 for a group direct message, 2 for a friend.
    pub kind: u64 = 0,
    /// 1 for a stream of `target_user`, 2 for an activity.
    pub target_type: Option<u64> = .None,
    pub target_application: Option<Application> = .None,
    /// 1 for a guest invite.
    pub flags: u64 = 0,
}
```

An invite to a server.

<h3 id="invite-url">Invite.url</h3>

```rust
pub fn Invite.url(i: Invite) -> str
```

Opens the invite.

<h2 id="invitecreate">InviteCreate</h2>

```rust
pub struct InviteCreate {
    pub code: str,
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
    pub inviter: Option<User> = .None,
    pub max_age: u64 = 0,
    pub max_uses: u64 = 0,
    pub temporary: bool = false,
    pub created_at: str = "",
    pub expires_at: Option<str> = .None,
    pub target_user: Option<User> = .None,
    pub role_ids: Vec<RoleId> = [],
    /// 1 for a stream of `target_user`, 2 for an activity.
    pub target_type: Option<u64> = .None,
    pub target_application: Option<Application> = .None,
    pub uses: u64 = 0,
}
```

Someone made an invite.

<h2 id="invitedelete">InviteDelete</h2>

```rust
pub struct InviteDelete { pub code: str, pub channel_id: ChannelId, pub guild_id: Option<GuildId> = .None }
```

Which invite was deleted.

<h2 id="newinvite">NewInvite</h2>

```rust
pub struct NewInvite {
    /// Seconds, at most a week. 0 for no end.
    pub max_age: u64 = 86_400,
    /// At most 100. 0 for no limit.
    pub max_uses: u64 = 0,
    /// Kicks members when they go offline, unless they got a role.
    pub temporary: bool = false,
    /// Makes a new invite even if there is one like it.
    pub unique: bool = false,
    /// Given to whoever accepts.
    pub role_ids: Vec<RoleId> = [],
    /// If there are any, only these users can accept.
    pub target_user_ids: Vec<UserId> = [],
    /// In voice channels: 1 for the stream of `target_user_id`, 2 for the activity `target_application_id`.
    pub target_type: Option<u64> = .None,
    pub target_user_id: Option<UserId> = .None,
    pub target_application_id: Option<ApplicationId> = .None,
}
```

An invite to make.

<h2 id="message">Message</h2>

```rust
pub struct Message {
    pub id: MessageId,
    pub channel_id: ChannelId,
    /// Missing in direct messages, and in messages read over REST.
    pub guild_id: Option<GuildId> = .None,
    pub author: User,
    /// The author's membership. Only in Event.MessageCreate and Event.MessageUpdate.
    pub member: Option<Member> = .None,
    /// Empty without the Intent.MessageContent intent, except in direct messages, in messages
    /// that mention the bot, and in its own.
    pub content: str = "",
    /// ISO 8601.
    pub timestamp: str = "",
    pub edited_timestamp: Option<str> = .None,
    /// 0 for an ordinary message and 19 for a reply. Discord's documentation lists the others.
    pub kind: u64 = 0,
    pub mentions: Vec<User> = [],
    pub mention_roles: Vec<RoleId> = [],
    pub mention_everyone: bool = false,
    pub attachments: Vec<Attachment> = [],
    pub embeds: Vec<Embed> = [],
    pub components: Vec<Component> = [],
    pub reactions: Vec<Reaction> = [],
    pub pinned: bool = false,
    /// Set if a webhook wrote the message.
    pub webhook_id: Option<WebhookId> = .None,
    pub flags: u64 = 0,
    pub message_reference: Option<MessageReference> = .None,
    /// What a reply answers. Missing if it was deleted.
    pub referenced_message: Option<ReferencedMessage> = .None,
    /// What a forwarded message says.
    pub message_snapshots: Vec<MessageSnapshot> = [],
    pub sticker_items: Vec<StickerItem> = [],
    pub poll: Option<Poll> = .None,
    /// The thread that was started from this message.
    pub thread: Option<Channel> = .None,
    /// Set if the message answers an interaction, or an app's webhook sent it.
    pub application_id: Option<ApplicationId> = .None,
    /// The interaction this message answers.
    pub interaction_metadata: Option<InteractionMetadata> = .None,
    pub tts: bool = false,
    /// About where it is in its thread.
    pub position: Option<u64> = .None,
    /// Only in Event.MessageCreate.
    pub channel_type: Option<ChannelType> = .None,
    /// Only in messages from an announcement channel of another server.
    pub mention_channels: Vec<ChannelMention> = [],
    /// Details on what the message's menus have picked before.
    pub resolved: Option<Resolved> = .None,
    /// An invitation to join a game.
    pub activity: Option<MessageActivity> = .None,
    /// The game.
    pub application: Option<Application> = .None,
    pub call: Option<MessageCall> = .None,
    pub role_subscription_data: Option<RoleSubscriptionData> = .None,
    pub shared_client_theme: Option<ClientTheme> = .None,
    /// Who caused a system message, if it wasn't its author.
    pub actor: Option<User> = .None,
}
```

A message in a channel.

<h3 id="message-url">Message.url</h3>

```rust
pub fn Message.url(m: Message) -> str
```

Opens the message in Discord.

<h2 id="messagesnapshot">MessageSnapshot</h2>

```rust
pub struct MessageSnapshot { pub message: ForwardedMessage }
```

A message as it was when someone forwarded it.

<h2 id="forwardedmessage">ForwardedMessage</h2>

```rust
pub struct ForwardedMessage {
    pub content: str = "",
    /// ISO 8601.
    pub timestamp: str = "",
    pub attachments: Vec<Attachment> = [],
    pub embeds: Vec<Embed> = [],
    pub sticker_items: Vec<StickerItem> = [],
}
```

Discord doesn't say who wrote it.

<h2 id="interactionmetadata">InteractionMetadata</h2>

```rust
pub struct InteractionMetadata {
    pub id: InteractionId,
    pub user: User,
    /// As in Discord's documentation: 2 for a command, 3 for a component, 5 for a modal.
    pub kind: u64 = 0,
    /// See Interaction.
    pub authorizing_integration_owners: Map<str, str> = Map.new(),
    /// The first answer. Only in later ones.
    pub original_response_message_id: Option<MessageId> = .None,
    /// What a menu command was used on.
    pub target_user: Option<User> = .None,
    pub target_message_id: Option<MessageId> = .None,
    /// The message with the component.
    pub interacted_message_id: Option<MessageId> = .None,
    /// What opened the modal, as JSON.
    pub triggering_interaction_metadata: str = "null",
}
```

Who used which interaction to make the bot send a message.

<h2 id="channelmention">ChannelMention</h2>

```rust
pub struct ChannelMention {
    pub id: ChannelId,
    pub guild_id: GuildId,
    pub kind: ChannelType,
    pub name: str = "",
}
```

A channel of another server that a message names.

<h2 id="messageactivity">MessageActivity</h2>

```rust
pub struct MessageActivity {
    /// 1 join, 2 spectate, 3 listen, 5 ask to join.
    pub kind: u64 = 0,
    pub party_id: Option<str> = .None,
}
```

An invitation to join a game or a call.

<h2 id="messagecall">MessageCall</h2>

```rust
pub struct MessageCall {
    pub participants: Vec<UserId> = [],
    /// ISO 8601. `.None` while it goes on.
    pub ended_timestamp: Option<str> = .None,
}
```

A call in a direct message.

<h2 id="rolesubscriptiondata">RoleSubscriptionData</h2>

```rust
pub struct RoleSubscriptionData {
    pub role_subscription_listing_id: SkuId,
    pub tier_name: str = "",
    pub total_months_subscribed: u64 = 0,
    pub is_renewal: bool = false,
}
```

Someone subscribed to a role.

<h2 id="clienttheme">ClientTheme</h2>

```rust
pub struct ClientTheme {
    /// Up to five, such as `5865F2`.
    pub colors: Vec<str> = [],
    /// 0 to 360.
    pub gradient_angle: u64 = 0,
    /// How strong the colors are, 0 to 100.
    pub base_mix: u64 = 0,
    /// 1 dark, 2 light, 3 darker, 4 midnight.
    pub base_theme: Option<u64> = .None,
}
```

Colors for Discord's app that a message shares.

<h2 id="referencedmessage">ReferencedMessage</h2>

```rust
pub struct ReferencedMessage {
    pub id: MessageId,
    pub channel_id: ChannelId,
    pub author: User,
    pub content: str = "",
    pub attachments: Vec<Attachment> = [],
    pub embeds: Vec<Embed> = [],
}
```

The message that another one replies to.

<h2 id="messagereference">MessageReference</h2>

```rust
pub struct MessageReference {
    /// 1 if the message is forwarded.
    pub kind: Option<u64> = .None,
    pub message_id: Option<MessageId> = .None,
    pub channel_id: Option<ChannelId> = .None,
    pub guild_id: Option<GuildId> = .None,
    /// Set this to false to send the message even if the other one is gone.
    pub fail_if_not_exists: Option<bool> = .None,
}
```

The message that another one replies to or forwards.

<h2 id="attachment">Attachment</h2>

```rust
pub struct Attachment {
    pub id: AttachmentId,
    pub filename: str = "",
    pub description: Option<str> = .None,
    /// What the sender's app called it. It can be wrong.
    pub content_type: Option<str> = .None,
    /// In bytes.
    pub size: u64 = 0,
    /// Stops working after a while.
    pub url: str = "",
    /// Of a voice message.
    pub duration_secs: Option<f64> = .None,
    pub flags: u64 = 0,
    /// Of an image or a video.
    pub width: Option<u64> = .None,
    pub height: Option<u64> = .None,
    pub placeholder: Option<str> = .None,
    pub placeholder_version: Option<u64> = .None,
    pub title: Option<str> = .None,
    /// Discord's copy, which can be a little smaller.
    pub proxy_url: str = "",
    /// True if Discord deletes it after a while.
    pub ephemeral: bool = false,
    /// Of a voice message, in Base64.
    pub waveform: Option<str> = .None,
}
```

A file in a message.

<h2 id="reaction">Reaction</h2>

```rust
pub struct Reaction {
    pub count: u64 = 0,
    /// True if the bot reacted like this too.
    pub me: bool = false,
    pub emoji: Emoji,
    pub count_details: ReactionCounts = ReactionCounts {},
    /// True if the bot used a super reaction.
    pub me_burst: bool = false,
    pub burst_colors: Vec<str> = [],
}
```

How often an emoji was used on a message.

<h2 id="reactioncounts">ReactionCounts</h2>

```rust
pub struct ReactionCounts { pub burst: u64 = 0, pub normal: u64 = 0 }
```

How many reactions are super reactions, and how many aren't.

<h2 id="messageoptions">MessageOptions</h2>

```rust
pub struct MessageOptions {
    /// Up to 2000 characters.
    pub content: str = "",
    pub embeds: Vec<Embed> = [],
    pub components: Vec<Component> = [],
    pub files: Vec<File> = [],
    pub poll: Option<NewPoll> = .None,
    /// Up to three stickers of the server.
    pub sticker_ids: Vec<StickerId> = [],
    /// `.None` uses the client's setting: see `discord.rest.Config`.
    pub allowed_mentions: Option<AllowedMentions> = .None,
    /// Makes this a reply.
    pub reply_to: Option<MessageId> = .None,
    /// Forwards this message instead of writing one. Leave the rest empty.
    pub forward: Option<(ChannelId, MessageId)> = .None,
    /// Reads the message aloud.
    pub tts: bool = false,
    /// Only the person who used the command or button sees it. Only for interactions.
    pub ephemeral: bool = false,
    /// Sends it without a notification.
    pub silent: bool = false,
    /// Hides the previews of links.
    pub suppress_embeds: bool = false,
    /// Other message flags, as bits.
    pub flags: u64 = 0,
}
```

A message to send.

Wherever a function takes one, plain text or an [`Embed`](#embed) works too.

```rust
client.send(channel_id, discord.MessageOptions {
    content: "Choose:",
    components: [.buttons([discord.Button.new(.Success, "yes", "Yes")])],
})?
```

<h3 id="messageoptions-to-body">MessageOptions.to_body</h3>

```rust
pub fn MessageOptions.to_body(m: MessageOptions, nonce: str = "") -> str
```

The message as Discord's API takes it. Files are described here, but their contents aren't
included. If there is a `nonce`, Discord drops a second message with the same one, so a send
can be repeated safely.

<h3 id="messageoptions-to-webhook-body">MessageOptions.to_webhook_body</h3>

```rust
pub fn MessageOptions.to_webhook_body(m: MessageOptions, options: WebhookOptions) -> str
```

The message as a webhook takes it.

<h3 id="messageoptions-validate">MessageOptions.validate</h3>

```rust
pub fn MessageOptions.validate(m: MessageOptions) fails { Error }
```

Checks common message, embed, row and layout limits without making a request.

<h2 id="messageedit">MessageEdit</h2>

```rust
pub struct MessageEdit {
    pub content: Option<str> = .None,
    pub embeds: Option<Vec<Embed>> = .None,
    pub components: Option<Vec<Component>> = .None,
    /// Files to add. The ones already there stay.
    pub files: Vec<File> = [],
    /// The attachments to keep. `.None` keeps all.
    pub attachments: Option<Vec<AttachmentId>> = .None,
    /// Hides or shows the previews of links.
    pub suppress_embeds: Option<bool> = .None,
    pub allowed_mentions: Option<AllowedMentions> = .None,
}
```

Changes to a message. `.None` leaves a part as it is.

<h3 id="messageedit-to-body">MessageEdit.to_body</h3>

```rust
pub fn MessageEdit.to_body(m: MessageEdit) -> str
```

The change as Discord's API takes it, without the contents of files.

<h2 id="file">File</h2>

```rust
pub struct File {
    pub name: str,
    pub data: Vec<u8>,
    /// Alternative text for people who can't see it.
    pub description: Option<str> = .None,
}
```

A file to upload.

<h3 id="file-new">File.new</h3>

```rust
pub fn File.new(name: str, move data: Vec<u8>) -> File
```

A file from its name and contents.

<h2 id="allowedmentions">AllowedMentions</h2>

```rust
pub struct AllowedMentions {
    /// Kinds of mention to look for in the text: `users`, `roles` and `everyone`.
    pub parse: Vec<str> = ["users"],
    pub users: Vec<UserId> = [],
    pub roles: Vec<RoleId> = [],
    pub replied_user: bool = true,
}
```

Who a message may ping. Everyone else it names is shown, but not notified.

The default allows users and the author of the message you reply to, and never roles or
`@everyone`, because the text may come from someone else.

<h3 id="allowedmentions-none">AllowedMentions.none</h3>

```rust
pub fn AllowedMentions.none() -> AllowedMentions
```

Pings nobody.

<h3 id="allowedmentions-all">AllowedMentions.all</h3>

```rust
pub fn AllowedMentions.all() -> AllowedMentions
```

Pings everybody the text names, `@everyone` and roles included.

<h2 id="intomessage">IntoMessage</h2>

```rust
pub trait IntoMessage { fn into_message(x: Self) -> MessageOptions; }
```

What can be sent as a message: text, an [`Embed`](#embed), or [`MessageOptions`](#messageoptions).

<h2 id="intoedit">IntoEdit</h2>

```rust
pub trait IntoEdit { fn into_edit(x: Self) -> MessageEdit; }
```

What a message can become: new text, an [`Embed`](#embed), or a [`MessageEdit`](#messageedit).

<h2 id="webhookoptions">WebhookOptions</h2>

```rust
pub struct WebhookOptions {
    /// Shown instead of the webhook's own name and avatar.
    pub username: str = "",
    pub avatar_url: str = "",
    /// Posts in this thread.
    pub thread_id: Option<ChannelId> = .None,
    /// Starts a post with this name, if the webhook is for a forum.
    pub thread_name: str = "",
    pub applied_tags: Vec<ForumTagId> = [],
}
```

How a webhook's message differs from others.

<h2 id="permission">Permission</h2>

```rust
pub enum Permission {
    CreateInstantInvite, KickMembers, BanMembers, Administrator, ManageChannels, ManageGuild, AddReactions, ViewAuditLog,
    PrioritySpeaker, Stream, ViewChannel, SendMessages, SendTtsMessages, ManageMessages, EmbedLinks, AttachFiles,
    ReadMessageHistory, MentionEveryone, UseExternalEmojis, ViewGuildInsights, Connect, Speak, MuteMembers, DeafenMembers,
    MoveMembers, UseVad, ChangeNickname, ManageNicknames, ManageRoles, ManageWebhooks, ManageGuildExpressions,
    UseApplicationCommands, RequestToSpeak, ManageEvents, ManageThreads, CreatePublicThreads, CreatePrivateThreads,
    UseExternalStickers, SendMessagesInThreads, UseEmbeddedActivities, ModerateMembers, ViewCreatorMonetizationAnalytics,
    UseSoundboard, CreateGuildExpressions, CreateEvents, UseExternalSounds, SendVoiceMessages, SetVoiceChannelStatus,
    SendPolls, UseExternalApps, PinMessages, BypassSlowmode,
}
```

One permission.

<h3 id="permission-label">Permission.label</h3>

```rust
pub fn Permission.label(p: Permission) -> str
```

The permission as Discord's settings write it, such as `Ban Members`.

<h2 id="permissions">Permissions</h2>

```rust
pub struct Permissions { pub bits: u64 = 0 }
```

A set of permissions.

<h3 id="permissions-of">Permissions.of</h3>

```rust
pub fn Permissions.of(list: Vec<Permission>) -> Permissions
```

The set with these permissions.

<h3 id="permissions-contains">Permissions.contains</h3>

```rust
pub fn Permissions.contains(set: Permissions, p: Permission) -> bool
```

True if `p` is allowed. Administrators may do everything.

<h3 id="permissions-missing">Permissions.missing</h3>

```rust
pub fn Permissions.missing(set: Permissions, wanted: Permissions) -> Vec<Permission>
```

The permissions in `wanted` that `set` doesn't have.

<h2 id="overwrite">Overwrite</h2>

```rust
pub struct Overwrite {
    /// The role's or member's id.
    pub id: Snowflake,
    /// 0 for a role, 1 for a member.
    pub kind: u64 = 0,
    pub allow: Permissions = Permissions {},
    pub deny: Permissions = Permissions {},
}
```

Changes to what a role or member may do in one channel.

<h2 id="permissions-in">permissions_in</h2>

```rust
pub fn permissions_in(guild: Guild, channel: Channel, member: Member, now: Option<std.time.Timestamp> = .None) -> Permissions
```

What `member` may do in `channel`, worked out the way Discord does. Returns nothing at all if
`member.user` is missing.

Permissions that are of no use are left out: who can't see a channel can do nothing in it. Pass
the time as `now` to count timeouts too. For a thread, pass the channel it is in, and look at
`SendMessagesInThreads`.

In an interaction you don't need this: `interaction.member` already has `permissions`.

<h2 id="is-timed-out">is_timed_out</h2>

```rust
pub fn is_timed_out(member: Member, now: std.time.Timestamp) -> bool
```

True if a moderator has silenced the member at time `now`.

<h2 id="poll">Poll</h2>

```rust
pub struct Poll {
    pub question: PollMedia,
    pub answers: Vec<PollAnswer> = [],
    /// ISO 8601.
    pub expiry: Option<str> = .None,
    pub allow_multiselect: bool = false,
    /// Missing if Discord hasn't counted, which doesn't mean that nobody voted.
    pub results: Option<PollResults> = .None,
}
```

A poll in a message.

<h2 id="pollmedia">PollMedia</h2>

```rust
pub struct PollMedia {
    pub text: Option<str> = .None,
    pub emoji: Option<Emoji> = .None,
}
```

A question or an answer. Questions only have text.

<h2 id="pollanswer">PollAnswer</h2>

```rust
pub struct PollAnswer { pub answer_id: u64 = 0, pub poll_media: PollMedia = PollMedia {} }
```

One answer of a poll.

<h2 id="pollresults">PollResults</h2>

```rust
pub struct PollResults {
    /// True once the votes are counted exactly.
    pub is_finalized: bool = false,
    pub answer_counts: Vec<PollAnswerCount> = [],
}
```

How people have voted.

<h2 id="pollanswercount">PollAnswerCount</h2>

```rust
pub struct PollAnswerCount { pub id: u64, pub count: u64 = 0, pub me_voted: bool = false }
```

How many chose one answer.

<h2 id="newpoll">NewPoll</h2>

```rust
pub struct NewPoll {
    pub question: PollMedia,
    pub answers: Vec<NewPollAnswer> = [],
    /// Hours, at most 32 days.
    pub duration: u64 = 24,
    pub allow_multiselect: bool = false,
}
```

A poll to send.

```rust
discord.NewPoll.new("Pizza?").with_answer("Yes").with_answer("No")
```

<h3 id="newpoll-new">NewPoll.new</h3>

```rust
pub fn NewPoll.new(question: str) -> NewPoll
```

A poll with a question and answers.

<h3 id="newpoll-with-answer">NewPoll.with_answer</h3>

```rust
pub fn NewPoll.with_answer(move p: NewPoll, text: str) -> NewPoll
```

Adds an answer. There can be ten.

<h2 id="newpollanswer">NewPollAnswer</h2>

```rust
pub struct NewPollAnswer { pub poll_media: PollMedia }
```

An answer for a poll that you make.

<h2 id="pollvote">PollVote</h2>

```rust
pub struct PollVote {
    pub user_id: UserId,
    pub channel_id: ChannelId,
    pub message_id: MessageId,
    pub guild_id: Option<GuildId> = .None,
    pub answer_id: u64,
}
```

Someone's vote, given or taken back.

<h2 id="skutype">SkuType</h2>

```rust
pub enum SkuType {
    /// Bought once, and kept.
    Durable,
    /// Bought once, and used up.
    Consumable,
    Subscription,
    /// Made by Discord for each subscription.
    SubscriptionGroup,
    /// One this version doesn't know.
    Other(u64),
}
```

What sort of thing it is.

<h2 id="sku">Sku</h2>

```rust
pub struct Sku {
    pub id: SkuId,
    pub kind: SkuType,
    pub application_id: ApplicationId,
    pub name: str = "",
    pub slug: str = "",
    pub flags: u64 = 0,
}
```

Something an app sells.

<h2 id="entitlement">Entitlement</h2>

```rust
pub struct Entitlement {
    pub id: EntitlementId,
    pub sku_id: SkuId,
    pub application_id: ApplicationId,
    pub user_id: Option<UserId> = .None,
    pub guild_id: Option<GuildId> = .None,
    /// 8 for an app subscription. Discord's documentation lists the others.
    pub kind: u64 = 8,
    pub deleted: bool = false,
    /// ISO 8601.
    pub starts_at: Option<str> = .None,
    pub ends_at: Option<str> = .None,
    /// For things that can be used up.
    pub consumed: bool = false,
}
```

Someone's right to something an app sells.

<h2 id="subscription">Subscription</h2>

```rust
pub struct Subscription {
    pub id: SubscriptionId,
    pub user_id: UserId,
    pub sku_ids: Vec<SkuId> = [],
    pub entitlement_ids: Vec<EntitlementId> = [],
    pub renewal_sku_ids: Option<Vec<SkuId>> = .None,
    /// ISO 8601.
    pub current_period_start: str = "",
    pub current_period_end: str = "",
    /// 0 active, 1 inactive, 2 ending.
    pub status: u64 = 0,
    pub canceled_at: Option<str> = .None,
    pub country: Option<str> = .None,
}
```

What someone pays for regularly.

<h2 id="status">Status</h2>

```rust
pub enum Status { Online, Idle, DoNotDisturb, Invisible }
```

The dot next to a user's name.

<h2 id="activitytype">ActivityType</h2>

```rust
pub enum ActivityType { Playing, Streaming, Listening, Watching, Custom, Competing }
```

The words before an activity's name.

<h2 id="presence">Presence</h2>

```rust
pub struct Presence {
    pub status: Status = .Online,
    pub activity: Option<(ActivityType, str)> = .None,
    /// Of the stream on Twitch or YouTube, for ActivityType.Streaming.
    pub url: str = "",
}
```

The bot's status, and what it is doing.

```rust
discord.Presence.new(.Online).with_activity(.Watching, "the build")
```

<h3 id="presence-new">Presence.new</h3>

```rust
pub fn Presence.new(status: Status) -> Presence
```

A status without an activity.

<h3 id="presence-with-activity">Presence.with_activity</h3>

```rust
pub fn Presence.with_activity(move p: Presence, kind: ActivityType, name: str, url: str = "") -> Presence
```

Shows what the bot is doing next to its name.

<h3 id="presence-to-body">Presence.to_body</h3>

```rust
pub fn Presence.to_body(p: Presence) -> str
```

The presence as the gateway takes it.

<h2 id="presenceupdate">PresenceUpdate</h2>

```rust
pub struct PresenceUpdate {
    pub user: OnlyUserId,
    pub guild_id: Option<GuildId> = .None,
    /// `online`, `idle`, `dnd` or `offline`.
    pub status: str = "offline",
    pub activities: Vec<Activity> = [],
    pub client_status: ClientStatus = ClientStatus {},
}
```

Someone's status changed, or what they are doing.

<h2 id="onlyuserid">OnlyUserId</h2>

```rust
pub struct OnlyUserId { pub id: UserId }
```

A user of whom Discord only sends the id for sure.

<h2 id="clientstatus">ClientStatus</h2>

```rust
pub struct ClientStatus {
    pub desktop: Option<str> = .None,
    pub mobile: Option<str> = .None,
    pub web: Option<str> = .None,
    pub vr: Option<str> = .None,
}
```

The status in each kind of app. `.None` where the user isn't online.

<h2 id="activity">Activity</h2>

```rust
pub struct Activity {
    pub name: str = "",
    /// 0 playing, 1 streaming, 2 listening, 3 watching, 4 a custom status, 5 competing.
    pub kind: u64 = 0,
    pub url: Option<str> = .None,
    pub details: Option<str> = .None,
    /// The text of a custom status.
    pub state: Option<str> = .None,
    pub emoji: Option<Emoji> = .None,
    pub application_id: Option<ApplicationId> = .None,
    /// Milliseconds since 1970.
    pub created_at: u64 = 0,
    pub timestamps: ActivityTimestamps = ActivityTimestamps {},
    pub party: ActivityParty = ActivityParty {},
    pub assets: ActivityAssets = ActivityAssets {},
    pub secrets: ActivitySecrets = ActivitySecrets {},
    pub instance: bool = false,
    pub flags: u64 = 0,
    /// The labels.
    pub buttons: Vec<str> = [],
    /// What the member list shows: 0 `name`, 1 `state`, 2 `details`.
    pub status_display_type: Option<u64> = .None,
    pub details_url: Option<str> = .None,
    pub state_url: Option<str> = .None,
}
```

Something a user is doing.

<h2 id="activitytimestamps">ActivityTimestamps</h2>

```rust
pub struct ActivityTimestamps { pub start: Option<u64> = .None, pub end: Option<u64> = .None }
```

Milliseconds since 1970.

<h2 id="activityparty">ActivityParty</h2>

```rust
pub struct ActivityParty {
    pub id: Option<str> = .None,
    /// How many there are, and how many there can be.
    pub size: Vec<u64> = [],
}
```

How many are in someone's group.

<h2 id="activityassets">ActivityAssets</h2>

```rust
pub struct ActivityAssets {
    pub large_image: Option<str> = .None,
    pub large_text: Option<str> = .None,
    pub large_url: Option<str> = .None,
    pub small_image: Option<str> = .None,
    pub small_text: Option<str> = .None,
    pub small_url: Option<str> = .None,
    pub invite_cover_image: Option<str> = .None,
}
```

Pictures, and the text over them.

<h2 id="activitysecrets">ActivitySecrets</h2>

```rust
pub struct ActivitySecrets { pub join: Option<str> = .None, pub spectate: Option<str> = .None, @std.Json(rename: "match") pub instance: Option<str> = .None }
```

What others need to join or watch.

<h2 id="scheduledeventtype">ScheduledEventType</h2>

```rust
pub enum ScheduledEventType {
    Stage,
    Voice,
    /// Outside of Discord, or in no particular channel.
    External,
    /// One this version doesn't know.
    Other(u64),
}
```

Where an event takes place.

<h2 id="scheduledeventstatus">ScheduledEventStatus</h2>

```rust
pub enum ScheduledEventStatus {
    Scheduled,
    Active,
    Completed,
    Canceled,
    /// One this version doesn't know.
    Other(u64),
}
```

How far an event is.

<h2 id="scheduledevent">ScheduledEvent</h2>

```rust
pub struct ScheduledEvent {
    pub id: ScheduledEventId,
    pub guild_id: GuildId,
    /// `.None` if it takes place elsewhere.
    pub channel_id: Option<ChannelId> = .None,
    pub creator_id: Option<UserId> = .None,
    pub name: str = "",
    pub description: Option<str> = .None,
    /// ISO 8601.
    pub scheduled_start_time: str = "",
    pub scheduled_end_time: Option<str> = .None,
    pub status: ScheduledEventStatus,
    pub entity_type: ScheduledEventType,
    pub entity_metadata: Option<ScheduledEventPlace> = .None,
    pub creator: Option<User> = .None,
    pub user_count: Option<u64> = .None,
    pub image: Option<str> = .None,
    pub recurrence_rule: Option<RecurrenceRule> = .None,
    /// The stage, once it has started.
    pub entity_id: Option<Snowflake> = .None,
}
```

Something planned in a server.

<h3 id="scheduledevent-image-url">ScheduledEvent.image_url</h3>

```rust
pub fn ScheduledEvent.image_url(e: ScheduledEvent) -> Option<str>
```

The address of the picture at the top.

<h2 id="scheduledeventplace">ScheduledEventPlace</h2>

```rust
pub struct ScheduledEventPlace { @std.Json(omit_empty) pub location: Option<str> = .None }
```

Where an event takes place, if that isn't on Discord.

<h2 id="recurrencerule">RecurrenceRule</h2>

```rust
pub struct RecurrenceRule {
    /// ISO 8601.
    pub start: str,
    /// 0 yearly, 1 monthly, 2 weekly, 3 daily.
    pub frequency: u64,
    pub interval: u64 = 1,
    /// 0 is Monday.
    pub by_weekday: Option<Vec<u64>> = .None,
    pub by_n_weekday: Option<Vec<NthWeekday>> = .None,
    /// 1 is January.
    pub by_month: Option<Vec<u64>> = .None,
    pub by_month_day: Option<Vec<u64>> = .None,
    /// ISO 8601. Discord doesn't let bots set it, or `count`.
    pub end: Option<str> = .None,
    pub count: Option<u64> = .None,
}
```

How often an event repeats. Discord accepts only some combinations, which its documentation lists.

<h2 id="nthweekday">NthWeekday</h2>

```rust
pub struct NthWeekday { pub n: u64, pub day: u64 }
```

Such as the second Tuesday of a month: `n` 2, `day` 1.

<h2 id="scheduledeventoptions">ScheduledEventOptions</h2>

```rust
pub struct ScheduledEventOptions {
    pub name: Option<str> = .None,
    pub description: Option<str> = .None,
    /// `.Some(.None)` when an event moves from a channel to elsewhere.
    pub channel_id: Option<Option<ChannelId>> = .None,
    /// ISO 8601.
    pub scheduled_start_time: Option<str> = .None,
    pub scheduled_end_time: Option<str> = .None,
    pub entity_type: Option<ScheduledEventType> = .None,
    pub entity_metadata: Option<ScheduledEventPlace> = .None,
    /// Starts, ends or cancels an event.
    pub status: Option<ScheduledEventStatus> = .None,
    /// The cover, from data_uri.
    pub image: Option<str> = .None,
    pub recurrence_rule: Option<Option<RecurrenceRule>> = .None,
    /// 2, for members only. Discord has no other level.
    pub privacy_level: u64 = 2,
}
```

An event to plan, or changes to one. `.None` leaves a part out, or as it is.

A new one needs `name`, `scheduled_start_time` and `entity_type`. In a channel it needs
`channel_id`, and elsewhere `entity_metadata` and `scheduled_end_time`.

<h2 id="scheduledeventuser">ScheduledEventUser</h2>

```rust
pub struct ScheduledEventUser { pub guild_scheduled_event_id: ScheduledEventId, pub user: User, pub member: Option<Member> = .None }
```

Someone who is interested in an event.

<h2 id="scheduledeventinterest">ScheduledEventInterest</h2>

```rust
pub struct ScheduledEventInterest { pub guild_scheduled_event_id: ScheduledEventId, pub user_id: UserId, pub guild_id: GuildId }
```

Someone became interested in an event, or no longer is.

<h2 id="scheduledeventexception">ScheduledEventException</h2>

```rust
pub struct ScheduledEventException {
    pub event_id: ScheduledEventId,
    pub event_exception_id: Snowflake,
    pub scheduled_start_time: Option<str> = .None,
    pub scheduled_end_time: Option<str> = .None,
    pub is_canceled: bool,
}
```

One occurrence of a recurring event that differs from its schedule.

<h2 id="scheduledeventexceptionoptions">ScheduledEventExceptionOptions</h2>

```rust
pub struct ScheduledEventExceptionOptions {
    pub scheduled_start_time: Option<str> = .None,
    pub scheduled_end_time: Option<str> = .None,
    pub is_canceled: Option<bool> = .None,
}
```

Changes to one date of an event that repeats.

<h2 id="sticker">Sticker</h2>

```rust
pub struct Sticker {
    pub id: StickerId,
    /// Only for Discord's own.
    pub pack_id: Option<StickerPackId> = .None,
    pub name: str = "",
    pub description: Option<str> = .None,
    /// Words that suggest the sticker.
    pub tags: str = "",
    /// 1 for Discord's own, 2 for a server's.
    pub kind: u64 = 2,
    /// 1 PNG, 2 animated PNG, 3 Lottie, 4 GIF.
    pub format_type: u64 = 1,
    /// False if the server has lost the boosts it needs.
    pub available: bool = true,
    pub guild_id: Option<GuildId> = .None,
    pub user: Option<User> = .None,
    /// Its place in the pack.
    pub sort_value: Option<u64> = .None,
}
```

A sticker: one of Discord's own, or a server's.

<h3 id="sticker-url">Sticker.url</h3>

```rust
pub fn Sticker.url(s: Sticker) -> str
```

The address of the picture, or of a Lottie file.

<h2 id="stickeritem">StickerItem</h2>

```rust
pub struct StickerItem { pub id: StickerId, pub name: str = "", pub format_type: u64 = 1 }
```

A sticker in a message.

<h3 id="stickeritem-url">StickerItem.url</h3>

```rust
pub fn StickerItem.url(s: StickerItem) -> str
```

The address of the picture.

<h2 id="stickerpack">StickerPack</h2>

```rust
pub struct StickerPack {
    pub id: StickerPackId,
    pub name: str = "",
    pub description: str = "",
    pub stickers: Vec<Sticker> = [],
    pub sku_id: Option<SkuId> = .None,
    pub cover_sticker_id: Option<StickerId> = .None,
    pub banner_asset_id: Option<Snowflake> = .None,
}
```

Stickers that belong together.

<h2 id="stickeredit">StickerEdit</h2>

```rust
pub struct StickerEdit {
    pub name: Option<str> = .None,
    pub description: Option<str> = .None,
    pub tags: Option<str> = .None,
}
```

Changes to a sticker. `.None` leaves a part as it is.

<h2 id="user">User</h2>

```rust
pub struct User {
    pub id: UserId,
    /// The unique name. Webhooks can use any text here.
    pub username: str = "",
    /// The display name, if one is set.
    pub global_name: Option<str> = .None,
    pub bot: bool = false,
    /// The avatar's hash. See User.avatar_url.
    pub avatar: Option<str> = .None,
    /// Only when the user was asked for by id.
    pub banner: Option<str> = .None,
    pub accent_color: Option<u64> = .None,
    /// True for Discord's own messages.
    pub system: bool = false,
    /// Badges, as bits.
    pub public_flags: u64 = 0,
    /// `0`, except for bots.
    pub discriminator: str = "0",
    /// The frame around the avatar.
    pub avatar_decoration_data: Option<AvatarDecoration> = .None,
    pub collectibles: Option<Collectibles> = .None,
    /// The server whose tag the user shows.
    pub primary_guild: Option<PrimaryGuild> = .None,
    /// All badges, as bits. Only for the bot itself, and with an access token, like the rest.
    pub flags: u64 = 0,
    /// The user's language.
    pub locale: str = "",
    pub mfa_enabled: bool = false,
    /// 0 no Nitro, 1 Nitro Classic, 2 Nitro, 3 Nitro Basic.
    pub premium_type: u64 = 0,
    /// Needs the `email` scope.
    pub email: Option<str> = .None,
    /// True if the user has confirmed the email address.
    pub verified: bool = false,
}
```

A person, a bot or a webhook.

<h3 id="user-display-name">User.display_name</h3>

```rust
pub fn User.display_name(u: User) -> str
```

The name people see: the display name, or else the username.

<h3 id="user-mention">User.mention</h3>

```rust
pub fn User.mention(u: User) -> str
```

Text that pings this user.

<h3 id="user-avatar-url">User.avatar_url</h3>

```rust
pub fn User.avatar_url(u: User) -> str
```

Where the avatar's image is, or the default one's.

<h3 id="user-banner-url">User.banner_url</h3>

```rust
pub fn User.banner_url(u: User) -> Option<str>
```

The banner's address. Only for users that were asked for by id.

<h2 id="avatardecoration">AvatarDecoration</h2>

```rust
pub struct AvatarDecoration { pub asset: str, pub sku_id: Option<SkuId> = .None }
```

The frame around an avatar.

<h2 id="collectibles">Collectibles</h2>

```rust
pub struct Collectibles { pub nameplate: Option<Nameplate> = .None }
```

What someone has bought to decorate their name.

<h2 id="nameplate">Nameplate</h2>

```rust
pub struct Nameplate { pub sku_id: Option<SkuId> = .None, pub asset: str = "", pub label: str = "", pub palette: str = "" }
```

The background of a user's name in the list of members.

<h2 id="primaryguild">PrimaryGuild</h2>

```rust
pub struct PrimaryGuild {
    pub identity_guild_id: Option<GuildId> = .None,
    /// False if the user hides the tag. `.None` if Discord removed it.
    pub identity_enabled: Option<bool> = .None,
    pub tag: Option<str> = .None,
    pub badge: Option<str> = .None,
}
```

The server whose tag a user shows next to their name.

<h2 id="member">Member</h2>

```rust
pub struct Member {
    /// Missing in messages, where the author is next to it.
    pub user: Option<User> = .None,
    pub nick: Option<str> = .None,
    /// The avatar's hash for this server only.
    pub avatar: Option<str> = .None,
    pub roles: Vec<RoleId> = [],
    /// ISO 8601.
    pub joined_at: Option<str> = .None,
    /// When they started boosting the server, in ISO 8601.
    pub premium_since: Option<str> = .None,
    /// In voice channels, by the server's moderators.
    pub deaf: Option<bool> = .None,
    pub mute: Option<bool> = .None,
    pub flags: u64 = 0,
    /// When a timeout ends, in ISO 8601.
    pub communication_disabled_until: Option<str> = .None,
    /// True until the member has accepted the server's rules.
    pub pending: Option<bool> = .None,
    /// What the member may do in the channel. Only in interactions.
    pub permissions: Option<Permissions> = .None,
    pub banner: Option<str> = .None,
    pub avatar_decoration_data: Option<AvatarDecoration> = .None,
    pub collectibles: Option<Collectibles> = .None,
}
```

A user in a server.

<h3 id="member-display-name">Member.display_name</h3>

```rust
pub fn Member.display_name(m: Member) -> str
```

The member's name in this server: the nickname, or else the user's name.

<h3 id="member-banner-url">Member.banner_url</h3>

```rust
pub fn Member.banner_url(m: Member, guild: GuildId) -> Option<str>
```

The banner for this server's profile, or else the user's own.

<h3 id="member-avatar-url">Member.avatar_url</h3>

```rust
pub fn Member.avatar_url(m: Member, guild: GuildId) -> Option<str>
```

Where the image of the member's avatar is: the one for this server, or else the user's. `.None`
if `user` is missing.

<h2 id="memberedit">MemberEdit</h2>

```rust
pub struct MemberEdit {
    /// Empty to remove it.
    pub nick: Option<str> = .None,
    /// All of the roles the member should have.
    pub roles: Option<Vec<RoleId>> = .None,
    /// Only while the member is in a voice channel.
    pub mute: Option<bool> = .None,
    pub deaf: Option<bool> = .None,
    /// Moves the member to another voice channel. `.Some(.None)` disconnects them.
    pub channel_id: Option<Option<ChannelId>> = .None,
    /// When a timeout ends, at most 28 days ahead, in ISO 8601. `.Some(.None)` ends it.
    pub communication_disabled_until: Option<Option<str>> = .None,
    pub flags: Option<u64> = .None,
}
```

Changes to a member. `.None` leaves a part as it is.

<h2 id="currentmemberedit">CurrentMemberEdit</h2>

```rust
pub struct CurrentMemberEdit {
    /// `.Some(.None)` removes it.
    pub nick: Option<Option<str>> = .None,
    /// From data_uri.
    pub avatar: Option<Option<str>> = .None,
    pub banner: Option<Option<str>> = .None,
    pub bio: Option<Option<str>> = .None,
}
```

Changes to the bot's own profile in a server.

<h2 id="currentuseredit">CurrentUserEdit</h2>

```rust
pub struct CurrentUserEdit {
    pub username: Option<str> = .None,
    /// From data_uri. `.Some(.None)` removes it.
    pub avatar: Option<Option<str>> = .None,
    pub banner: Option<Option<str>> = .None,
}
```

Changes to the bot itself.

<h2 id="verifier">Verifier</h2>

```rust
pub struct Verifier {}  // private fields
```

Checks signatures, for bots that get interactions over HTTP instead of the gateway.

Discord regularly sends requests with wrong signatures, and turns the address off if they aren't
answered with status 401.

```rust
let verifier = discord.Verifier.new(public_key)?
if !verifier.verify(signature, timestamp, body) { return http.Response.status_json(401) }
let interaction = discord.Interaction.from_json(body)?
```

<h3 id="verifier-new">Verifier.new</h3>

```rust
pub fn Verifier.new(public_key: str) -> Verifier fails { Error }
```

Takes the public key from the app's page in the Developer Portal, or `verify_key` of
[`Application`](#application).

<h3 id="verifier-verify">Verifier.verify</h3>

```rust
pub fn Verifier.verify(v: Verifier, signature: str, timestamp: str, body: [u8]) -> bool
```

True if Discord signed this request. `signature` and `timestamp` are the headers
`X-Signature-Ed25519` and `X-Signature-Timestamp`, and `body` is the body as it arrived, before
any decoding.

<h3 id="verifier-verify-at">Verifier.verify_at</h3>

```rust
pub fn Verifier.verify_at(v: Verifier, signature: str, timestamp: str, body: [u8], now: std.time.Timestamp, tolerance_seconds: u64 = 300) -> bool
```

Also require the signed Unix timestamp to be close to the server's clock.
Deduplicate interaction IDs separately before performing side effects.

<h2 id="voicestate">VoiceState</h2>

```rust
pub struct VoiceState {
    pub guild_id: Option<GuildId> = .None,
    /// `.None` when they have left.
    pub channel_id: Option<ChannelId> = .None,
    pub user_id: UserId,
    pub member: Option<Member> = .None,
    pub session_id: str = "",
    /// Set by the server's moderators.
    pub deaf: bool = false,
    pub mute: bool = false,
    pub self_deaf: bool = false,
    pub self_mute: bool = false,
    /// Sharing the screen.
    pub self_stream: bool = false,
    pub self_video: bool = false,
    /// In the audience of a stage.
    pub suppress: bool = false,
    /// When they asked to speak on a stage, in ISO 8601.
    pub request_to_speak_timestamp: Option<str> = .None,
}
```

Someone's connection to a voice channel.

<h2 id="voiceregion">VoiceRegion</h2>

```rust
pub struct VoiceRegion {
    pub id: str,
    pub name: str = "",
    /// The closest one to the bot.
    pub optimal: bool = false,
    pub deprecated: bool = false,
    pub custom: bool = false,
}
```

Where Discord runs voice servers.

<h2 id="voiceserverupdate">VoiceServerUpdate</h2>

```rust
pub struct VoiceServerUpdate {
    pub token: Token,
    pub guild_id: GuildId,
    /// Missing while the server is being replaced.
    pub endpoint: Option<str> = .None,
}
```

Where to connect for voice, after asking to join a channel.

<h2 id="voicechanneleffect">VoiceChannelEffect</h2>

```rust
pub struct VoiceChannelEffect {
    pub channel_id: ChannelId,
    pub guild_id: GuildId,
    pub user_id: UserId,
    pub emoji: Option<Emoji> = .None,
    pub sound_id: Option<SoundId> = .None,
    pub sound_volume: Option<f64> = .None,
    /// 0 for Nitro's, 1 for the basic one.
    pub animation_type: Option<u64> = .None,
    pub animation_id: Option<u64> = .None,
}
```

An emoji or a sound that someone sent into a voice channel the bot is in.

<h2 id="voicechannelinfo">VoiceChannelInfo</h2>

```rust
pub struct VoiceChannelInfo {
    pub id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
    pub status: Option<str> = .None,
    /// In seconds since 1970.
    pub voice_start_time: Option<u64> = .None,
}
```

A voice channel's status or start time. Which of them changed is in the event's name.

<h2 id="channelinfo">ChannelInfo</h2>

```rust
pub struct ChannelInfo { pub guild_id: GuildId, pub channels: Vec<VoiceChannelInfo> = [] }
```

The answer to `request_channel_info`.

<h2 id="stageinstance">StageInstance</h2>

```rust
pub struct StageInstance {
    pub id: StageInstanceId,
    pub guild_id: GuildId,
    pub channel_id: ChannelId,
    pub topic: str = "",
    pub guild_scheduled_event_id: Option<ScheduledEventId> = .None,
}
```

A stage that is live.

<h2 id="sound">Sound</h2>

```rust
pub struct Sound {
    pub sound_id: SoundId,
    pub name: str = "",
    /// From 0 to 1.
    pub volume: f64 = 1.0,
    pub emoji_id: Option<EmojiId> = .None,
    pub emoji_name: Option<str> = .None,
    pub guild_id: Option<GuildId> = .None,
    pub available: bool = true,
    pub user: Option<User> = .None,
}
```

A sound that can be played in voice channels.

<h2 id="newsound">NewSound</h2>

```rust
pub struct NewSound {
    pub name: str,
    /// MP3 or Ogg, from data_uri.
    pub sound: str,
    pub volume: Option<f64> = .None,
    pub emoji_id: Option<EmojiId> = .None,
    pub emoji_name: Option<str> = .None,
}
```

A sound to upload.

<h2 id="soundedit">SoundEdit</h2>

```rust
pub struct SoundEdit {
    pub name: Option<str> = .None,
    pub volume: Option<f64> = .None,
    pub emoji_id: Option<EmojiId> = .None,
    pub emoji_name: Option<str> = .None,
}
```

Changes to a sound. `.None` leaves a part as it is.

<h2 id="webhooktype">WebhookType</h2>

```rust
pub enum WebhookType {
    /// Posts what is sent to it.
    Incoming,
    /// Copies the messages of an announcement channel.
    ChannelFollower,
    /// Belongs to interactions.
    Application,
    /// One this version doesn't know.
    Other(u64),
}
```

What sort of webhook it is.

<h2 id="webhook">Webhook</h2>

```rust
pub struct Webhook {
    pub id: WebhookId,
    pub kind: WebhookType,
    pub guild_id: Option<GuildId> = .None,
    pub channel_id: Option<ChannelId> = .None,
    pub user: Option<User> = .None,
    pub name: Option<str> = .None,
    pub avatar: Option<str> = .None,
    /// Whoever has it can post. Only for WebhookType.Incoming.
    pub token: Option<Token> = .None,
    pub application_id: Option<ApplicationId> = .None,
    /// Where a WebhookType.ChannelFollower copies from.
    pub source_guild: Option<SourceGuild> = .None,
    pub source_channel: Option<SourceChannel> = .None,
    /// For posting. As secret as `token`.
    pub url: Option<Token> = .None,
}
```

An address that posts messages to a channel.

<h2 id="sourceguild">SourceGuild</h2>

```rust
pub struct SourceGuild { pub id: GuildId, pub name: str = "", pub icon: Option<str> = .None }
```

The server that a followed channel is in.

<h2 id="sourcechannel">SourceChannel</h2>

```rust
pub struct SourceChannel { pub id: ChannelId, pub name: str = "" }
```

The channel that is followed.

<h2 id="parse-webhook-url">parse_webhook_url</h2>

```rust
pub fn parse_webhook_url(url: str) -> (WebhookId, Token) fails { Error }
```

The id and token in a webhook's address, as Discord's settings show it. Fails without repeating
the address, because it is as good as a password.

<h2 id="webhookedit">WebhookEdit</h2>

```rust
pub struct WebhookEdit {
    pub name: Option<str> = .None,
    /// From data_uri. `.Some(.None)` removes it.
    pub avatar: Option<Option<str>> = .None,
    pub channel_id: Option<ChannelId> = .None,
}
```

Changes to a webhook. `.None` leaves a part as it is.

{% endraw %}
