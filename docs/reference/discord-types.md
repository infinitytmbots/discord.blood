---
title: discord types
description: "Reference for discord types in Blood: messages, embeds, components, events and permissions."
parent: Reference
nav_order: 2
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord types

Guide: [Options](../commands.html) · [Replies](../messages.html) · [Events](../events.html)

Messages, embeds, components, events and permissions.

**Contents:** [`AccessToken`](#accesstoken), [`invite_url`](#invite-url), [`authorization_url`](#authorization-url), [`GuildField`](#guildfield), [`ChannelField`](#channelfield), [`MemberField`](#memberfield), [`MessageField`](#messagefield), [`VoiceStateField`](#voicestatefield), [`PresenceField`](#presencefield), [`ForumPost`](#forumpost), [`ChoiceValue`](#choicevalue), [`Component`](#component), [`MediaItem`](#mediaitem), [`MediaMetadata`](#mediametadata), [`CollapsibleItem`](#collapsibleitem), [`MenuGroup`](#menugroup), [`MenuAction`](#menuaction), [`FileUpload`](#fileupload), [`OptionGroup`](#optiongroup), [`ButtonStyle`](#buttonstyle), [`Button`](#button), [`StringSelect`](#stringselect), [`SelectOption`](#selectoption), [`EntityKind`](#entitykind), [`EntitySelect`](#entityselect), [`TextInput`](#textinput), [`Modal`](#modal), [`ActivityDisplay`](#activitydisplay), [`ActivityLocationKind`](#activitylocationkind), [`ActivityType`](#activitytype), [`AfkTimeout`](#afktimeout), [`AllowedMentionType`](#allowedmentiontype), [`ApplicationContentFilter`](#applicationcontentfilter), [`ApplicationType`](#applicationtype), [`ArchiveAfter`](#archiveafter), [`AuditLogAction`](#auditlogaction), [`AuthType`](#authtype), [`AutoModerationActionType`](#automoderationactiontype), [`AutoModerationEvent`](#automoderationevent), [`AutoModerationPreset`](#automoderationpreset), [`AutoModerationTrigger`](#automoderationtrigger), [`BaseTheme`](#basetheme), [`BoostLevel`](#boostlevel), [`ChannelType`](#channeltype), [`CommandHandler`](#commandhandler), [`CommandPermissionType`](#commandpermissiontype), [`CommandType`](#commandtype), [`ConnectionType`](#connectiontype), [`ConnectionVisibility`](#connectionvisibility), [`ContentFilter`](#contentfilter), [`DefaultValueType`](#defaultvaluetype), [`EntitlementType`](#entitlementtype), [`EventWebhooksStatus`](#eventwebhooksstatus), [`ExpireBehavior`](#expirebehavior), [`ExpireGracePeriod`](#expiregraceperiod), [`FormFieldType`](#formfieldtype), [`ForumLayout`](#forumlayout), [`ForumSort`](#forumsort), [`Frequency`](#frequency), [`FulfillmentStatus`](#fulfillmentstatus), [`InstallType`](#installtype), [`IntegrationType`](#integrationtype), [`InteractionContextType`](#interactioncontexttype), [`InteractionType`](#interactiontype), [`InviteTargetType`](#invitetargettype), [`InviteType`](#invitetype), [`JoinRequestStatus`](#joinrequeststatus), [`MessageActivityType`](#messageactivitytype), [`MessageReferenceType`](#messagereferencetype), [`MessageType`](#messagetype), [`MetadataItemType`](#metadataitemtype), [`MfaLevel`](#mfalevel), [`Month`](#month), [`NameplatePalette`](#nameplatepalette), [`NewMemberActionType`](#newmemberactiontype), [`NitroType`](#nitrotype), [`NotificationLevel`](#notificationlevel), [`NsfwLevel`](#nsfwlevel), [`OAuth2Scope`](#oauth2scope), [`OnboardingMode`](#onboardingmode), [`OnboardingPromptType`](#onboardingprompttype), [`OptionType`](#optiontype), [`OverwriteType`](#overwritetype), [`PollLayout`](#polllayout), [`PurchaseType`](#purchasetype), [`ReactionType`](#reactiontype), [`ScheduledEventPrivacy`](#scheduledeventprivacy), [`ScheduledEventResponse`](#scheduledeventresponse), [`ScheduledEventStatus`](#scheduledeventstatus), [`ScheduledEventType`](#scheduledeventtype), [`SkuType`](#skutype), [`StagePrivacy`](#stageprivacy), [`StickerFormatType`](#stickerformattype), [`StickerType`](#stickertype), [`SubscriptionStatus`](#subscriptionstatus), [`TargetJobStatus`](#targetjobstatus), [`TeamMembership`](#teammembership), [`TeamRole`](#teamrole), [`VerificationLevel`](#verificationlevel), [`VideoQuality`](#videoquality), [`WebhookEventType`](#webhookeventtype), [`WebhookType`](#webhooktype), [`Weekday`](#weekday), [`Error`](#error), [`ApiError`](#apierror), [`bot_id_of`](#bot-id-of), [`ReadyApplication`](#readyapplication), [`GuildCreate`](#guildcreate), [`GuildMember`](#guildmember), [`Event`](#event), [`intents_for`](#intents-for), [`ActivityFlag`](#activityflag), [`ActivityFlags`](#activityflags), [`ApplicationFlag`](#applicationflag), [`ApplicationFlags`](#applicationflags), [`AttachmentFlag`](#attachmentflag), [`AttachmentFlags`](#attachmentflags), [`ChannelFlag`](#channelflag), [`ChannelFlags`](#channelflags), [`ContentScanFlag`](#contentscanflag), [`ContentScanFlags`](#contentscanflags), [`EmbedFlag`](#embedflag), [`EmbedFlags`](#embedflags), [`EmbedMediaFlag`](#embedmediaflag), [`EmbedMediaFlags`](#embedmediaflags), [`Intent`](#intent), [`InviteFlag`](#inviteflag), [`InviteFlags`](#inviteflags), [`LobbyMemberFlag`](#lobbymemberflag), [`LobbyMemberFlags`](#lobbymemberflags), [`MediaFlag`](#mediaflag), [`MediaFlags`](#mediaflags), [`MemberFlag`](#memberflag), [`MemberFlags`](#memberflags), [`MessageFlag`](#messageflag), [`MessageFlags`](#messageflags), [`Permission`](#permission), [`RoleFlag`](#roleflag), [`RoleFlags`](#roleflags), [`SkuFlag`](#skuflag), [`SkuFlags`](#skuflags), [`SystemChannelFlag`](#systemchannelflag), [`SystemChannelFlags`](#systemchannelflags), [`UserFlag`](#userflag), [`UserFlags`](#userflags), [`RoleTags`](#roletags), [`widget_image_url`](#widget-image-url), [`Snowflake`](#snowflake), [`user_mention`](#user-mention), [`channel_mention`](#channel-mention), [`role_mention`](#role-mention), [`command_mention`](#command-mention), [`TimeStyle`](#timestyle), [`time_mention`](#time-mention), [`escape_markdown`](#escape-markdown), [`data_uri`](#data-uri), [`Token`](#token), [`ApplicationId`](#applicationid), [`AttachmentId`](#attachmentid), [`AuditLogEntryId`](#auditlogentryid), [`AutoModerationRuleId`](#automoderationruleid), [`ChannelId`](#channelid), [`CommandId`](#commandid), [`EmojiId`](#emojiid), [`EntitlementId`](#entitlementid), [`ForumTagId`](#forumtagid), [`GuildId`](#guildid), [`IntegrationId`](#integrationid), [`InteractionId`](#interactionid), [`MessageId`](#messageid), [`RoleId`](#roleid), [`ScheduledEventId`](#scheduledeventid), [`SkuId`](#skuid), [`SoundId`](#soundid), [`StageInstanceId`](#stageinstanceid), [`StickerId`](#stickerid), [`StickerPackId`](#stickerpackid), [`SubscriptionId`](#subscriptionid), [`UserId`](#userid), [`WebhookId`](#webhookid), [`LobbyId`](#lobbyid), [`intent_bits`](#intent-bits), [`Interaction`](#interaction), [`InteractionData`](#interactiondata), [`CommandData`](#commanddata), [`OptionData`](#optiondata), [`OptionValue`](#optionvalue), [`ComponentData`](#componentdata), [`ModalData`](#modaldata), [`ModalField`](#modalfield), [`MessageOptions`](#messageoptions), [`MessageEdit`](#messageedit), [`File`](#file), [`IntoMessage`](#intomessage), [`IntoEdit`](#intoedit), [`WebhookOptions`](#webhookoptions), [`Permissions`](#permissions), [`permissions_in`](#permissions-in), [`is_timed_out`](#is-timed-out), [`Status`](#status), [`Presence`](#presence), [`OnlyUserId`](#onlyuserid), [`ActivitiesAttachment`](#activitiesattachment), [`Activity`](#activity), [`ActivityAssets`](#activityassets), [`ActivityInstance`](#activityinstance), [`ActivityLocation`](#activitylocation), [`ActivityParty`](#activityparty), [`ActivitySecrets`](#activitysecrets), [`ActivityTimestamps`](#activitytimestamps), [`AddLobbyMember`](#addlobbymember), [`AllowedMentions`](#allowedmentions), [`Application`](#application), [`ApplicationEdit`](#applicationedit), [`Attachment`](#attachment), [`AuditLog`](#auditlog), [`AuditLogChange`](#auditlogchange), [`AuditLogEntry`](#auditlogentry), [`AuthToken`](#authtoken), [`AuthUnmerge`](#authunmerge), [`Authorization`](#authorization), [`AutoModerationAction`](#automoderationaction), [`AutoModerationActionOptions`](#automoderationactionoptions), [`AutoModerationExecution`](#automoderationexecution), [`AutoModerationFilter`](#automoderationfilter), [`AutoModerationRule`](#automoderationrule), [`AutoModerationRuleOptions`](#automoderationruleoptions), [`AvatarDecoration`](#avatardecoration), [`Ban`](#ban), [`BulkBan`](#bulkban), [`Channel`](#channel), [`ChannelInfo`](#channelinfo), [`ChannelMention`](#channelmention), [`ChannelOptions`](#channeloptions), [`ChannelPins`](#channelpins), [`ChannelPosition`](#channelposition), [`Choice`](#choice), [`ClientStatus`](#clientstatus), [`ClientTheme`](#clienttheme), [`Collectibles`](#collectibles), [`Command`](#command), [`CommandOption`](#commandoption), [`CommandPermission`](#commandpermission), [`CommandPermissions`](#commandpermissions), [`ConnectedAccountGuild`](#connectedaccountguild), [`Connection`](#connection), [`ContentScanMetadata`](#contentscanmetadata), [`CurrentMemberEdit`](#currentmemberedit), [`CurrentUserEdit`](#currentuseredit), [`DefaultReaction`](#defaultreaction), [`DefaultValue`](#defaultvalue), [`Embed`](#embed), [`EmbedAudio`](#embedaudio), [`EmbedAuthor`](#embedauthor), [`EmbedField`](#embedfield), [`EmbedFooter`](#embedfooter), [`EmbedImage`](#embedimage), [`EmbedProvider`](#embedprovider), [`Emoji`](#emoji), [`Entitlement`](#entitlement), [`FollowedChannel`](#followedchannel), [`FormField`](#formfield), [`ForumTag`](#forumtag), [`ForwardedMessage`](#forwardedmessage), [`GatewayBot`](#gatewaybot), [`GatewayRateLimit`](#gatewayratelimit), [`GatewayRateLimitMeta`](#gatewayratelimitmeta), [`Guild`](#guild), [`GuildEdit`](#guildedit), [`GuildEmojis`](#guildemojis), [`GuildJoinRequest`](#guildjoinrequest), [`GuildJoinRequests`](#guildjoinrequests), [`GuildMembersChunk`](#guildmemberschunk), [`GuildPreview`](#guildpreview), [`GuildProductPurchase`](#guildproductpurchase), [`GuildRole`](#guildrole), [`GuildRoleDelete`](#guildroledelete), [`GuildSounds`](#guildsounds), [`GuildStickers`](#guildstickers), [`GuildTemplate`](#guildtemplate), [`GuildUser`](#guilduser), [`IncidentActions`](#incidentactions), [`InstallParams`](#installparams), [`Integration`](#integration), [`IntegrationAccount`](#integrationaccount), [`IntegrationDelete`](#integrationdelete), [`IntegrationTypeConfig`](#integrationtypeconfig), [`InteractionMetadata`](#interactionmetadata), [`Invite`](#invite), [`InviteCreate`](#invitecreate), [`InviteDelete`](#invitedelete), [`InviteTargetJob`](#invitetargetjob), [`Lobby`](#lobby), [`LobbyEdit`](#lobbyedit), [`LobbyInvite`](#lobbyinvite), [`LobbyJoin`](#lobbyjoin), [`LobbyLink`](#lobbylink), [`LobbyMember`](#lobbymember), [`LobbyMemberOptions`](#lobbymemberoptions), [`LobbyMemberUpdate`](#lobbymemberupdate), [`LobbyMessage`](#lobbymessage), [`Member`](#member), [`MemberEdit`](#memberedit), [`Message`](#message), [`MessageActivity`](#messageactivity), [`MessageCall`](#messagecall), [`MessageDelete`](#messagedelete), [`MessageDeleteBulk`](#messagedeletebulk), [`MessageInteraction`](#messageinteraction), [`MessageLobbyMember`](#messagelobbymember), [`MessageReaction`](#messagereaction), [`MessageReactionRemoveAll`](#messagereactionremoveall), [`MessageReactionRemoveEmoji`](#messagereactionremoveemoji), [`MessageReference`](#messagereference), [`MessageSnapshot`](#messagesnapshot), [`Nameplate`](#nameplate), [`NewAttachment`](#newattachment), [`NewInvite`](#newinvite), [`NewLobby`](#newlobby), [`NewLobbyMessage`](#newlobbymessage), [`NewMemberAction`](#newmemberaction), [`NewPoll`](#newpoll), [`NewPollAnswer`](#newpollanswer), [`NewSound`](#newsound), [`NewThread`](#newthread), [`NthWeekday`](#nthweekday), [`OAuth2Key`](#oauth2key), [`OAuth2Keys`](#oauth2keys), [`Onboarding`](#onboarding), [`OnboardingOption`](#onboardingoption), [`OnboardingPrompt`](#onboardingprompt), [`OnlyGuild`](#onlyguild), [`OpenIdUser`](#openiduser), [`Overwrite`](#overwrite), [`Pin`](#pin), [`Pins`](#pins), [`PlayerToken`](#playertoken), [`PlayerUnmerge`](#playerunmerge), [`Poll`](#poll), [`PollAnswer`](#pollanswer), [`PollAnswerCount`](#pollanswercount), [`PollMedia`](#pollmedia), [`PollResults`](#pollresults), [`PollVote`](#pollvote), [`PresenceUpdate`](#presenceupdate), [`PrimaryGuild`](#primaryguild), [`ProvisionalToken`](#provisionaltoken), [`PurchaseNotification`](#purchasenotification), [`Reaction`](#reaction), [`ReactionCounts`](#reactioncounts), [`Ready`](#ready), [`RecurrenceRule`](#recurrencerule), [`Resolved`](#resolved), [`ResourceChannel`](#resourcechannel), [`Role`](#role), [`RoleColors`](#rolecolors), [`RoleConnection`](#roleconnection), [`RoleConnectionMetadata`](#roleconnectionmetadata), [`RoleOptions`](#roleoptions), [`RolePosition`](#roleposition), [`RoleSubscriptionData`](#rolesubscriptiondata), [`ScheduledEvent`](#scheduledevent), [`ScheduledEventException`](#scheduledeventexception), [`ScheduledEventExceptionOptions`](#scheduledeventexceptionoptions), [`ScheduledEventInterest`](#scheduledeventinterest), [`ScheduledEventOptions`](#scheduledeventoptions), [`ScheduledEventPlace`](#scheduledeventplace), [`ScheduledEventUser`](#scheduledeventuser), [`ScheduledEventUserCount`](#scheduledeventusercount), [`ServerGuide`](#serverguide), [`SessionStartLimit`](#sessionstartlimit), [`Sku`](#sku), [`Sound`](#sound), [`SoundDelete`](#sounddelete), [`SoundEdit`](#soundedit), [`SourceChannel`](#sourcechannel), [`SourceGuild`](#sourceguild), [`StageInstance`](#stageinstance), [`Sticker`](#sticker), [`StickerEdit`](#stickeredit), [`StickerItem`](#stickeritem), [`StickerPack`](#stickerpack), [`Subscription`](#subscription), [`Team`](#team), [`TeamMember`](#teammember), [`ThreadList`](#threadlist), [`ThreadListSync`](#threadlistsync), [`ThreadMember`](#threadmember), [`ThreadMembersUpdate`](#threadmembersupdate), [`ThreadMetadata`](#threadmetadata), [`ThreadSearchResult`](#threadsearchresult), [`TypingStart`](#typingstart), [`User`](#user), [`VoiceChannelEffect`](#voicechanneleffect), [`VoiceChannelInfo`](#voicechannelinfo), [`VoiceRegion`](#voiceregion), [`VoiceServerUpdate`](#voiceserverupdate), [`VoiceState`](#voicestate), [`Webhook`](#webhook), [`WebhookEdit`](#webhookedit), [`WebhooksUpdate`](#webhooksupdate), [`WelcomeChannel`](#welcomechannel), [`WelcomeMessage`](#welcomemessage), [`WelcomeScreen`](#welcomescreen), [`WelcomeScreenEdit`](#welcomescreenedit), [`Widget`](#widget), [`WidgetActivity`](#widgetactivity), [`WidgetChannel`](#widgetchannel), [`WidgetMember`](#widgetmember), [`WidgetSettings`](#widgetsettings), [`Verifier`](#verifier), [`parse_webhook_url`](#parse-webhook-url)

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

<h2 id="guildfield">GuildField</h2>

```rust
pub enum GuildField {
    Name,
    OwnerId,
    Icon,
    Description,
    Roles,
    Emojis,
    Features,
    PreferredLocale,
    Stickers,
    Banner,
    VerificationLevel,
    NsfwLevel,
    PremiumTier,
    PremiumSubscriptionCount,
    AfkChannelId,
    SystemChannelId,
    RulesChannelId,
    PublicUpdatesChannelId,
    VanityUrlCode,
    ApproximateMemberCount,
    ApproximatePresenceCount,
    MemberCount,
    Unavailable,
    Splash,
    DiscoverySplash,
    AfkTimeout,
    DefaultMessageNotifications,
    ExplicitContentFilter,
    MfaLevel,
    ApplicationId,
    SystemChannelFlags,
    SafetyAlertsChannelId,
    WidgetEnabled,
    WidgetChannelId,
    MaxMembers,
    MaxPresences,
    MaxVideoChannelUsers,
    MaxStageVideoChannelUsers,
    PremiumProgressBarEnabled,
    WelcomeScreen,
    IncidentsData,
    Owner,
    Permissions,
    HomeHeader,
    Region,
    PremiumProgressBarEnabledUserUpdatedAt,
    Nsfw,
}
```

A part of a [`Guild`](#guild) that the cache can leave out.

<h2 id="channelfield">ChannelField</h2>

```rust
pub enum ChannelField {
    Name,
    Topic,
    ParentId,
    Position,
    Nsfw,
    PermissionOverwrites,
    RateLimitPerUser,
    LastMessageId,
    OwnerId,
    Recipients,
    Flags,
    Bitrate,
    UserLimit,
    RtcRegion,
    ThreadMetadata,
    MessageCount,
    MemberCount,
    AppliedTags,
    AvailableTags,
    DefaultReactionEmoji,
    DefaultAutoArchiveDuration,
    Permissions,
    AppPermissions,
    Icon,
    ApplicationId,
    Managed,
    LastPinTimestamp,
    VideoQualityMode,
    Member,
    TotalMessageSent,
    DefaultThreadRateLimitPerUser,
    DefaultSortOrder,
    DefaultForumLayout,
    DefaultTagSetting,
}
```

A part of a [`Channel`](#channel) that the cache can leave out.

<h2 id="memberfield">MemberField</h2>

```rust
pub enum MemberField {
    Nick,
    Avatar,
    Roles,
    JoinedAt,
    PremiumSince,
    Deaf,
    Mute,
    Flags,
    CommunicationDisabledUntil,
    Pending,
    Permissions,
    Banner,
    AvatarDecorationData,
    Collectibles,
}
```

A part of a [`Member`](#member) that the cache can leave out.

<h2 id="messagefield">MessageField</h2>

```rust
pub enum MessageField {
    Member,
    Content,
    Timestamp,
    EditedTimestamp,
    Mentions,
    MentionRoles,
    MentionEveryone,
    Attachments,
    Embeds,
    Components,
    Reactions,
    Pinned,
    WebhookId,
    Flags,
    MessageReference,
    ReferencedMessage,
    MessageSnapshots,
    StickerItems,
    Poll,
    Thread,
    ApplicationId,
    InteractionMetadata,
    Tts,
    Position,
    ChannelType,
    MentionChannels,
    Resolved,
    Activity,
    Application,
    Call,
    RoleSubscriptionData,
    SharedClientTheme,
    Actor,
    Stickers,
    Interaction,
    Nonce,
    PurchaseNotification,
    LobbyMember,
    Hit,
    RestrictionCount,
    AuthorRestrictionCount,
    SourceAuthorRestrictionCount,
    ForwardSourceAuthorId,
}
```

A part of a [`Message`](#message) that the cache can leave out.

<h2 id="voicestatefield">VoiceStateField</h2>

```rust
pub enum VoiceStateField {
    Member,
    SessionId,
    Deaf,
    Mute,
    SelfDeaf,
    SelfMute,
    SelfStream,
    SelfVideo,
    Suppress,
    RequestToSpeakTimestamp,
}
```

A part of a [`VoiceState`](#voicestate) that the cache can leave out.

<h2 id="presencefield">PresenceField</h2>

```rust
pub enum PresenceField {
    Status,
    Activities,
    ClientStatus,
}
```

A part of a [`PresenceUpdate`](#presenceupdate) that the cache can leave out.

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

<h2 id="activitydisplay">ActivityDisplay</h2>

```rust
pub enum ActivityDisplay {
    Name,
    State,
    Details,
    /// One this version doesn't know.
    Other(u64),
}
```

Which part of an activity the member list shows.

<h3 id="activitydisplay-code">ActivityDisplay.code</h3>

```rust
pub fn ActivityDisplay.code(x: ActivityDisplay) -> u64
```

How Discord writes it.

<h3 id="activitydisplay-from-code">ActivityDisplay.from_code</h3>

```rust
pub fn ActivityDisplay.from_code(x: u64) -> ActivityDisplay
```

Reads what Discord writes.

<h2 id="activitylocationkind">ActivityLocationKind</h2>

```rust
pub enum ActivityLocationKind {
    /// Guild channel.
    GuildChannel,
    /// Private channel.
    PrivateChannel,
    /// Party.
    Party,
    /// One this version doesn't know.
    Other(str),
}
```

Where an activity runs: `gc` is a server's channel, and `pc` a private one.

<h3 id="activitylocationkind-code">ActivityLocationKind.code</h3>

```rust
pub fn ActivityLocationKind.code(x: ActivityLocationKind) -> str
```

How Discord writes it.

<h3 id="activitylocationkind-from-code">ActivityLocationKind.from_code</h3>

```rust
pub fn ActivityLocationKind.from_code(x: str) -> ActivityLocationKind
```

Reads what Discord writes.

<h2 id="activitytype">ActivityType</h2>

```rust
pub enum ActivityType {
    Playing,
    Streaming,
    Listening,
    Watching,
    Custom,
    Competing,
    /// One this version doesn't know.
    Other(u64),
}
```

The words before an activity's name.

<h3 id="activitytype-code">ActivityType.code</h3>

```rust
pub fn ActivityType.code(x: ActivityType) -> u64
```

How Discord writes it.

<h3 id="activitytype-from-code">ActivityType.from_code</h3>

```rust
pub fn ActivityType.from_code(x: u64) -> ActivityType
```

Reads what Discord writes.

<h2 id="afktimeout">AfkTimeout</h2>

```rust
pub enum AfkTimeout {
    OneMinute,
    FiveMinutes,
    FifteenMinutes,
    ThirtyMinutes,
    OneHour,
    /// One this version doesn't know.
    Other(u64),
}
```

How long quiet members stay in a voice channel, in seconds.

<h3 id="afktimeout-code">AfkTimeout.code</h3>

```rust
pub fn AfkTimeout.code(x: AfkTimeout) -> u64
```

How Discord writes it.

<h3 id="afktimeout-from-code">AfkTimeout.from_code</h3>

```rust
pub fn AfkTimeout.from_code(x: u64) -> AfkTimeout
```

Reads what Discord writes.

<h2 id="allowedmentiontype">AllowedMentionType</h2>

```rust
pub enum AllowedMentionType {
    Users,
    Roles,
    /// `@everyone` and `@here`.
    Everyone,
    /// One this version doesn't know.
    Other(str),
}
```

What to look for in a message's text, to ping it.

<h3 id="allowedmentiontype-code">AllowedMentionType.code</h3>

```rust
pub fn AllowedMentionType.code(x: AllowedMentionType) -> str
```

How Discord writes it.

<h3 id="allowedmentiontype-from-code">AllowedMentionType.from_code</h3>

```rust
pub fn AllowedMentionType.from_code(x: str) -> AllowedMentionType
```

Reads what Discord writes.

<h2 id="applicationcontentfilter">ApplicationContentFilter</h2>

```rust
pub enum ApplicationContentFilter {
    /// Inherit guild content filter setting.
    Inherit,
    /// Interactions will always be scanned.
    Always,
    /// One this version doesn't know.
    Other(u64),
}
```

Whose pictures Discord scans in an app's messages.

<h3 id="applicationcontentfilter-code">ApplicationContentFilter.code</h3>

```rust
pub fn ApplicationContentFilter.code(x: ApplicationContentFilter) -> u64
```

How Discord writes it.

<h3 id="applicationcontentfilter-from-code">ApplicationContentFilter.from_code</h3>

```rust
pub fn ApplicationContentFilter.from_code(x: u64) -> ApplicationContentFilter
```

Reads what Discord writes.

<h2 id="applicationtype">ApplicationType</h2>

```rust
pub enum ApplicationType {
    GuildRoleSubscriptions,
    /// One this version doesn't know.
    Other(u64),
}
```

What an app is for.

<h3 id="applicationtype-code">ApplicationType.code</h3>

```rust
pub fn ApplicationType.code(x: ApplicationType) -> u64
```

How Discord writes it.

<h3 id="applicationtype-from-code">ApplicationType.from_code</h3>

```rust
pub fn ApplicationType.from_code(x: u64) -> ApplicationType
```

Reads what Discord writes.

<h2 id="archiveafter">ArchiveAfter</h2>

```rust
pub enum ArchiveAfter {
    /// One hour.
    OneHour,
    /// One day.
    OneDay,
    /// Three days.
    ThreeDay,
    /// Seven days.
    SevenDay,
    /// One this version doesn't know.
    Other(u64),
}
```

How long a quiet thread stays in the list, in minutes.

<h3 id="archiveafter-code">ArchiveAfter.code</h3>

```rust
pub fn ArchiveAfter.code(x: ArchiveAfter) -> u64
```

How Discord writes it.

<h3 id="archiveafter-from-code">ArchiveAfter.from_code</h3>

```rust
pub fn ArchiveAfter.from_code(x: u64) -> ArchiveAfter
```

Reads what Discord writes.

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
    CreatorMonetizationRequestCreated,
    CreatorMonetizationTermsAccepted,
    OnboardingPromptCreate,
    OnboardingPromptUpdate,
    OnboardingPromptDelete,
    OnboardingCreate,
    OnboardingUpdate,
    GuildHomeFeatureItem,
    GuildHomeRemoveItem,
    HarmfulLinksBlockedMessage,
    HomeSettingsCreate,
    HomeSettingsUpdate,
    VoiceChannelStatusCreate,
    VoiceChannelStatusDelete,
    /// Scheduled event exception was created.
    ScheduledEventExceptionCreate,
    /// Scheduled event exception was updated.
    ScheduledEventExceptionUpdate,
    /// Scheduled event exception was deleted.
    ScheduledEventExceptionDelete,
    GuildProfileUpdate,
    /// One this version doesn't know.
    Other(u64),
}
```

What was done.

<h3 id="auditlogaction-code">AuditLogAction.code</h3>

```rust
pub fn AuditLogAction.code(x: AuditLogAction) -> u64
```

How Discord writes it.

<h3 id="auditlogaction-from-code">AuditLogAction.from_code</h3>

```rust
pub fn AuditLogAction.from_code(x: u64) -> AuditLogAction
```

Reads what Discord writes.

<h2 id="authtype">AuthType</h2>

```rust
pub enum AuthType {
    Oidc,
    EpicOnlineServicesAccessToken,
    EpicOnlineServicesIdToken,
    SteamSessionTicket,
    UnityServicesIdToken,
    DiscordBotIssuedAccessToken,
    AppleIdToken,
    PlaystationNetworkIdToken,
    /// One this version doesn't know.
    Other(str),
}
```

What kind of login another service gives out.

<h3 id="authtype-code">AuthType.code</h3>

```rust
pub fn AuthType.code(x: AuthType) -> str
```

How Discord writes it.

<h3 id="authtype-from-code">AuthType.from_code</h3>

```rust
pub fn AuthType.from_code(x: str) -> AuthType
```

Reads what Discord writes.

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

<h3 id="automoderationactiontype-code">AutoModerationActionType.code</h3>

```rust
pub fn AutoModerationActionType.code(x: AutoModerationActionType) -> u64
```

How Discord writes it.

<h3 id="automoderationactiontype-from-code">AutoModerationActionType.from_code</h3>

```rust
pub fn AutoModerationActionType.from_code(x: u64) -> AutoModerationActionType
```

Reads what Discord writes.

<h2 id="automoderationevent">AutoModerationEvent</h2>

```rust
pub enum AutoModerationEvent {
    /// A user submitted a message to a channel.
    MessageSend,
    /// A user is attempting to join the server or a member's properties were updated.
    GuildMemberJoinOrUpdate,
    /// One this version doesn't know.
    Other(u64),
}
```

When a rule is checked.

<h3 id="automoderationevent-code">AutoModerationEvent.code</h3>

```rust
pub fn AutoModerationEvent.code(x: AutoModerationEvent) -> u64
```

How Discord writes it.

<h3 id="automoderationevent-from-code">AutoModerationEvent.from_code</h3>

```rust
pub fn AutoModerationEvent.from_code(x: u64) -> AutoModerationEvent
```

Reads what Discord writes.

<h2 id="automoderationpreset">AutoModerationPreset</h2>

```rust
pub enum AutoModerationPreset {
    /// Words and phrases that may be considered profanity.
    Profanity,
    /// Words and phrases that may be considered as sexual content.
    SexualContent,
    /// Words and phrases that may be considered slurs and hate speech.
    Slurs,
    /// One this version doesn't know.
    Other(u64),
}
```

One of Discord's own lists of words.

<h3 id="automoderationpreset-code">AutoModerationPreset.code</h3>

```rust
pub fn AutoModerationPreset.code(x: AutoModerationPreset) -> u64
```

How Discord writes it.

<h3 id="automoderationpreset-from-code">AutoModerationPreset.from_code</h3>

```rust
pub fn AutoModerationPreset.from_code(x: u64) -> AutoModerationPreset
```

Reads what Discord writes.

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

<h3 id="automoderationtrigger-code">AutoModerationTrigger.code</h3>

```rust
pub fn AutoModerationTrigger.code(x: AutoModerationTrigger) -> u64
```

How Discord writes it.

<h3 id="automoderationtrigger-from-code">AutoModerationTrigger.from_code</h3>

```rust
pub fn AutoModerationTrigger.from_code(x: u64) -> AutoModerationTrigger
```

Reads what Discord writes.

<h2 id="basetheme">BaseTheme</h2>

```rust
pub enum BaseTheme {
    /// No base theme.
    Unset,
    /// Dark base theme.
    Dark,
    /// Light base theme.
    Light,
    /// Darker base theme.
    Darker,
    /// Midnight base theme.
    Midnight,
    /// One this version doesn't know.
    Other(u64),
}
```

What a shared theme is based on.

<h3 id="basetheme-code">BaseTheme.code</h3>

```rust
pub fn BaseTheme.code(x: BaseTheme) -> u64
```

How Discord writes it.

<h3 id="basetheme-from-code">BaseTheme.from_code</h3>

```rust
pub fn BaseTheme.from_code(x: u64) -> BaseTheme
```

Reads what Discord writes.

<h2 id="boostlevel">BoostLevel</h2>

```rust
pub enum BoostLevel {
    /// Guild has not unlocked any Server Boost perks.
    None,
    /// Guild has unlocked Server Boost level 1 perks.
    Tier1,
    /// Guild has unlocked Server Boost level 2 perks.
    Tier2,
    /// Guild has unlocked Server Boost level 3 perks.
    Tier3,
    /// One this version doesn't know.
    Other(u64),
}
```

What a server has unlocked with boosts.

<h3 id="boostlevel-code">BoostLevel.code</h3>

```rust
pub fn BoostLevel.code(x: BoostLevel) -> u64
```

How Discord writes it.

<h3 id="boostlevel-from-code">BoostLevel.from_code</h3>

```rust
pub fn BoostLevel.from_code(x: u64) -> BoostLevel
```

Reads what Discord writes.

<h2 id="channeltype">ChannelType</h2>

```rust
pub enum ChannelType {
    Dm,
    GroupDm,
    GuildText,
    GuildVoice,
    GuildCategory,
    GuildAnnouncement,
    AnnouncementThread,
    PublicThread,
    PrivateThread,
    GuildStageVoice,
    GuildDirectory,
    GuildForum,
    GuildMedia,
    /// One this version doesn't know.
    Other(u64),
}
```

What sort of channel it is.

<h3 id="channeltype-code">ChannelType.code</h3>

```rust
pub fn ChannelType.code(x: ChannelType) -> u64
```

How Discord writes it.

<h3 id="channeltype-from-code">ChannelType.from_code</h3>

```rust
pub fn ChannelType.from_code(x: u64) -> ChannelType
```

Reads what Discord writes.

<h2 id="commandhandler">CommandHandler</h2>

```rust
pub enum CommandHandler {
    /// The app handles the interaction using an interaction token.
    AppHandler,
    /// Discord handles the interaction by launching an Activity and sending a follow-up message
    /// without coordinating with the app.
    DiscordLaunchActivity,
    /// One this version doesn't know.
    Other(u64),
}
```

Who answers when someone opens an activity.

<h3 id="commandhandler-code">CommandHandler.code</h3>

```rust
pub fn CommandHandler.code(x: CommandHandler) -> u64
```

How Discord writes it.

<h3 id="commandhandler-from-code">CommandHandler.from_code</h3>

```rust
pub fn CommandHandler.from_code(x: u64) -> CommandHandler
```

Reads what Discord writes.

<h2 id="commandpermissiontype">CommandPermissionType</h2>

```rust
pub enum CommandPermissionType {
    /// This permission is for a role.
    Role,
    /// This permission is for a user.
    User,
    /// This permission is for a channel.
    Channel,
    /// One this version doesn't know.
    Other(u64),
}
```

Whom a permission for a command is for.

<h3 id="commandpermissiontype-code">CommandPermissionType.code</h3>

```rust
pub fn CommandPermissionType.code(x: CommandPermissionType) -> u64
```

How Discord writes it.

<h3 id="commandpermissiontype-from-code">CommandPermissionType.from_code</h3>

```rust
pub fn CommandPermissionType.from_code(x: u64) -> CommandPermissionType
```

Reads what Discord writes.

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
    /// One this version doesn't know.
    Other(u64),
}
```

Where a command shows up.

<h3 id="commandtype-code">CommandType.code</h3>

```rust
pub fn CommandType.code(x: CommandType) -> u64
```

How Discord writes it.

<h3 id="commandtype-from-code">CommandType.from_code</h3>

```rust
pub fn CommandType.from_code(x: u64) -> CommandType
```

Reads what Discord writes.

<h2 id="connectiontype">ConnectionType</h2>

```rust
pub enum ConnectionType {
    Battlenet,
    Bluesky,
    Bungie,
    Ebay,
    EpicGames,
    Facebook,
    Github,
    Instagram,
    Letterboxd,
    Mastodon,
    LeagueOfLegends,
    Paypal,
    Playstation,
    Reddit,
    RiotGames,
    Roblox,
    Skype,
    Spotify,
    Steam,
    Tiktok,
    Twitch,
    Twitter,
    Xbox,
    Youtube,
    Domain,
    /// One this version doesn't know.
    Other(str),
}
```

A service that can be linked to an account.

<h3 id="connectiontype-code">ConnectionType.code</h3>

```rust
pub fn ConnectionType.code(x: ConnectionType) -> str
```

How Discord writes it.

<h3 id="connectiontype-from-code">ConnectionType.from_code</h3>

```rust
pub fn ConnectionType.from_code(x: str) -> ConnectionType
```

Reads what Discord writes.

<h2 id="connectionvisibility">ConnectionVisibility</h2>

```rust
pub enum ConnectionVisibility {
    None,
    Everyone,
    /// One this version doesn't know.
    Other(u64),
}
```

Who sees a linked account.

<h3 id="connectionvisibility-code">ConnectionVisibility.code</h3>

```rust
pub fn ConnectionVisibility.code(x: ConnectionVisibility) -> u64
```

How Discord writes it.

<h3 id="connectionvisibility-from-code">ConnectionVisibility.from_code</h3>

```rust
pub fn ConnectionVisibility.from_code(x: u64) -> ConnectionVisibility
```

Reads what Discord writes.

<h2 id="contentfilter">ContentFilter</h2>

```rust
pub enum ContentFilter {
    /// Media content will not be scanned.
    Disabled,
    /// Media content sent by members without roles will be scanned.
    MembersWithoutRoles,
    /// Media content sent by all members will be scanned.
    AllMembers,
    /// One this version doesn't know.
    Other(u64),
}
```

Whose pictures Discord scans in a server.

<h3 id="contentfilter-code">ContentFilter.code</h3>

```rust
pub fn ContentFilter.code(x: ContentFilter) -> u64
```

How Discord writes it.

<h3 id="contentfilter-from-code">ContentFilter.from_code</h3>

```rust
pub fn ContentFilter.from_code(x: u64) -> ContentFilter
```

Reads what Discord writes.

<h2 id="defaultvaluetype">DefaultValueType</h2>

```rust
pub enum DefaultValueType {
    User,
    Role,
    Channel,
    /// One this version doesn't know.
    Other(str),
}
```

What is picked from the start in a menu.

<h3 id="defaultvaluetype-code">DefaultValueType.code</h3>

```rust
pub fn DefaultValueType.code(x: DefaultValueType) -> str
```

How Discord writes it.

<h3 id="defaultvaluetype-from-code">DefaultValueType.from_code</h3>

```rust
pub fn DefaultValueType.from_code(x: str) -> DefaultValueType
```

Reads what Discord writes.

<h2 id="entitlementtype">EntitlementType</h2>

```rust
pub enum EntitlementType {
    ApplicationSubscription,
    QuestReward,
    Purchase,
    PremiumSubscription,
    DeveloperGift,
    TestModePurchase,
    FreePurchase,
    UserGift,
    PremiumPurchase,
    /// One this version doesn't know.
    Other(u64),
}
```

How someone got an entitlement.

<h3 id="entitlementtype-code">EntitlementType.code</h3>

```rust
pub fn EntitlementType.code(x: EntitlementType) -> u64
```

How Discord writes it.

<h3 id="entitlementtype-from-code">EntitlementType.from_code</h3>

```rust
pub fn EntitlementType.from_code(x: u64) -> EntitlementType
```

Reads what Discord writes.

<h2 id="eventwebhooksstatus">EventWebhooksStatus</h2>

```rust
pub enum EventWebhooksStatus {
    /// Webhook events are disabled by developer.
    Disabled,
    /// Webhook events are enabled by developer.
    Enabled,
    /// Webhook events are disabled by Discord, usually due to inactivity.
    DisabledByDiscord,
    /// One this version doesn't know.
    Other(u64),
}
```

Whether Discord sends events to an address of the app.

<h3 id="eventwebhooksstatus-code">EventWebhooksStatus.code</h3>

```rust
pub fn EventWebhooksStatus.code(x: EventWebhooksStatus) -> u64
```

How Discord writes it.

<h3 id="eventwebhooksstatus-from-code">EventWebhooksStatus.from_code</h3>

```rust
pub fn EventWebhooksStatus.from_code(x: u64) -> EventWebhooksStatus
```

Reads what Discord writes.

<h2 id="expirebehavior">ExpireBehavior</h2>

```rust
pub enum ExpireBehavior {
    /// Remove role.
    RemoveRole,
    /// Kick.
    Kick,
    /// One this version doesn't know.
    Other(u64),
}
```

What happens to members who stop subscribing.

<h3 id="expirebehavior-code">ExpireBehavior.code</h3>

```rust
pub fn ExpireBehavior.code(x: ExpireBehavior) -> u64
```

How Discord writes it.

<h3 id="expirebehavior-from-code">ExpireBehavior.from_code</h3>

```rust
pub fn ExpireBehavior.from_code(x: u64) -> ExpireBehavior
```

Reads what Discord writes.

<h2 id="expiregraceperiod">ExpireGracePeriod</h2>

```rust
pub enum ExpireGracePeriod {
    /// 1 day.
    OneDay,
    /// 3 days.
    ThreeDays,
    /// 7 days.
    SevenDays,
    /// 14 days.
    FourteenDays,
    /// 30 days.
    ThirtyDays,
    /// One this version doesn't know.
    Other(u64),
}
```

How many days they have before that.

<h3 id="expiregraceperiod-code">ExpireGracePeriod.code</h3>

```rust
pub fn ExpireGracePeriod.code(x: ExpireGracePeriod) -> u64
```

How Discord writes it.

<h3 id="expiregraceperiod-from-code">ExpireGracePeriod.from_code</h3>

```rust
pub fn ExpireGracePeriod.from_code(x: u64) -> ExpireGracePeriod
```

Reads what Discord writes.

<h2 id="formfieldtype">FormFieldType</h2>

```rust
pub enum FormFieldType {
    /// Field requiring applicant to acknowledge list of terms.
    Terms,
    /// Short text input field.
    TextInput,
    /// Long-form text input field.
    Paragraph,
    /// Field where applicant selects one of many options.
    MultipleChoice,
    /// One this version doesn't know.
    Other(str),
}
```

What kind of question it is.

<h3 id="formfieldtype-code">FormFieldType.code</h3>

```rust
pub fn FormFieldType.code(x: FormFieldType) -> str
```

How Discord writes it.

<h3 id="formfieldtype-from-code">FormFieldType.from_code</h3>

```rust
pub fn FormFieldType.from_code(x: str) -> FormFieldType
```

Reads what Discord writes.

<h2 id="forumlayout">ForumLayout</h2>

```rust
pub enum ForumLayout {
    /// No default has been set for forum channel.
    Default,
    /// Display posts as a list.
    List,
    /// Display posts as a collection of tiles.
    Grid,
    /// One this version doesn't know.
    Other(u64),
}
```

How a forum shows its posts.

<h3 id="forumlayout-code">ForumLayout.code</h3>

```rust
pub fn ForumLayout.code(x: ForumLayout) -> u64
```

How Discord writes it.

<h3 id="forumlayout-from-code">ForumLayout.from_code</h3>

```rust
pub fn ForumLayout.from_code(x: u64) -> ForumLayout
```

Reads what Discord writes.

<h2 id="forumsort">ForumSort</h2>

```rust
pub enum ForumSort {
    /// Sort forum posts by activity.
    LatestActivity,
    /// Sort forum posts by creation time (from most recent to oldest).
    CreationDate,
    /// One this version doesn't know.
    Other(u64),
}
```

In which order a forum shows its posts.

<h3 id="forumsort-code">ForumSort.code</h3>

```rust
pub fn ForumSort.code(x: ForumSort) -> u64
```

How Discord writes it.

<h3 id="forumsort-from-code">ForumSort.from_code</h3>

```rust
pub fn ForumSort.from_code(x: u64) -> ForumSort
```

Reads what Discord writes.

<h2 id="frequency">Frequency</h2>

```rust
pub enum Frequency {
    Daily,
    Weekly,
    Monthly,
    Yearly,
    /// One this version doesn't know.
    Other(u64),
}
```

How often an event repeats.

<h3 id="frequency-code">Frequency.code</h3>

```rust
pub fn Frequency.code(x: Frequency) -> u64
```

How Discord writes it.

<h3 id="frequency-from-code">Frequency.from_code</h3>

```rust
pub fn Frequency.from_code(x: u64) -> Frequency
```

Reads what Discord writes.

<h2 id="fulfillmentstatus">FulfillmentStatus</h2>

```rust
pub enum FulfillmentStatus {
    Unknown,
    FulfillmentNotNeeded,
    FulfillmentNeeded,
    Fulfilled,
    FulfillmentFailed,
    UnfulfillmentNeeded,
    Unfulfilled,
    UnfulfillmentFailed,
    /// One this version doesn't know.
    Other(u64),
}
```

How far the delivery of a purchase is.

<h3 id="fulfillmentstatus-code">FulfillmentStatus.code</h3>

```rust
pub fn FulfillmentStatus.code(x: FulfillmentStatus) -> u64
```

How Discord writes it.

<h3 id="fulfillmentstatus-from-code">FulfillmentStatus.from_code</h3>

```rust
pub fn FulfillmentStatus.from_code(x: u64) -> FulfillmentStatus
```

Reads what Discord writes.

<h2 id="installtype">InstallType</h2>

```rust
pub enum InstallType {
    /// For Guild install.
    GuildInstall,
    /// For User install.
    UserInstall,
    /// One this version doesn't know.
    Other(u64),
}
```

For whom an app is installed.

<h3 id="installtype-code">InstallType.code</h3>

```rust
pub fn InstallType.code(x: InstallType) -> u64
```

How Discord writes it.

<h3 id="installtype-from-code">InstallType.from_code</h3>

```rust
pub fn InstallType.from_code(x: u64) -> InstallType
```

Reads what Discord writes.

<h2 id="integrationtype">IntegrationType</h2>

```rust
pub enum IntegrationType {
    Discord,
    Twitch,
    Youtube,
    GuildSubscription,
    /// One this version doesn't know.
    Other(str),
}
```

What an integration connects.

<h3 id="integrationtype-code">IntegrationType.code</h3>

```rust
pub fn IntegrationType.code(x: IntegrationType) -> str
```

How Discord writes it.

<h3 id="integrationtype-from-code">IntegrationType.from_code</h3>

```rust
pub fn IntegrationType.from_code(x: str) -> IntegrationType
```

Reads what Discord writes.

<h2 id="interactioncontexttype">InteractionContextType</h2>

```rust
pub enum InteractionContextType {
    /// This command can be used within a Guild.
    Guild,
    /// This command can be used within a DM with this application's bot.
    BotDm,
    /// This command can be used within DMs and Group DMs with users.
    PrivateChannel,
    /// One this version doesn't know.
    Other(u64),
}
```

Where a command can be used.

<h3 id="interactioncontexttype-code">InteractionContextType.code</h3>

```rust
pub fn InteractionContextType.code(x: InteractionContextType) -> u64
```

How Discord writes it.

<h3 id="interactioncontexttype-from-code">InteractionContextType.from_code</h3>

```rust
pub fn InteractionContextType.from_code(x: u64) -> InteractionContextType
```

Reads what Discord writes.

<h2 id="interactiontype">InteractionType</h2>

```rust
pub enum InteractionType {
    /// Sent by Discord to validate your application's interaction handler.
    Ping,
    /// Sent when a user uses an application command.
    ApplicationCommand,
    /// Sent when a user interacts with a message component previously sent by your application.
    MessageComponent,
    /// Sent when a user is filling in an autocomplete option in a chat command.
    ApplicationCommandAutocomplete,
    /// Sent when a user submits a modal previously sent by your application.
    ModalSubmit,
    /// Sent when Discord is checking if a user can purchase a Social Layer SKU.
    SocialLayerSkuPurchaseEligibility,
    /// One this version doesn't know.
    Other(u64),
}
```

What someone did.

<h3 id="interactiontype-code">InteractionType.code</h3>

```rust
pub fn InteractionType.code(x: InteractionType) -> u64
```

How Discord writes it.

<h3 id="interactiontype-from-code">InteractionType.from_code</h3>

```rust
pub fn InteractionType.from_code(x: u64) -> InteractionType
```

Reads what Discord writes.

<h2 id="invitetargettype">InviteTargetType</h2>

```rust
pub enum InviteTargetType {
    Stream,
    EmbeddedApplication,
    RoleSubscriptionsPurchase,
    /// One this version doesn't know.
    Other(u64),
}
```

What an invite to a voice channel opens.

<h3 id="invitetargettype-code">InviteTargetType.code</h3>

```rust
pub fn InviteTargetType.code(x: InviteTargetType) -> u64
```

How Discord writes it.

<h3 id="invitetargettype-from-code">InviteTargetType.from_code</h3>

```rust
pub fn InviteTargetType.from_code(x: u64) -> InviteTargetType
```

Reads what Discord writes.

<h2 id="invitetype">InviteType</h2>

```rust
pub enum InviteType {
    Guild,
    GroupDm,
    Friend,
    /// One this version doesn't know.
    Other(u64),
}
```

What an invite is for.

<h3 id="invitetype-code">InviteType.code</h3>

```rust
pub fn InviteType.code(x: InviteType) -> u64
```

How Discord writes it.

<h3 id="invitetype-from-code">InviteType.from_code</h3>

```rust
pub fn InviteType.from_code(x: u64) -> InviteType
```

Reads what Discord writes.

<h2 id="joinrequeststatus">JoinRequestStatus</h2>

```rust
pub enum JoinRequestStatus {
    /// Applicant started but not yet submitted join request.
    Started,
    /// Applicant submitted join request that is awaiting review.
    Submitted,
    /// Join request rejected.
    Rejected,
    /// Join request approved.
    Approved,
    /// One this version doesn't know.
    Other(str),
}
```

How far a request to join is.

<h3 id="joinrequeststatus-code">JoinRequestStatus.code</h3>

```rust
pub fn JoinRequestStatus.code(x: JoinRequestStatus) -> str
```

How Discord writes it.

<h3 id="joinrequeststatus-from-code">JoinRequestStatus.from_code</h3>

```rust
pub fn JoinRequestStatus.from_code(x: str) -> JoinRequestStatus
```

Reads what Discord writes.

<h2 id="messageactivitytype">MessageActivityType</h2>

```rust
pub enum MessageActivityType {
    Join,
    Spectate,
    Listen,
    JoinRequest,
    StreamRequest,
    /// One this version doesn't know.
    Other(u64),
}
```

What an invitation to a game offers.

<h3 id="messageactivitytype-code">MessageActivityType.code</h3>

```rust
pub fn MessageActivityType.code(x: MessageActivityType) -> u64
```

How Discord writes it.

<h3 id="messageactivitytype-from-code">MessageActivityType.from_code</h3>

```rust
pub fn MessageActivityType.from_code(x: u64) -> MessageActivityType
```

Reads what Discord writes.

<h2 id="messagereferencetype">MessageReferenceType</h2>

```rust
pub enum MessageReferenceType {
    /// Reference to a message.
    Default,
    Forward,
    /// One this version doesn't know.
    Other(u64),
}
```

Whether a message replies to another one or forwards it.

<h3 id="messagereferencetype-code">MessageReferenceType.code</h3>

```rust
pub fn MessageReferenceType.code(x: MessageReferenceType) -> u64
```

How Discord writes it.

<h3 id="messagereferencetype-from-code">MessageReferenceType.from_code</h3>

```rust
pub fn MessageReferenceType.from_code(x: u64) -> MessageReferenceType
```

Reads what Discord writes.

<h2 id="messagetype">MessageType</h2>

```rust
pub enum MessageType {
    Default,
    RecipientAdd,
    RecipientRemove,
    Call,
    ChannelNameChange,
    ChannelIconChange,
    ChannelPinnedMessage,
    UserJoin,
    GuildBoost,
    GuildBoostTier1,
    GuildBoostTier2,
    GuildBoostTier3,
    ChannelFollowAdd,
    GuildDiscoveryDisqualified,
    GuildDiscoveryRequalified,
    GuildDiscoveryGracePeriodInitialWarning,
    GuildDiscoveryGracePeriodFinalWarning,
    ThreadCreated,
    Reply,
    ChatInputCommand,
    ThreadStarterMessage,
    GuildInviteReminder,
    ContextMenuCommand,
    AutoModerationAction,
    RoleSubscriptionPurchase,
    InteractionPremiumUpsell,
    StageStart,
    StageEnd,
    StageSpeaker,
    StageTopic,
    GuildApplicationPremiumSubscription,
    GuildIncidentAlertModeEnabled,
    GuildIncidentAlertModeDisabled,
    GuildIncidentReportRaid,
    GuildIncidentReportFalseAlarm,
    PollResult,
    HdStreamingUpgraded,
    /// One this version doesn't know.
    Other(u64),
}
```

Why a message is there. Most are `Default` or `Reply`.

<h3 id="messagetype-code">MessageType.code</h3>

```rust
pub fn MessageType.code(x: MessageType) -> u64
```

How Discord writes it.

<h3 id="messagetype-from-code">MessageType.from_code</h3>

```rust
pub fn MessageType.from_code(x: u64) -> MessageType
```

Reads what Discord writes.

<h2 id="metadataitemtype">MetadataItemType</h2>

```rust
pub enum MetadataItemType {
    /// The metadata value (integer) is less than or equal to the guild's configured value
    /// (integer).
    IntegerLessThanEqual,
    /// The metadata value (integer) is greater than or equal to the guild's configured value
    /// (integer).
    IntegerGreaterThanEqual,
    /// The metadata value (integer) is equal to the guild's configured value (integer).
    IntegerEqual,
    /// The metadata value (integer) is not equal to the guild's configured value (integer).
    IntegerNotEqual,
    /// The metadata value (ISO8601 string) is less than or equal to the guild's configured value
    /// (integer; days before current date).
    DatetimeLessThanEqual,
    /// The metadata value (ISO8601 string) is greater than or equal to the guild's configured value
    /// (integer; days before current date).
    DatetimeGreaterThanEqual,
    /// The metadata value (integer) is equal to the guild's configured value (integer; 1).
    BooleanEqual,
    /// The metadata value (integer) is not equal to the guild's configured value (integer; 1).
    BooleanNotEqual,
    /// One this version doesn't know.
    Other(u64),
}
```

How a linked role compares a value.

<h3 id="metadataitemtype-code">MetadataItemType.code</h3>

```rust
pub fn MetadataItemType.code(x: MetadataItemType) -> u64
```

How Discord writes it.

<h3 id="metadataitemtype-from-code">MetadataItemType.from_code</h3>

```rust
pub fn MetadataItemType.from_code(x: u64) -> MetadataItemType
```

Reads what Discord writes.

<h2 id="mfalevel">MfaLevel</h2>

```rust
pub enum MfaLevel {
    /// Guild has no MFA/2FA requirement for moderation actions.
    None,
    /// Guild has a 2FA requirement for moderation actions.
    Elevated,
    /// One this version doesn't know.
    Other(u64),
}
```

Whether moderators need two-factor authentication.

<h3 id="mfalevel-code">MfaLevel.code</h3>

```rust
pub fn MfaLevel.code(x: MfaLevel) -> u64
```

How Discord writes it.

<h3 id="mfalevel-from-code">MfaLevel.from_code</h3>

```rust
pub fn MfaLevel.from_code(x: u64) -> MfaLevel
```

Reads what Discord writes.

<h2 id="month">Month</h2>

```rust
pub enum Month {
    January,
    February,
    March,
    April,
    May,
    June,
    July,
    August,
    September,
    October,
    November,
    December,
    /// One this version doesn't know.
    Other(u64),
}
```

A month of the year.

<h3 id="month-code">Month.code</h3>

```rust
pub fn Month.code(x: Month) -> u64
```

How Discord writes it.

<h3 id="month-from-code">Month.from_code</h3>

```rust
pub fn Month.from_code(x: u64) -> Month
```

Reads what Discord writes.

<h2 id="nameplatepalette">NameplatePalette</h2>

```rust
pub enum NameplatePalette {
    /// Crimson color palette.
    Crimson,
    /// Berry color palette.
    Berry,
    /// Sky color palette.
    Sky,
    /// Teal color palette.
    Teal,
    /// Forest color palette.
    Forest,
    /// Bubble gum color palette.
    BubbleGum,
    /// Violet color palette.
    Violet,
    /// Cobalt color palette.
    Cobalt,
    /// Clover color palette.
    Clover,
    /// Lemon color palette.
    Lemon,
    /// White color palette.
    White,
    /// Black color palette.
    Black,
    /// One this version doesn't know.
    Other(str),
}
```

The color behind a nameplate.

<h3 id="nameplatepalette-code">NameplatePalette.code</h3>

```rust
pub fn NameplatePalette.code(x: NameplatePalette) -> str
```

How Discord writes it.

<h3 id="nameplatepalette-from-code">NameplatePalette.from_code</h3>

```rust
pub fn NameplatePalette.from_code(x: str) -> NameplatePalette
```

Reads what Discord writes.

<h2 id="newmemberactiontype">NewMemberActionType</h2>

```rust
pub enum NewMemberActionType {
    View,
    Talk,
    /// One this version doesn't know.
    Other(u64),
}
```

What a new member should do.

<h3 id="newmemberactiontype-code">NewMemberActionType.code</h3>

```rust
pub fn NewMemberActionType.code(x: NewMemberActionType) -> u64
```

How Discord writes it.

<h3 id="newmemberactiontype-from-code">NewMemberActionType.from_code</h3>

```rust
pub fn NewMemberActionType.from_code(x: u64) -> NewMemberActionType
```

Reads what Discord writes.

<h2 id="nitrotype">NitroType</h2>

```rust
pub enum NitroType {
    /// None.
    None,
    /// Nitro Classic.
    Tier1,
    /// Nitro Standard.
    Tier2,
    /// Nitro Basic.
    Tier0,
    /// One this version doesn't know.
    Other(u64),
}
```

A user's Nitro subscription.

<h3 id="nitrotype-code">NitroType.code</h3>

```rust
pub fn NitroType.code(x: NitroType) -> u64
```

How Discord writes it.

<h3 id="nitrotype-from-code">NitroType.from_code</h3>

```rust
pub fn NitroType.from_code(x: u64) -> NitroType
```

Reads what Discord writes.

<h2 id="notificationlevel">NotificationLevel</h2>

```rust
pub enum NotificationLevel {
    /// Members will receive notifications for all messages by default.
    AllMessages,
    /// Members will receive notifications only for messages that @mention them by default.
    OnlyMentions,
    /// One this version doesn't know.
    Other(u64),
}
```

What members are notified about, unless they change it.

<h3 id="notificationlevel-code">NotificationLevel.code</h3>

```rust
pub fn NotificationLevel.code(x: NotificationLevel) -> u64
```

How Discord writes it.

<h3 id="notificationlevel-from-code">NotificationLevel.from_code</h3>

```rust
pub fn NotificationLevel.from_code(x: u64) -> NotificationLevel
```

Reads what Discord writes.

<h2 id="nsfwlevel">NsfwLevel</h2>

```rust
pub enum NsfwLevel {
    Default,
    Explicit,
    Safe,
    AgeRestricted,
    /// One this version doesn't know.
    Other(u64),
}
```

What Discord thinks of a server's content.

<h3 id="nsfwlevel-code">NsfwLevel.code</h3>

```rust
pub fn NsfwLevel.code(x: NsfwLevel) -> u64
```

How Discord writes it.

<h3 id="nsfwlevel-from-code">NsfwLevel.from_code</h3>

```rust
pub fn NsfwLevel.from_code(x: u64) -> NsfwLevel
```

Reads what Discord writes.

<h2 id="oauth2scope">OAuth2Scope</h2>

```rust
pub enum OAuth2Scope {
    /// Allows /users/@me without email.
    Identify,
    /// Enables /users/@me to return an email.
    Email,
    /// Allows /users/@me/connections to return linked third-party accounts.
    Connections,
    /// Allows /users/@me/guilds to return basic information about all of a user's guilds.
    Guilds,
    /// Allows /guilds/{guild.id}/members/{user.id} to be used for joining users to a guild.
    GuildsJoin,
    /// Allows /users/@me/guilds/{guild.id}/member to return a user's member information in a guild.
    GuildsMembersRead,
    /// Allows your app to join users to a group dm.
    GdmJoin,
    /// For oauth2 bots, this puts the bot in the user's selected guild by default.
    Bot,
    /// For local rpc server access, this allows you to control a user's local Discord client -
    /// requires Discord approval.
    Rpc,
    /// For local rpc server access, this allows you to receive notifications pushed out to the user
    /// - requires Discord approval.
    RpcNotificationsRead,
    /// For local rpc server access, this allows you to read a user's voice settings and listen for
    /// voice events - requires Discord approval.
    RpcVoiceRead,
    /// For local rpc server access, this allows you to update a user's voice settings - requires
    /// Discord approval.
    RpcVoiceWrite,
    /// For local rpc server access, this allows you to read a user's video status - requires
    /// Discord approval.
    RpcVideoRead,
    /// For local rpc server access, this allows you to update a user's video settings - requires
    /// Discord approval.
    RpcVideoWrite,
    /// For local rpc server access, this allows you to read a user's screenshare status- requires
    /// Discord approval.
    RpcScreenshareRead,
    /// For local rpc server access, this allows you to update a user's screenshare settings-
    /// requires Discord approval.
    RpcScreenshareWrite,
    /// For local rpc server access, this allows you to update a user's activity - requires Discord
    /// approval.
    RpcActivitiesWrite,
    /// This generates a webhook that is returned in the oauth token response for authorization code
    /// grants.
    WebhookIncoming,
    /// For local rpc server api access, this allows you to read messages from all client channels
    /// (otherwise restricted to channels/guilds your app creates).
    MessagesRead,
    /// Allows your app to upload/update builds for a user's applications - requires Discord
    /// approval.
    ApplicationsBuildsUpload,
    /// Allows your app to read build data for a user's applications.
    ApplicationsBuildsRead,
    /// Allows your app to use commands in a guild.
    ApplicationsCommands,
    /// Allows your app to update permissions for its commands in a guild a user has permissions to.
    ApplicationsCommandsPermissionsUpdate,
    /// Allows your app to update its commands using a Bearer token - client credentials grant only.
    ApplicationsCommandsUpdate,
    /// Allows your app to read and update store data (SKUs, store listings, achievements, etc.) for
    /// a user's applications.
    ApplicationsStoreUpdate,
    /// Allows your app to read entitlements for a user's applications.
    ApplicationsEntitlements,
    /// Allows your app to fetch data from a user's "Now Playing/Recently Played" list - requires
    /// Discord approval.
    ActivitiesRead,
    /// Allows your app to update a user's activity - requires Discord approval (NOT REQUIRED FOR
    /// GAMESDK ACTIVITY MANAGER).
    ActivitiesWrite,
    /// Allows your app to send activity invites - requires Discord approval (NOT REQUIRED FOR
    /// GAMESDK ACTIVITY MANAGER).
    ActivitiesInvitesWrite,
    /// Allows your app to know a user's friends and implicit relationships - requires Discord
    /// approval.
    RelationshipsRead,
    /// Allows your app to connect to voice on user's behalf and see all the voice members -
    /// requires Discord approval.
    Voice,
    /// Allows your app to see information about the user's DMs and group DMs - requires Discord
    /// approval.
    DmChannelsRead,
    /// Allows your app to update a user's connection and metadata for the app.
    RoleConnectionsWrite,
    /// For OpenID Connect, this allows your app to receive user id and basic profile information.
    Openid,
    /// One this version doesn't know.
    Other(str),
}
```

What an app may do for a user.

<h3 id="oauth2scope-code">OAuth2Scope.code</h3>

```rust
pub fn OAuth2Scope.code(x: OAuth2Scope) -> str
```

How Discord writes it.

<h3 id="oauth2scope-from-code">OAuth2Scope.from_code</h3>

```rust
pub fn OAuth2Scope.from_code(x: str) -> OAuth2Scope
```

Reads what Discord writes.

<h2 id="onboardingmode">OnboardingMode</h2>

```rust
pub enum OnboardingMode {
    /// Only Default Channels considered in constraints.
    OnboardingDefault,
    /// Default Channels and Onboarding Prompts considered in constraints.
    OnboardingAdvanced,
    /// One this version doesn't know.
    Other(u64),
}
```

What counts towards Discord's minimum of channels.

<h3 id="onboardingmode-code">OnboardingMode.code</h3>

```rust
pub fn OnboardingMode.code(x: OnboardingMode) -> u64
```

How Discord writes it.

<h3 id="onboardingmode-from-code">OnboardingMode.from_code</h3>

```rust
pub fn OnboardingMode.from_code(x: u64) -> OnboardingMode
```

Reads what Discord writes.

<h2 id="onboardingprompttype">OnboardingPromptType</h2>

```rust
pub enum OnboardingPromptType {
    /// Multiple choice options.
    MultipleChoice,
    /// Many options shown as a dropdown.
    Dropdown,
    /// One this version doesn't know.
    Other(u64),
}
```

How the answers are shown.

<h3 id="onboardingprompttype-code">OnboardingPromptType.code</h3>

```rust
pub fn OnboardingPromptType.code(x: OnboardingPromptType) -> u64
```

How Discord writes it.

<h3 id="onboardingprompttype-from-code">OnboardingPromptType.from_code</h3>

```rust
pub fn OnboardingPromptType.from_code(x: u64) -> OnboardingPromptType
```

Reads what Discord writes.

<h2 id="optiontype">OptionType</h2>

```rust
pub enum OptionType {
    SubCommand,
    SubCommandGroup,
    String,
    Integer,
    Boolean,
    User,
    Channel,
    Role,
    Mentionable,
    Number,
    Attachment,
    /// One this version doesn't know.
    Other(u64),
}
```

What an option takes.

<h3 id="optiontype-code">OptionType.code</h3>

```rust
pub fn OptionType.code(x: OptionType) -> u64
```

How Discord writes it.

<h3 id="optiontype-from-code">OptionType.from_code</h3>

```rust
pub fn OptionType.from_code(x: u64) -> OptionType
```

Reads what Discord writes.

<h2 id="overwritetype">OverwriteType</h2>

```rust
pub enum OverwriteType {
    Role,
    Member,
    /// One this version doesn't know.
    Other(u64),
}
```

Whom an [`Overwrite`](#overwrite) is for.

<h3 id="overwritetype-code">OverwriteType.code</h3>

```rust
pub fn OverwriteType.code(x: OverwriteType) -> u64
```

How Discord writes it.

<h3 id="overwritetype-from-code">OverwriteType.from_code</h3>

```rust
pub fn OverwriteType.from_code(x: u64) -> OverwriteType
```

Reads what Discord writes.

<h2 id="polllayout">PollLayout</h2>

```rust
pub enum PollLayout {
    /// The, uhm, default layout type.
    Default,
    /// One this version doesn't know.
    Other(u64),
}
```

How a poll looks.

<h3 id="polllayout-code">PollLayout.code</h3>

```rust
pub fn PollLayout.code(x: PollLayout) -> u64
```

How Discord writes it.

<h3 id="polllayout-from-code">PollLayout.from_code</h3>

```rust
pub fn PollLayout.from_code(x: u64) -> PollLayout
```

Reads what Discord writes.

<h2 id="purchasetype">PurchaseType</h2>

```rust
pub enum PurchaseType {
    GuildProduct,
    /// One this version doesn't know.
    Other(u64),
}
```

What was bought.

<h3 id="purchasetype-code">PurchaseType.code</h3>

```rust
pub fn PurchaseType.code(x: PurchaseType) -> u64
```

How Discord writes it.

<h3 id="purchasetype-from-code">PurchaseType.from_code</h3>

```rust
pub fn PurchaseType.from_code(x: u64) -> PurchaseType
```

Reads what Discord writes.

<h2 id="reactiontype">ReactionType</h2>

```rust
pub enum ReactionType {
    /// Normal reaction type.
    Normal,
    /// Burst reaction type.
    Burst,
    /// One this version doesn't know.
    Other(u64),
}
```

Whether it is a super reaction.

<h3 id="reactiontype-code">ReactionType.code</h3>

```rust
pub fn ReactionType.code(x: ReactionType) -> u64
```

How Discord writes it.

<h3 id="reactiontype-from-code">ReactionType.from_code</h3>

```rust
pub fn ReactionType.from_code(x: u64) -> ReactionType
```

Reads what Discord writes.

<h2 id="scheduledeventprivacy">ScheduledEventPrivacy</h2>

```rust
pub enum ScheduledEventPrivacy {
    /// The scheduled event is only accessible to guild members.
    GuildOnly,
    /// One this version doesn't know.
    Other(u64),
}
```

Who can see an event.

<h3 id="scheduledeventprivacy-code">ScheduledEventPrivacy.code</h3>

```rust
pub fn ScheduledEventPrivacy.code(x: ScheduledEventPrivacy) -> u64
```

How Discord writes it.

<h3 id="scheduledeventprivacy-from-code">ScheduledEventPrivacy.from_code</h3>

```rust
pub fn ScheduledEventPrivacy.from_code(x: u64) -> ScheduledEventPrivacy
```

Reads what Discord writes.

<h2 id="scheduledeventresponse">ScheduledEventResponse</h2>

```rust
pub enum ScheduledEventResponse {
    /// User is not interested in the event.
    Uninterested,
    /// User is interested in the event.
    Interested,
    /// One this version doesn't know.
    Other(u64),
}
```

Whether someone is interested.

<h3 id="scheduledeventresponse-code">ScheduledEventResponse.code</h3>

```rust
pub fn ScheduledEventResponse.code(x: ScheduledEventResponse) -> u64
```

How Discord writes it.

<h3 id="scheduledeventresponse-from-code">ScheduledEventResponse.from_code</h3>

```rust
pub fn ScheduledEventResponse.from_code(x: u64) -> ScheduledEventResponse
```

Reads what Discord writes.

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

<h3 id="scheduledeventstatus-code">ScheduledEventStatus.code</h3>

```rust
pub fn ScheduledEventStatus.code(x: ScheduledEventStatus) -> u64
```

How Discord writes it.

<h3 id="scheduledeventstatus-from-code">ScheduledEventStatus.from_code</h3>

```rust
pub fn ScheduledEventStatus.from_code(x: u64) -> ScheduledEventStatus
```

Reads what Discord writes.

<h2 id="scheduledeventtype">ScheduledEventType</h2>

```rust
pub enum ScheduledEventType {
    None,
    Stage,
    Voice,
    /// Outside of Discord, or in no particular channel.
    External,
    /// One this version doesn't know.
    Other(u64),
}
```

Where an event takes place.

<h3 id="scheduledeventtype-code">ScheduledEventType.code</h3>

```rust
pub fn ScheduledEventType.code(x: ScheduledEventType) -> u64
```

How Discord writes it.

<h3 id="scheduledeventtype-from-code">ScheduledEventType.from_code</h3>

```rust
pub fn ScheduledEventType.from_code(x: u64) -> ScheduledEventType
```

Reads what Discord writes.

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

<h3 id="skutype-code">SkuType.code</h3>

```rust
pub fn SkuType.code(x: SkuType) -> u64
```

How Discord writes it.

<h3 id="skutype-from-code">SkuType.from_code</h3>

```rust
pub fn SkuType.from_code(x: u64) -> SkuType
```

Reads what Discord writes.

<h2 id="stageprivacy">StagePrivacy</h2>

```rust
pub enum StagePrivacy {
    /// The Stage instance is visible publicly. (deprecated).
    Public,
    /// The Stage instance is visible to only guild members.
    GuildOnly,
    /// One this version doesn't know.
    Other(u64),
}
```

Who can see a stage.

<h3 id="stageprivacy-code">StagePrivacy.code</h3>

```rust
pub fn StagePrivacy.code(x: StagePrivacy) -> u64
```

How Discord writes it.

<h3 id="stageprivacy-from-code">StagePrivacy.from_code</h3>

```rust
pub fn StagePrivacy.from_code(x: u64) -> StagePrivacy
```

Reads what Discord writes.

<h2 id="stickerformattype">StickerFormatType</h2>

```rust
pub enum StickerFormatType {
    Png,
    Apng,
    Lottie,
    Gif,
    /// One this version doesn't know.
    Other(u64),
}
```

The format of a sticker's picture.

<h3 id="stickerformattype-code">StickerFormatType.code</h3>

```rust
pub fn StickerFormatType.code(x: StickerFormatType) -> u64
```

How Discord writes it.

<h3 id="stickerformattype-from-code">StickerFormatType.from_code</h3>

```rust
pub fn StickerFormatType.from_code(x: u64) -> StickerFormatType
```

Reads what Discord writes.

<h2 id="stickertype">StickerType</h2>

```rust
pub enum StickerType {
    /// An official sticker in a pack, part of Nitro or in a removed purchasable pack.
    Standard,
    /// A sticker uploaded to a guild for the guild's members.
    Guild,
    /// One this version doesn't know.
    Other(u64),
}
```

Discord's own stickers, or a server's.

<h3 id="stickertype-code">StickerType.code</h3>

```rust
pub fn StickerType.code(x: StickerType) -> u64
```

How Discord writes it.

<h3 id="stickertype-from-code">StickerType.from_code</h3>

```rust
pub fn StickerType.from_code(x: u64) -> StickerType
```

Reads what Discord writes.

<h2 id="subscriptionstatus">SubscriptionStatus</h2>

```rust
pub enum SubscriptionStatus {
    /// Subscription is active and scheduled to renew.
    Active,
    /// Subscription is inactive and not being charged.
    Inactive,
    /// Subscription is active but will not renew.
    Ending,
    /// One this version doesn't know.
    Other(u64),
}
```

Whether a subscription goes on.

<h3 id="subscriptionstatus-code">SubscriptionStatus.code</h3>

```rust
pub fn SubscriptionStatus.code(x: SubscriptionStatus) -> u64
```

How Discord writes it.

<h3 id="subscriptionstatus-from-code">SubscriptionStatus.from_code</h3>

```rust
pub fn SubscriptionStatus.from_code(x: u64) -> SubscriptionStatus
```

Reads what Discord writes.

<h2 id="targetjobstatus">TargetJobStatus</h2>

```rust
pub enum TargetJobStatus {
    /// The default value.
    Unspecified,
    /// The job is still being processed.
    Processing,
    /// The job has been completed successfully.
    Completed,
    /// The job has failed, see error_message field for more details.
    Failed,
    /// One this version doesn't know.
    Other(u64),
}
```

How far Discord is with a list of users.

<h3 id="targetjobstatus-code">TargetJobStatus.code</h3>

```rust
pub fn TargetJobStatus.code(x: TargetJobStatus) -> u64
```

How Discord writes it.

<h3 id="targetjobstatus-from-code">TargetJobStatus.from_code</h3>

```rust
pub fn TargetJobStatus.from_code(x: u64) -> TargetJobStatus
```

Reads what Discord writes.

<h2 id="teammembership">TeamMembership</h2>

```rust
pub enum TeamMembership {
    /// User has been invited to the team.
    Invited,
    /// User has accepted the team invitation.
    Accepted,
    /// One this version doesn't know.
    Other(u64),
}
```

Whether someone has accepted.

<h3 id="teammembership-code">TeamMembership.code</h3>

```rust
pub fn TeamMembership.code(x: TeamMembership) -> u64
```

How Discord writes it.

<h3 id="teammembership-from-code">TeamMembership.from_code</h3>

```rust
pub fn TeamMembership.from_code(x: u64) -> TeamMembership
```

Reads what Discord writes.

<h2 id="teamrole">TeamRole</h2>

```rust
pub enum TeamRole {
    /// Admins have similar access as owners, except they cannot take destructive actions on the
    /// team or team-owned apps.
    Admin,
    /// Developers can access information about team-owned apps, like the client secret or public
    /// key.
    Developer,
    /// Read-only members can access information about a team and any team-owned apps.
    ReadOnly,
    /// One this version doesn't know.
    Other(str),
}
```

What someone may do with a team's apps.

<h3 id="teamrole-code">TeamRole.code</h3>

```rust
pub fn TeamRole.code(x: TeamRole) -> str
```

How Discord writes it.

<h3 id="teamrole-from-code">TeamRole.from_code</h3>

```rust
pub fn TeamRole.from_code(x: str) -> TeamRole
```

Reads what Discord writes.

<h2 id="verificationlevel">VerificationLevel</h2>

```rust
pub enum VerificationLevel {
    /// Unrestricted.
    None,
    /// Must have verified email on account.
    Low,
    /// Must be registered on Discord for longer than 5 minutes.
    Medium,
    /// Must be a member of the server for longer than 10 minutes.
    High,
    /// Must have a verified phone number.
    VeryHigh,
    /// One this version doesn't know.
    Other(u64),
}
```

How much new members must have proved.

<h3 id="verificationlevel-code">VerificationLevel.code</h3>

```rust
pub fn VerificationLevel.code(x: VerificationLevel) -> u64
```

How Discord writes it.

<h3 id="verificationlevel-from-code">VerificationLevel.from_code</h3>

```rust
pub fn VerificationLevel.from_code(x: u64) -> VerificationLevel
```

Reads what Discord writes.

<h2 id="videoquality">VideoQuality</h2>

```rust
pub enum VideoQuality {
    /// Discord chooses the quality for optimal performance.
    Auto,
    /// 720p.
    Full,
    /// One this version doesn't know.
    Other(u64),
}
```

How a voice channel shows cameras.

<h3 id="videoquality-code">VideoQuality.code</h3>

```rust
pub fn VideoQuality.code(x: VideoQuality) -> u64
```

How Discord writes it.

<h3 id="videoquality-from-code">VideoQuality.from_code</h3>

```rust
pub fn VideoQuality.from_code(x: u64) -> VideoQuality
```

Reads what Discord writes.

<h2 id="webhookeventtype">WebhookEventType</h2>

```rust
pub enum WebhookEventType {
    /// User started typing in a channel.
    TypingStart,
    /// Invite to a channel was created.
    InviteCreate,
    /// Invite to a channel was deleted.
    InviteDelete,
    /// Guild channel webhook was created, updated, or deleted.
    WebhooksUpdate,
    /// New guild channel created.
    ChannelCreate,
    /// Voice channel status was updated.
    VoiceChannelStatusUpdate,
    /// Channel was updated.
    ChannelUpdate,
    /// Channel was deleted.
    ChannelDelete,
    /// Message was pinned or unpinned.
    ChannelPinsUpdate,
    /// Thread created, also sent when being added to a private thread.
    ThreadCreate,
    /// Thread was updated.
    ThreadUpdate,
    /// Thread was deleted.
    ThreadDelete,
    /// Sent when gaining access to a channel, contains all active threads in that channel.
    ThreadListSync,
    /// Thread member for the current user was updated.
    ThreadMemberUpdate,
    /// Some user(s) were added to or removed from a thread.
    ThreadMembersUpdate,
    /// Lazy-load for unavailable guild, guild became available, or user joined a new guild.
    GuildCreate,
    /// Guild was updated.
    GuildUpdate,
    /// Guild became unavailable, or user left/was removed from a guild.
    GuildDelete,
    /// Guild emojis were updated.
    GuildEmojisUpdate,
    /// Guild stickers were updated.
    GuildStickersUpdate,
    /// Guild integration was updated.
    GuildIntegrationsUpdate,
    /// New user joined a guild.
    GuildMemberAdd,
    /// Guild member was updated.
    GuildMemberUpdate,
    /// User was removed from a guild.
    GuildMemberRemove,
    /// User was banned from a guild.
    GuildBanAdd,
    /// User was unbanned from a guild.
    GuildBanRemove,
    /// Guild role was created.
    GuildRoleCreate,
    /// Guild role was updated.
    GuildRoleUpdate,
    /// Guild role was deleted.
    GuildRoleDelete,
    /// Response to Request Guild Members.
    GuildMembersChunk,
    /// Message was created.
    MessageCreate,
    /// Message was edited.
    MessageUpdate,
    /// Message was deleted.
    MessageDelete,
    /// Multiple messages were deleted at once.
    MessageDeleteBulk,
    /// User reacted to a message.
    MessageReactionAdd,
    /// User removed a reaction from a message.
    MessageReactionRemove,
    /// All reactions were explicitly removed from a message.
    MessageReactionRemoveAll,
    /// All reactions for a given emoji were explicitly removed from a message.
    MessageReactionRemoveEmoji,
    /// Properties about the user changed.
    UserUpdate,
    /// Entitlement was created.
    EntitlementCreate,
    /// Entitlement was updated.
    EntitlementUpdate,
    /// Entitlement was deleted.
    EntitlementDelete,
    /// Contains the initial state information.
    Ready,
    /// Response to Resume.
    Resumed,
    /// User was updated.
    PresenceUpdate,
    /// Someone joined, left, or moved a voice channel.
    VoiceStateUpdate,
    /// Guild's voice server was updated.
    VoiceServerUpdate,
    /// Sent when a message is created in a lobby.
    LobbyMessageCreate,
    /// Sent when a message is updated in a lobby.
    LobbyMessageUpdate,
    /// Sent when a message is deleted from a lobby.
    LobbyMessageDelete,
    /// Sent when a direct message is created during an active Social SDK session.
    GameDirectMessageCreate,
    /// Sent when a direct message is deleted during an active Social SDK session.
    GameDirectMessageDelete,
    /// Sent when a direct message is updated during an active Social SDK session.
    GameDirectMessageUpdate,
    /// User used an interaction, such as an Application Command.
    InteractionCreate,
    /// Guild integration was created.
    IntegrationCreate,
    /// Guild integration was updated.
    IntegrationUpdate,
    /// Guild integration was deleted.
    IntegrationDelete,
    /// Application command permission was updated.
    ApplicationCommandPermissionsUpdate,
    /// Sent when an app was authorized by a user to a server or their account.
    ApplicationAuthorized,
    /// Sent when an app was deauthorized by a user.
    ApplicationDeauthorized,
    /// Stage instance was created.
    StageInstanceCreate,
    /// Stage instance was updated.
    StageInstanceUpdate,
    /// Stage instance was deleted or closed.
    StageInstanceDelete,
    /// A guild audit log entry was created.
    GuildAuditLogEntryCreate,
    /// Guild scheduled event was created.
    GuildScheduledEventCreate,
    /// Guild scheduled event was updated.
    GuildScheduledEventUpdate,
    /// Guild scheduled event was deleted.
    GuildScheduledEventDelete,
    /// User subscribed to a guild scheduled event.
    GuildScheduledEventUserAdd,
    /// User unsubscribed from a guild scheduled event.
    GuildScheduledEventUserRemove,
    /// Auto Moderation rule was created.
    AutoModerationRuleCreate,
    /// Auto Moderation rule was updated.
    AutoModerationRuleUpdate,
    /// Auto Moderation rule was deleted.
    AutoModerationRuleDelete,
    /// Auto Moderation rule was triggered and an action was executed (.e.g. a message was blocked).
    AutoModerationActionExecution,
    GuildSoundboardSoundsUpdate,
    GuildSoundboardSoundCreate,
    GuildSoundboardSoundUpdate,
    GuildSoundboardSoundDelete,
    /// User was added to a Quest (currently unavailable).
    QuestUserEnrollment,
    RateLimited,
    /// One this version doesn't know.
    Other(str),
}
```

An event that Discord sends to an address of the app.

<h3 id="webhookeventtype-code">WebhookEventType.code</h3>

```rust
pub fn WebhookEventType.code(x: WebhookEventType) -> str
```

How Discord writes it.

<h3 id="webhookeventtype-from-code">WebhookEventType.from_code</h3>

```rust
pub fn WebhookEventType.from_code(x: str) -> WebhookEventType
```

Reads what Discord writes.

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

<h3 id="webhooktype-code">WebhookType.code</h3>

```rust
pub fn WebhookType.code(x: WebhookType) -> u64
```

How Discord writes it.

<h3 id="webhooktype-from-code">WebhookType.from_code</h3>

```rust
pub fn WebhookType.from_code(x: u64) -> WebhookType
```

Reads what Discord writes.

<h2 id="weekday">Weekday</h2>

```rust
pub enum Weekday {
    Monday,
    Tuesday,
    Wednesday,
    Thursday,
    Friday,
    Saturday,
    Sunday,
    /// One this version doesn't know.
    Other(u64),
}
```

A day of the week.

<h3 id="weekday-code">Weekday.code</h3>

```rust
pub fn Weekday.code(x: Weekday) -> u64
```

How Discord writes it.

<h3 id="weekday-from-code">Weekday.from_code</h3>

```rust
pub fn Weekday.from_code(x: u64) -> Weekday
```

Reads what Discord writes.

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

<h2 id="guildmember">GuildMember</h2>

```rust
pub struct GuildMember {
    pub guild_id: GuildId,
    pub member: Member,
}
```

A member and their server.

<h2 id="event">Event</h2>

```rust
pub enum Event {
    /// A shard has connected. Its servers follow as Event.GuildCreate.
    Ready(Ready),
    /// A shard is back after a broken connection, and has caught up on what it missed.
    Resumed { shard: u64 },
    /// A shard lost its connection. It reconnects by itself, and resumes if it can.
    Disconnected { shard: u64, reason: str },
    /// Discord ignored a gateway command because there were too many.
    RateLimited(GatewayRateLimit),
    ApplicationCommandPermissionsUpdate(CommandPermissions),
    AutoModerationRuleCreate(AutoModerationRule),
    AutoModerationRuleUpdate(AutoModerationRule),
    AutoModerationRuleDelete(AutoModerationRule),
    AutoModerationActionExecution(AutoModerationExecution),
    ChannelCreate(Channel),
    ChannelUpdate(Channel),
    ChannelDelete(Channel),
    ChannelInfo(ChannelInfo),
    ChannelPinsUpdate(ChannelPins),
    ThreadCreate(Channel),
    ThreadUpdate(Channel),
    /// Only the ids and the type are set.
    ThreadDelete(Channel),
    ThreadListSync(ThreadListSync),
    /// The bot itself joined a thread, or its settings there changed.
    ThreadMemberUpdate(ThreadMember),
    ThreadMembersUpdate(ThreadMembersUpdate),
    EntitlementCreate(Entitlement),
    EntitlementUpdate(Entitlement),
    EntitlementDelete(Entitlement),
    /// The bot joined a server, or a server it is in became available. After connecting there is
    /// one for each.
    GuildCreate(GuildCreate),
    GuildUpdate(Guild),
    /// The bot left a server, or was removed from it. With `unavailable` it is only an outage.
    GuildDelete(Guild),
    /// Someone changed something in a server. Needs the `ViewAuditLog` permission.
    GuildAuditLogEntryCreate(AuditLogEntry),
    GuildBanAdd(GuildUser),
    GuildBanRemove(GuildUser),
    /// All of the server's emojis, after a change.
    GuildEmojisUpdate(GuildEmojis),
    GuildStickersUpdate(GuildStickers),
    GuildIntegrationsUpdate(OnlyGuild),
    GuildMemberAdd(GuildMember),
    GuildMemberRemove(GuildUser),
    GuildMemberUpdate(GuildMember),
    GuildMembersChunk(GuildMembersChunk),
    GuildRoleCreate(GuildRole),
    GuildRoleUpdate(GuildRole),
    GuildRoleDelete(GuildRoleDelete),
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
    IntegrationCreate(Integration),
    IntegrationUpdate(Integration),
    IntegrationDelete(IntegrationDelete),
    InteractionCreate(Interaction),
    InviteCreate(InviteCreate),
    InviteDelete(InviteDelete),
    MessageCreate(Message),
    MessageUpdate(Message),
    MessageDelete(MessageDelete),
    MessageDeleteBulk(MessageDeleteBulk),
    MessageReactionAdd(MessageReaction),
    MessageReactionRemove(MessageReaction),
    MessageReactionRemoveAll(MessageReactionRemoveAll),
    MessageReactionRemoveEmoji(MessageReactionRemoveEmoji),
    PresenceUpdate(PresenceUpdate),
    StageInstanceCreate(StageInstance),
    StageInstanceUpdate(StageInstance),
    StageInstanceDelete(StageInstance),
    SubscriptionCreate(Subscription),
    SubscriptionUpdate(Subscription),
    SubscriptionDelete(Subscription),
    TypingStart(TypingStart),
    /// The bot itself changed.
    UserUpdate(User),
    VoiceChannelEffectSend(VoiceChannelEffect),
    VoiceChannelStartTimeUpdate(VoiceChannelInfo),
    VoiceChannelStatusUpdate(VoiceChannelInfo),
    /// Someone joined, left or moved between voice channels, or muted themselves.
    VoiceStateUpdate(VoiceState),
    VoiceServerUpdate(VoiceServerUpdate),
    /// A channel's webhooks changed. Discord doesn't say how.
    WebhooksUpdate(WebhooksUpdate),
    MessagePollVoteAdd(PollVote),
    MessagePollVoteRemove(PollVote),
    /// An event this version doesn't know, with Discord's name for it and its JSON.
    Other { name: str, json: str },
    /// An event that didn't look as documented. It is reported instead of being dropped silently.
    Malformed { name: str, reason: str },
}
```

Something that happened.

The names are Discord's. Match the ones you need and end with `_ => ()`, or name them in an enum
with `Events`.

<h3 id="event-from-json">Event.from_json</h3>

```rust
pub fn Event.from_json(name: str, json: [u8]) -> Event
```

Reads the event that Discord calls `name`. Never fails: see `Event.Other` and
`Event.Malformed`.

<h3 id="event-name">Event.name</h3>

```rust
pub fn Event.name(e: Event) -> str
```

Discord's dispatch name. Formatting an event never prints its payload or tokens.

<h2 id="intents-for">intents_for</h2>

```rust
pub fn intents_for(event: str) -> Vec<Intent>
```

The intents that bring an event, by Discord's name for it. Empty if it always arrives.

<h2 id="activityflag">ActivityFlag</h2>

```rust
pub enum ActivityFlag {
    Instance,
    Join,
    Spectate,
    JoinRequest,
    Sync,
    Play,
    PartyPrivacyFriends,
    PartyPrivacyVoiceChannel,
    Embedded,
}
```

One of the [`ActivityFlags`](#activityflags).

<h3 id="activityflag-bit">ActivityFlag.bit</h3>

```rust
pub fn ActivityFlag.bit(x: ActivityFlag) -> u64
```

Its place in the set, from 0.

<h2 id="activityflags">ActivityFlags</h2>

```rust
pub struct ActivityFlags { pub bits: u64 = 0 }
```

A set of [`ActivityFlag`](#activityflag)s. Bits this version doesn't know are kept.

<h3 id="activityflags-of">ActivityFlags.of</h3>

```rust
pub fn ActivityFlags.of(list: Vec<ActivityFlag>) -> ActivityFlags
```

The set with these flags.

<h3 id="activityflags-contains">ActivityFlags.contains</h3>

```rust
pub fn ActivityFlags.contains(set: ActivityFlags, x: ActivityFlag) -> bool
```

True if the flag is set.

<h3 id="activityflags-with">ActivityFlags.with</h3>

```rust
pub fn ActivityFlags.with(set: ActivityFlags, x: ActivityFlag) -> ActivityFlags
```

The set with one more flag.

<h3 id="activityflags-without">ActivityFlags.without</h3>

```rust
pub fn ActivityFlags.without(set: ActivityFlags, x: ActivityFlag) -> ActivityFlags
```

The set without a flag.

<h2 id="applicationflag">ApplicationFlag</h2>

```rust
pub enum ApplicationFlag {
    ApplicationAutoModerationRuleCreateBadge,
    GatewayPresence,
    GatewayPresenceLimited,
    GatewayGuildMembers,
    GatewayGuildMembersLimited,
    VerificationPendingGuildLimit,
    Embedded,
    GatewayMessageContent,
    GatewayMessageContentLimited,
    ApplicationCommandBadge,
}
```

One of the [`ApplicationFlags`](#applicationflags).

<h3 id="applicationflag-bit">ApplicationFlag.bit</h3>

```rust
pub fn ApplicationFlag.bit(x: ApplicationFlag) -> u64
```

Its place in the set, from 0.

<h2 id="applicationflags">ApplicationFlags</h2>

```rust
pub struct ApplicationFlags { pub bits: u64 = 0 }
```

A set of [`ApplicationFlag`](#applicationflag)s. Bits this version doesn't know are kept.

<h3 id="applicationflags-of">ApplicationFlags.of</h3>

```rust
pub fn ApplicationFlags.of(list: Vec<ApplicationFlag>) -> ApplicationFlags
```

The set with these flags.

<h3 id="applicationflags-contains">ApplicationFlags.contains</h3>

```rust
pub fn ApplicationFlags.contains(set: ApplicationFlags, x: ApplicationFlag) -> bool
```

True if the flag is set.

<h3 id="applicationflags-with">ApplicationFlags.with</h3>

```rust
pub fn ApplicationFlags.with(set: ApplicationFlags, x: ApplicationFlag) -> ApplicationFlags
```

The set with one more flag.

<h3 id="applicationflags-without">ApplicationFlags.without</h3>

```rust
pub fn ApplicationFlags.without(set: ApplicationFlags, x: ApplicationFlag) -> ApplicationFlags
```

The set without a flag.

<h2 id="attachmentflag">AttachmentFlag</h2>

```rust
pub enum AttachmentFlag {
    IsClip,
    IsThumbnail,
    IsRemix,
    IsSpoiler,
    ContainsExplicitContent,
    IsAnimated,
    ContainsGoreContent,
    ContainsSelfHarmContent,
}
```

One of the [`AttachmentFlags`](#attachmentflags).

<h3 id="attachmentflag-bit">AttachmentFlag.bit</h3>

```rust
pub fn AttachmentFlag.bit(x: AttachmentFlag) -> u64
```

Its place in the set, from 0.

<h2 id="attachmentflags">AttachmentFlags</h2>

```rust
pub struct AttachmentFlags { pub bits: u64 = 0 }
```

A set of [`AttachmentFlag`](#attachmentflag)s. Bits this version doesn't know are kept.

<h3 id="attachmentflags-of">AttachmentFlags.of</h3>

```rust
pub fn AttachmentFlags.of(list: Vec<AttachmentFlag>) -> AttachmentFlags
```

The set with these flags.

<h3 id="attachmentflags-contains">AttachmentFlags.contains</h3>

```rust
pub fn AttachmentFlags.contains(set: AttachmentFlags, x: AttachmentFlag) -> bool
```

True if the flag is set.

<h3 id="attachmentflags-with">AttachmentFlags.with</h3>

```rust
pub fn AttachmentFlags.with(set: AttachmentFlags, x: AttachmentFlag) -> AttachmentFlags
```

The set with one more flag.

<h3 id="attachmentflags-without">AttachmentFlags.without</h3>

```rust
pub fn AttachmentFlags.without(set: AttachmentFlags, x: AttachmentFlag) -> AttachmentFlags
```

The set without a flag.

<h2 id="channelflag">ChannelFlag</h2>

```rust
pub enum ChannelFlag {
    Pinned,
    RequireTag,
    HideMediaDownloadOptions,
    ChannelObfuscated,
    IsSpoilerChannel,
}
```

One of the [`ChannelFlags`](#channelflags).

<h3 id="channelflag-bit">ChannelFlag.bit</h3>

```rust
pub fn ChannelFlag.bit(x: ChannelFlag) -> u64
```

Its place in the set, from 0.

<h2 id="channelflags">ChannelFlags</h2>

```rust
pub struct ChannelFlags { pub bits: u64 = 0 }
```

A set of [`ChannelFlag`](#channelflag)s. Bits this version doesn't know are kept.

<h3 id="channelflags-of">ChannelFlags.of</h3>

```rust
pub fn ChannelFlags.of(list: Vec<ChannelFlag>) -> ChannelFlags
```

The set with these flags.

<h3 id="channelflags-contains">ChannelFlags.contains</h3>

```rust
pub fn ChannelFlags.contains(set: ChannelFlags, x: ChannelFlag) -> bool
```

True if the flag is set.

<h3 id="channelflags-with">ChannelFlags.with</h3>

```rust
pub fn ChannelFlags.with(set: ChannelFlags, x: ChannelFlag) -> ChannelFlags
```

The set with one more flag.

<h3 id="channelflags-without">ChannelFlags.without</h3>

```rust
pub fn ChannelFlags.without(set: ChannelFlags, x: ChannelFlag) -> ChannelFlags
```

The set without a flag.

<h2 id="contentscanflag">ContentScanFlag</h2>

```rust
pub enum ContentScanFlag {
    IsExplicitContent,
    IsGoreContent,
    IsSelfHarmContent,
}
```

One of the [`ContentScanFlags`](#contentscanflags).

<h3 id="contentscanflag-bit">ContentScanFlag.bit</h3>

```rust
pub fn ContentScanFlag.bit(x: ContentScanFlag) -> u64
```

Its place in the set, from 0.

<h2 id="contentscanflags">ContentScanFlags</h2>

```rust
pub struct ContentScanFlags { pub bits: u64 = 0 }
```

A set of [`ContentScanFlag`](#contentscanflag)s. Bits this version doesn't know are kept.

<h3 id="contentscanflags-of">ContentScanFlags.of</h3>

```rust
pub fn ContentScanFlags.of(list: Vec<ContentScanFlag>) -> ContentScanFlags
```

The set with these flags.

<h3 id="contentscanflags-contains">ContentScanFlags.contains</h3>

```rust
pub fn ContentScanFlags.contains(set: ContentScanFlags, x: ContentScanFlag) -> bool
```

True if the flag is set.

<h3 id="contentscanflags-with">ContentScanFlags.with</h3>

```rust
pub fn ContentScanFlags.with(set: ContentScanFlags, x: ContentScanFlag) -> ContentScanFlags
```

The set with one more flag.

<h3 id="contentscanflags-without">ContentScanFlags.without</h3>

```rust
pub fn ContentScanFlags.without(set: ContentScanFlags, x: ContentScanFlag) -> ContentScanFlags
```

The set without a flag.

<h2 id="embedflag">EmbedFlag</h2>

```rust
pub enum EmbedFlag {
    ContainsExplicitContent,
    IsContentInventoryEntry,
    ContainsGoreContent,
    ContainsSelfHarmContent,
}
```

One of the [`EmbedFlags`](#embedflags).

<h3 id="embedflag-bit">EmbedFlag.bit</h3>

```rust
pub fn EmbedFlag.bit(x: EmbedFlag) -> u64
```

Its place in the set, from 0.

<h2 id="embedflags">EmbedFlags</h2>

```rust
pub struct EmbedFlags { pub bits: u64 = 0 }
```

A set of [`EmbedFlag`](#embedflag)s. Bits this version doesn't know are kept.

<h3 id="embedflags-of">EmbedFlags.of</h3>

```rust
pub fn EmbedFlags.of(list: Vec<EmbedFlag>) -> EmbedFlags
```

The set with these flags.

<h3 id="embedflags-contains">EmbedFlags.contains</h3>

```rust
pub fn EmbedFlags.contains(set: EmbedFlags, x: EmbedFlag) -> bool
```

True if the flag is set.

<h3 id="embedflags-with">EmbedFlags.with</h3>

```rust
pub fn EmbedFlags.with(set: EmbedFlags, x: EmbedFlag) -> EmbedFlags
```

The set with one more flag.

<h3 id="embedflags-without">EmbedFlags.without</h3>

```rust
pub fn EmbedFlags.without(set: EmbedFlags, x: EmbedFlag) -> EmbedFlags
```

The set without a flag.

<h2 id="embedmediaflag">EmbedMediaFlag</h2>

```rust
pub enum EmbedMediaFlag {
    IsAnimated,
}
```

One of the [`EmbedMediaFlags`](#embedmediaflags).

<h3 id="embedmediaflag-bit">EmbedMediaFlag.bit</h3>

```rust
pub fn EmbedMediaFlag.bit(x: EmbedMediaFlag) -> u64
```

Its place in the set, from 0.

<h2 id="embedmediaflags">EmbedMediaFlags</h2>

```rust
pub struct EmbedMediaFlags { pub bits: u64 = 0 }
```

A set of [`EmbedMediaFlag`](#embedmediaflag)s. Bits this version doesn't know are kept.

<h3 id="embedmediaflags-of">EmbedMediaFlags.of</h3>

```rust
pub fn EmbedMediaFlags.of(list: Vec<EmbedMediaFlag>) -> EmbedMediaFlags
```

The set with these flags.

<h3 id="embedmediaflags-contains">EmbedMediaFlags.contains</h3>

```rust
pub fn EmbedMediaFlags.contains(set: EmbedMediaFlags, x: EmbedMediaFlag) -> bool
```

True if the flag is set.

<h3 id="embedmediaflags-with">EmbedMediaFlags.with</h3>

```rust
pub fn EmbedMediaFlags.with(set: EmbedMediaFlags, x: EmbedMediaFlag) -> EmbedMediaFlags
```

The set with one more flag.

<h3 id="embedmediaflags-without">EmbedMediaFlags.without</h3>

```rust
pub fn EmbedMediaFlags.without(set: EmbedMediaFlags, x: EmbedMediaFlag) -> EmbedMediaFlags
```

The set without a flag.

<h2 id="intent">Intent</h2>

```rust
pub enum Intent {
    /// Servers, roles, channels and threads.
    Guilds,
    /// Members joining, leaving and changing. **Privileged:** turn it on in the Developer Portal.
    GuildMembers,
    /// Bans and audit log entries.
    GuildModeration,
    GuildExpressions,
    GuildIntegrations,
    GuildWebhooks,
    GuildInvites,
    GuildVoiceStates,
    /// Who is online. **Privileged:** turn it on in the Developer Portal.
    GuildPresences,
    /// Messages in servers.
    GuildMessages,
    GuildMessageReactions,
    GuildMessageTyping,
    DirectMessages,
    DirectMessageReactions,
    DirectMessageTyping,
    /// The text of messages. Without it, `content` is empty in most of them.
    /// **Privileged:** turn it on in the Developer Portal.
    MessageContent,
    GuildScheduledEvents,
    AutoModerationConfiguration,
    AutoModerationExecution,
    GuildMessagePolls,
    DirectMessagePolls,
}
```

A group of events. Ask only for the ones you use.

<h3 id="intent-is-privileged">Intent.is_privileged</h3>

```rust
pub fn Intent.is_privileged(x: Intent) -> bool
```

True if the intent has to be turned on in the Developer Portal first.

<h3 id="intent-bit">Intent.bit</h3>

```rust
pub fn Intent.bit(x: Intent) -> u64
```

Its place in the set, from 0.

<h2 id="inviteflag">InviteFlag</h2>

```rust
pub enum InviteFlag {
    IsGuestInvite,
}
```

One of the [`InviteFlags`](#inviteflags).

<h3 id="inviteflag-bit">InviteFlag.bit</h3>

```rust
pub fn InviteFlag.bit(x: InviteFlag) -> u64
```

Its place in the set, from 0.

<h2 id="inviteflags">InviteFlags</h2>

```rust
pub struct InviteFlags { pub bits: u64 = 0 }
```

A set of [`InviteFlag`](#inviteflag)s. Bits this version doesn't know are kept.

<h3 id="inviteflags-of">InviteFlags.of</h3>

```rust
pub fn InviteFlags.of(list: Vec<InviteFlag>) -> InviteFlags
```

The set with these flags.

<h3 id="inviteflags-contains">InviteFlags.contains</h3>

```rust
pub fn InviteFlags.contains(set: InviteFlags, x: InviteFlag) -> bool
```

True if the flag is set.

<h3 id="inviteflags-with">InviteFlags.with</h3>

```rust
pub fn InviteFlags.with(set: InviteFlags, x: InviteFlag) -> InviteFlags
```

The set with one more flag.

<h3 id="inviteflags-without">InviteFlags.without</h3>

```rust
pub fn InviteFlags.without(set: InviteFlags, x: InviteFlag) -> InviteFlags
```

The set without a flag.

<h2 id="lobbymemberflag">LobbyMemberFlag</h2>

```rust
pub enum LobbyMemberFlag {
    CanLinkLobby,
}
```

One of the [`LobbyMemberFlags`](#lobbymemberflags).

<h3 id="lobbymemberflag-bit">LobbyMemberFlag.bit</h3>

```rust
pub fn LobbyMemberFlag.bit(x: LobbyMemberFlag) -> u64
```

Its place in the set, from 0.

<h2 id="lobbymemberflags">LobbyMemberFlags</h2>

```rust
pub struct LobbyMemberFlags { pub bits: u64 = 0 }
```

A set of [`LobbyMemberFlag`](#lobbymemberflag)s. Bits this version doesn't know are kept.

<h3 id="lobbymemberflags-of">LobbyMemberFlags.of</h3>

```rust
pub fn LobbyMemberFlags.of(list: Vec<LobbyMemberFlag>) -> LobbyMemberFlags
```

The set with these flags.

<h3 id="lobbymemberflags-contains">LobbyMemberFlags.contains</h3>

```rust
pub fn LobbyMemberFlags.contains(set: LobbyMemberFlags, x: LobbyMemberFlag) -> bool
```

True if the flag is set.

<h3 id="lobbymemberflags-with">LobbyMemberFlags.with</h3>

```rust
pub fn LobbyMemberFlags.with(set: LobbyMemberFlags, x: LobbyMemberFlag) -> LobbyMemberFlags
```

The set with one more flag.

<h3 id="lobbymemberflags-without">LobbyMemberFlags.without</h3>

```rust
pub fn LobbyMemberFlags.without(set: LobbyMemberFlags, x: LobbyMemberFlag) -> LobbyMemberFlags
```

The set without a flag.

<h2 id="mediaflag">MediaFlag</h2>

```rust
pub enum MediaFlag {
    IsAnimated,
}
```

One of the [`MediaFlags`](#mediaflags).

<h3 id="mediaflag-bit">MediaFlag.bit</h3>

```rust
pub fn MediaFlag.bit(x: MediaFlag) -> u64
```

Its place in the set, from 0.

<h2 id="mediaflags">MediaFlags</h2>

```rust
pub struct MediaFlags { pub bits: u64 = 0 }
```

A set of [`MediaFlag`](#mediaflag)s. Bits this version doesn't know are kept.

<h3 id="mediaflags-of">MediaFlags.of</h3>

```rust
pub fn MediaFlags.of(list: Vec<MediaFlag>) -> MediaFlags
```

The set with these flags.

<h3 id="mediaflags-contains">MediaFlags.contains</h3>

```rust
pub fn MediaFlags.contains(set: MediaFlags, x: MediaFlag) -> bool
```

True if the flag is set.

<h3 id="mediaflags-with">MediaFlags.with</h3>

```rust
pub fn MediaFlags.with(set: MediaFlags, x: MediaFlag) -> MediaFlags
```

The set with one more flag.

<h3 id="mediaflags-without">MediaFlags.without</h3>

```rust
pub fn MediaFlags.without(set: MediaFlags, x: MediaFlag) -> MediaFlags
```

The set without a flag.

<h2 id="memberflag">MemberFlag</h2>

```rust
pub enum MemberFlag {
    DidRejoin,
    CompletedOnboarding,
    BypassesVerification,
    StartedOnboarding,
    IsGuest,
    StartedHomeActions,
    CompletedHomeActions,
    AutomodQuarantinedUsername,
    DmSettingsUpsellAcknowledged,
    AutomodQuarantinedGuildTag,
}
```

One of the [`MemberFlags`](#memberflags).

<h3 id="memberflag-bit">MemberFlag.bit</h3>

```rust
pub fn MemberFlag.bit(x: MemberFlag) -> u64
```

Its place in the set, from 0.

<h2 id="memberflags">MemberFlags</h2>

```rust
pub struct MemberFlags { pub bits: u64 = 0 }
```

A set of [`MemberFlag`](#memberflag)s. Bits this version doesn't know are kept.

<h3 id="memberflags-of">MemberFlags.of</h3>

```rust
pub fn MemberFlags.of(list: Vec<MemberFlag>) -> MemberFlags
```

The set with these flags.

<h3 id="memberflags-contains">MemberFlags.contains</h3>

```rust
pub fn MemberFlags.contains(set: MemberFlags, x: MemberFlag) -> bool
```

True if the flag is set.

<h3 id="memberflags-with">MemberFlags.with</h3>

```rust
pub fn MemberFlags.with(set: MemberFlags, x: MemberFlag) -> MemberFlags
```

The set with one more flag.

<h3 id="memberflags-without">MemberFlags.without</h3>

```rust
pub fn MemberFlags.without(set: MemberFlags, x: MemberFlag) -> MemberFlags
```

The set without a flag.

<h2 id="messageflag">MessageFlag</h2>

```rust
pub enum MessageFlag {
    Crossposted,
    IsCrosspost,
    SuppressEmbeds,
    SourceMessageDeleted,
    Urgent,
    HasThread,
    Ephemeral,
    Loading,
    FailedToMentionSomeRolesInThread,
    SuppressNotifications,
    IsVoiceMessage,
    HasSnapshot,
    IsComponentsV2,
}
```

One of the [`MessageFlags`](#messageflags).

<h3 id="messageflag-bit">MessageFlag.bit</h3>

```rust
pub fn MessageFlag.bit(x: MessageFlag) -> u64
```

Its place in the set, from 0.

<h2 id="messageflags">MessageFlags</h2>

```rust
pub struct MessageFlags { pub bits: u64 = 0 }
```

A set of [`MessageFlag`](#messageflag)s. Bits this version doesn't know are kept.

<h3 id="messageflags-of">MessageFlags.of</h3>

```rust
pub fn MessageFlags.of(list: Vec<MessageFlag>) -> MessageFlags
```

The set with these flags.

<h3 id="messageflags-contains">MessageFlags.contains</h3>

```rust
pub fn MessageFlags.contains(set: MessageFlags, x: MessageFlag) -> bool
```

True if the flag is set.

<h3 id="messageflags-with">MessageFlags.with</h3>

```rust
pub fn MessageFlags.with(set: MessageFlags, x: MessageFlag) -> MessageFlags
```

The set with one more flag.

<h3 id="messageflags-without">MessageFlags.without</h3>

```rust
pub fn MessageFlags.without(set: MessageFlags, x: MessageFlag) -> MessageFlags
```

The set without a flag.

<h2 id="permission">Permission</h2>

```rust
pub enum Permission {
    CreateInstantInvite,
    KickMembers,
    BanMembers,
    Administrator,
    ManageChannels,
    ManageGuild,
    AddReactions,
    ViewAuditLog,
    PrioritySpeaker,
    Stream,
    ViewChannel,
    SendMessages,
    SendTtsMessages,
    ManageMessages,
    EmbedLinks,
    AttachFiles,
    ReadMessageHistory,
    MentionEveryone,
    UseExternalEmojis,
    ViewGuildInsights,
    Connect,
    Speak,
    MuteMembers,
    DeafenMembers,
    MoveMembers,
    UseVad,
    ChangeNickname,
    ManageNicknames,
    ManageRoles,
    ManageWebhooks,
    ManageGuildExpressions,
    UseApplicationCommands,
    RequestToSpeak,
    ManageEvents,
    ManageThreads,
    CreatePublicThreads,
    CreatePrivateThreads,
    UseExternalStickers,
    SendMessagesInThreads,
    UseEmbeddedActivities,
    ModerateMembers,
    ViewCreatorMonetizationAnalytics,
    UseSoundboard,
    CreateGuildExpressions,
    CreateEvents,
    UseExternalSounds,
    SendVoiceMessages,
    SetVoiceChannelStatus,
    SendPolls,
    UseExternalApps,
    PinMessages,
    BypassSlowmode,
}
```

One permission.

<h3 id="permission-bit">Permission.bit</h3>

```rust
pub fn Permission.bit(x: Permission) -> u64
```

Its place in the set, from 0.

<h3 id="permission-label">Permission.label</h3>

```rust
pub fn Permission.label(p: Permission) -> str
```

The permission as Discord's settings write it, such as `Ban Members`.

<h2 id="roleflag">RoleFlag</h2>

```rust
pub enum RoleFlag {
    InPrompt,
}
```

One of the [`RoleFlags`](#roleflags).

<h3 id="roleflag-bit">RoleFlag.bit</h3>

```rust
pub fn RoleFlag.bit(x: RoleFlag) -> u64
```

Its place in the set, from 0.

<h2 id="roleflags">RoleFlags</h2>

```rust
pub struct RoleFlags { pub bits: u64 = 0 }
```

A set of [`RoleFlag`](#roleflag)s. Bits this version doesn't know are kept.

<h3 id="roleflags-of">RoleFlags.of</h3>

```rust
pub fn RoleFlags.of(list: Vec<RoleFlag>) -> RoleFlags
```

The set with these flags.

<h3 id="roleflags-contains">RoleFlags.contains</h3>

```rust
pub fn RoleFlags.contains(set: RoleFlags, x: RoleFlag) -> bool
```

True if the flag is set.

<h3 id="roleflags-with">RoleFlags.with</h3>

```rust
pub fn RoleFlags.with(set: RoleFlags, x: RoleFlag) -> RoleFlags
```

The set with one more flag.

<h3 id="roleflags-without">RoleFlags.without</h3>

```rust
pub fn RoleFlags.without(set: RoleFlags, x: RoleFlag) -> RoleFlags
```

The set without a flag.

<h2 id="skuflag">SkuFlag</h2>

```rust
pub enum SkuFlag {
    Available,
    GuildSubscription,
    UserSubscription,
}
```

One of the [`SkuFlags`](#skuflags).

<h3 id="skuflag-bit">SkuFlag.bit</h3>

```rust
pub fn SkuFlag.bit(x: SkuFlag) -> u64
```

Its place in the set, from 0.

<h2 id="skuflags">SkuFlags</h2>

```rust
pub struct SkuFlags { pub bits: u64 = 0 }
```

A set of [`SkuFlag`](#skuflag)s. Bits this version doesn't know are kept.

<h3 id="skuflags-of">SkuFlags.of</h3>

```rust
pub fn SkuFlags.of(list: Vec<SkuFlag>) -> SkuFlags
```

The set with these flags.

<h3 id="skuflags-contains">SkuFlags.contains</h3>

```rust
pub fn SkuFlags.contains(set: SkuFlags, x: SkuFlag) -> bool
```

True if the flag is set.

<h3 id="skuflags-with">SkuFlags.with</h3>

```rust
pub fn SkuFlags.with(set: SkuFlags, x: SkuFlag) -> SkuFlags
```

The set with one more flag.

<h3 id="skuflags-without">SkuFlags.without</h3>

```rust
pub fn SkuFlags.without(set: SkuFlags, x: SkuFlag) -> SkuFlags
```

The set without a flag.

<h2 id="systemchannelflag">SystemChannelFlag</h2>

```rust
pub enum SystemChannelFlag {
    SuppressJoinNotifications,
    SuppressPremiumSubscriptions,
    SuppressGuildReminderNotifications,
    SuppressJoinNotificationReplies,
    SuppressRoleSubscriptionPurchaseNotifications,
    SuppressRoleSubscriptionPurchaseNotificationReplies,
}
```

One of the [`SystemChannelFlags`](#systemchannelflags).

<h3 id="systemchannelflag-bit">SystemChannelFlag.bit</h3>

```rust
pub fn SystemChannelFlag.bit(x: SystemChannelFlag) -> u64
```

Its place in the set, from 0.

<h2 id="systemchannelflags">SystemChannelFlags</h2>

```rust
pub struct SystemChannelFlags { pub bits: u64 = 0 }
```

A set of [`SystemChannelFlag`](#systemchannelflag)s. Bits this version doesn't know are kept.

<h3 id="systemchannelflags-of">SystemChannelFlags.of</h3>

```rust
pub fn SystemChannelFlags.of(list: Vec<SystemChannelFlag>) -> SystemChannelFlags
```

The set with these flags.

<h3 id="systemchannelflags-contains">SystemChannelFlags.contains</h3>

```rust
pub fn SystemChannelFlags.contains(set: SystemChannelFlags, x: SystemChannelFlag) -> bool
```

True if the flag is set.

<h3 id="systemchannelflags-with">SystemChannelFlags.with</h3>

```rust
pub fn SystemChannelFlags.with(set: SystemChannelFlags, x: SystemChannelFlag) -> SystemChannelFlags
```

The set with one more flag.

<h3 id="systemchannelflags-without">SystemChannelFlags.without</h3>

```rust
pub fn SystemChannelFlags.without(set: SystemChannelFlags, x: SystemChannelFlag) -> SystemChannelFlags
```

The set without a flag.

<h2 id="userflag">UserFlag</h2>

```rust
pub enum UserFlag {
    Staff,
    Partner,
    Hypesquad,
    BugHunterLevel1,
    HypesquadOnlineHouse1,
    HypesquadOnlineHouse2,
    HypesquadOnlineHouse3,
    PremiumEarlySupporter,
    TeamPseudoUser,
    BugHunterLevel2,
    VerifiedBot,
    VerifiedDeveloper,
    CertifiedModerator,
    BotHttpInteractions,
}
```

One of the [`UserFlags`](#userflags).

<h3 id="userflag-bit">UserFlag.bit</h3>

```rust
pub fn UserFlag.bit(x: UserFlag) -> u64
```

Its place in the set, from 0.

<h2 id="userflags">UserFlags</h2>

```rust
pub struct UserFlags { pub bits: u64 = 0 }
```

A set of [`UserFlag`](#userflag)s. Bits this version doesn't know are kept.

<h3 id="userflags-of">UserFlags.of</h3>

```rust
pub fn UserFlags.of(list: Vec<UserFlag>) -> UserFlags
```

The set with these flags.

<h3 id="userflags-contains">UserFlags.contains</h3>

```rust
pub fn UserFlags.contains(set: UserFlags, x: UserFlag) -> bool
```

True if the flag is set.

<h3 id="userflags-with">UserFlags.with</h3>

```rust
pub fn UserFlags.with(set: UserFlags, x: UserFlag) -> UserFlags
```

The set with one more flag.

<h3 id="userflags-without">UserFlags.without</h3>

```rust
pub fn UserFlags.without(set: UserFlags, x: UserFlag) -> UserFlags
```

The set without a flag.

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

<h2 id="widget-image-url">widget_image_url</h2>

```rust
pub fn widget_image_url(guild: GuildId, style: str = "shield") -> str
```

The address of the picture that shows a server's widget. `style` is `shield`, or `banner1` to
`banner4`.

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

<h2 id="lobbyid">LobbyId</h2>

```rust
pub struct LobbyId {}  // private fields
```

The id of a lobby.

<h3 id="lobbyid-new">LobbyId.new</h3>

```rust
pub fn LobbyId.new(raw: u64) -> LobbyId
```

Makes the id from its number.

<h3 id="lobbyid-from-str">LobbyId.from_str</h3>

```rust
pub fn LobbyId.from_str(text: str) -> LobbyId fails { std.Malformed }
```

Reads decimal digits, as Discord writes ids.

<h3 id="lobbyid-get">LobbyId.get</h3>

```rust
pub fn LobbyId.get(x: LobbyId) -> u64
```

The id as a number.

<h3 id="lobbyid-created-at">LobbyId.created_at</h3>

```rust
pub fn LobbyId.created_at(x: LobbyId) -> std.time.Timestamp
```

When the thing was made.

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

<h2 id="status">Status</h2>

```rust
pub enum Status { Online, Idle, DoNotDisturb, Invisible }
```

The dot next to a user's name.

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

<h2 id="onlyuserid">OnlyUserId</h2>

```rust
pub struct OnlyUserId { pub id: UserId }
```

A user of whom Discord only sends the id for sure.

<h2 id="activitiesattachment">ActivitiesAttachment</h2>

```rust
pub struct ActivitiesAttachment {
    pub attachment: Attachment,
}
```

The picture that `discord.rest.Client.upload_application_attachment` has uploaded.

<h2 id="activity">Activity</h2>

```rust
pub struct Activity {
    pub name: str = "",
    pub kind: ActivityType = .Playing,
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
    pub flags: ActivityFlags = ActivityFlags {},
    /// The labels.
    pub buttons: Vec<str> = [],
    /// What the member list shows.
    pub status_display_type: Option<ActivityDisplay> = .None,
    pub details_url: Option<str> = .None,
    pub state_url: Option<str> = .None,
}
```

Something a user is doing.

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

<h2 id="activityinstance">ActivityInstance</h2>

```rust
pub struct ActivityInstance {
    pub application_id: ApplicationId,
    pub instance_id: str = "",
    pub launch_id: Snowflake,
    pub location: ActivityLocation,
    pub users: Vec<UserId> = [],
}
```

A running activity of the app.

<h2 id="activitylocation">ActivityLocation</h2>

```rust
pub struct ActivityLocation {
    pub id: str = "",
    /// `gc` in a server, `pc` in a direct message.
    pub kind: ActivityLocationKind = .Other(""),
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
}
```

Where an activity runs.

<h2 id="activityparty">ActivityParty</h2>

```rust
pub struct ActivityParty {
    pub id: Option<str> = .None,
    /// How many there are, and how many there can be.
    pub size: Vec<u64> = [],
}
```

How many are in someone's group.

<h2 id="activitysecrets">ActivitySecrets</h2>

```rust
pub struct ActivitySecrets {
    pub join: Option<str> = .None,
    pub spectate: Option<str> = .None,
    pub instance: Option<str> = .None,
}
```

What others need to join or watch.

<h2 id="activitytimestamps">ActivityTimestamps</h2>

```rust
pub struct ActivityTimestamps {
    pub start: Option<u64> = .None,
    pub end: Option<u64> = .None,
}
```

Milliseconds since 1970.

<h2 id="addlobbymember">AddLobbyMember</h2>

```rust
pub struct AddLobbyMember {
    pub metadata: Option<Map<str, str>> = .None,
    pub flags: Option<LobbyMemberFlags> = .None,
    pub additional_name: Option<str> = .None,
}
```

What to remember about a member of a lobby.

<h2 id="allowedmentions">AllowedMentions</h2>

```rust
pub struct AllowedMentions {
    /// Kinds of mention to look for in the text: `users`, `roles` and `everyone`.
    pub parse: Vec<AllowedMentionType> = [.Users],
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
    pub flags: ApplicationFlags = ApplicationFlags {},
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
    pub event_webhooks_status: Option<EventWebhooksStatus> = .None,
    pub event_webhooks_types: Vec<WebhookEventType> = [],
    pub install_params: Option<InstallParams> = .None,
    /// By where the app is installed: `0` in servers, `1` for users.
    pub integration_types_config: Map<str, IntegrationTypeConfig> = Map.new(),
    pub custom_install_url: Option<str> = .None,
    pub kind: Option<ApplicationType> = .None,
    pub flags_new: ApplicationFlags = ApplicationFlags {},
    pub conjure_project_id: Option<Snowflake> = .None,
    pub max_participants: Option<u64> = .None,
    pub explicit_content_filter: Option<ApplicationContentFilter> = .None,
    pub eligible_oauth2_scopes: Vec<OAuth2Scope> = [],
}
```

An app.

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
    pub flags: Option<ApplicationFlags> = .None,
    pub event_webhooks_url: Option<str> = .None,
    pub event_webhooks_status: Option<EventWebhooksStatus> = .None,
    pub event_webhooks_types: Option<Vec<WebhookEventType>> = .None,
    pub team_id: Option<Option<Snowflake>> = .None,
    pub explicit_content_filter: Option<Option<ApplicationContentFilter>> = .None,
    pub max_participants: Option<Option<u64>> = .None,
    pub kind: Option<Option<ApplicationType>> = .None,
}
```

Changes to the app. `.None` leaves a part as it is.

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
    pub flags: AttachmentFlags = AttachmentFlags {},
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
    pub application: Option<Application> = .None,
    pub clip_created_at: Option<str> = .None,
    pub clip_participants: Vec<User> = [],
}
```

A file in a message.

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
    pub action_type: AuditLogAction = .Other(0),
    pub changes: Vec<AuditLogChange> = [],
    /// More about some actions, as JSON.
    pub options: str = "null",
    pub reason: Option<str> = .None,
}
```

One change.

<h2 id="authtoken">AuthToken</h2>

```rust
pub struct AuthToken {
    pub client_id: ApplicationId,
    pub client_secret: Option<Token> = .None,
    pub external_auth_token: Token,
    pub external_auth_type: AuthType,
}
```

A login of another service, to trade for a provisional account.

<h2 id="authunmerge">AuthUnmerge</h2>

```rust
pub struct AuthUnmerge {
    pub client_id: ApplicationId,
    pub client_secret: Option<Token> = .None,
    pub external_auth_token: Token,
    pub external_auth_type: AuthType,
}
```

A login of another service whose provisional account is separated again.

<h2 id="authorization">Authorization</h2>

```rust
pub struct Authorization {
    pub application: Application,
    pub scopes: Vec<OAuth2Scope> = [],
    /// ISO 8601.
    pub expires: str = "",
    pub user: Option<User> = .None,
}
```

What an access token belongs to.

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

<h2 id="automoderationexecution">AutoModerationExecution</h2>

```rust
pub struct AutoModerationExecution {
    pub guild_id: GuildId,
    pub action: AutoModerationAction,
    pub rule_id: AutoModerationRuleId,
    pub rule_trigger_type: AutoModerationTrigger = .Other(0),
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

<h2 id="automoderationfilter">AutoModerationFilter</h2>

```rust
pub struct AutoModerationFilter {
    /// Words, with `*` for any other letters: `cat*`, `*cat`, `*cat*`.
    pub keyword_filter: Vec<str> = [],
    /// Regular expressions, as in Rust.
    pub regex_patterns: Vec<str> = [],
    /// Discord's own lists of words.
    pub presets: Vec<AutoModerationPreset> = [],
    /// Words that are fine after all.
    pub allow_list: Vec<str> = [],
    /// Different users and roles that one message may mention.
    pub mention_total_limit: Option<u64> = .None,
    pub mention_raid_protection_enabled: Option<bool> = .None,
}
```

What a rule looks for. Which fields count depends on the trigger.

<h2 id="automoderationrule">AutoModerationRule</h2>

```rust
pub struct AutoModerationRule {
    pub id: AutoModerationRuleId,
    pub guild_id: GuildId,
    pub name: str = "",
    pub creator_id: UserId,
    /// When the rule is checked.
    pub event_type: AutoModerationEvent = .MessageSend,
    pub trigger_type: AutoModerationTrigger = .Other(0),
    pub trigger_metadata: AutoModerationFilter = AutoModerationFilter {},
    pub actions: Vec<AutoModerationAction> = [],
    pub enabled: bool = false,
    pub exempt_roles: Vec<RoleId> = [],
    pub exempt_channels: Vec<ChannelId> = [],
}
```

A rule.

<h2 id="automoderationruleoptions">AutoModerationRuleOptions</h2>

```rust
pub struct AutoModerationRuleOptions {
    pub name: Option<str> = .None,
    pub event_type: Option<AutoModerationEvent> = .None,
    pub trigger_type: Option<AutoModerationTrigger> = .None,
    pub trigger_metadata: Option<AutoModerationFilter> = .None,
    pub actions: Option<Vec<AutoModerationAction>> = .None,
    pub enabled: Option<bool> = .None,
    pub exempt_roles: Option<Vec<RoleId>> = .None,
    pub exempt_channels: Option<Vec<ChannelId>> = .None,
}
```

A rule to make, or changes to one. `.None` leaves a part as it is.

A new one needs `name`, `event_type`, `trigger_type` and `actions`. The trigger can't be changed
later.

<h2 id="avatardecoration">AvatarDecoration</h2>

```rust
pub struct AvatarDecoration {
    pub asset: str = "",
    pub sku_id: Option<SkuId> = .None,
}
```

The frame around an avatar.

<h2 id="ban">Ban</h2>

```rust
pub struct Ban {
    pub reason: Option<str> = .None,
    pub user: User,
}
```

A banned user, and why.

<h2 id="bulkban">BulkBan</h2>

```rust
pub struct BulkBan {
    pub banned_users: Vec<UserId> = [],
    pub failed_users: Vec<UserId> = [],
}
```

Which users of a list were banned.

<h2 id="channel">Channel</h2>

```rust
pub struct Channel {
    pub id: ChannelId,
    pub kind: ChannelType = .GuildText,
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
    /// See Channel.is_obfuscated.
    pub flags: ChannelFlags = ChannelFlags {},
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
    pub default_auto_archive_duration: Option<ArchiveAfter> = .None,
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
    pub video_quality_mode: Option<VideoQuality> = .None,
    /// The bot's own membership, if it is in the thread.
    pub member: Option<ThreadMember> = .None,
    /// Like `message_count`, but counts deleted ones too.
    pub total_message_sent: Option<u64> = .None,
    /// What new threads start with, in seconds.
    pub default_thread_rate_limit_per_user: Option<u64> = .None,
    /// Of forum posts.
    pub default_sort_order: Option<ForumSort> = .None,
    pub default_forum_layout: Option<ForumLayout> = .None,
    pub default_tag_setting: Option<str> = .None,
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

<h2 id="channelinfo">ChannelInfo</h2>

```rust
pub struct ChannelInfo {
    pub guild_id: GuildId,
    pub channels: Vec<VoiceChannelInfo> = [],
}
```

The answer to `request_channel_info`.

<h2 id="channelmention">ChannelMention</h2>

```rust
pub struct ChannelMention {
    pub id: ChannelId,
    pub guild_id: GuildId,
    pub kind: ChannelType = .GuildText,
    pub name: str = "",
}
```

A channel of another server that a message names.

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
    pub default_auto_archive_duration: Option<ArchiveAfter> = .None,
    /// Of forum posts.
    pub default_sort_order: Option<ForumSort> = .None,
    pub default_forum_layout: Option<ForumLayout> = .None,
    pub flags: Option<ChannelFlags> = .None,
    /// For threads, like the rest.
    pub archived: Option<bool> = .None,
    pub auto_archive_duration: Option<ArchiveAfter> = .None,
    pub locked: Option<bool> = .None,
    pub invitable: Option<bool> = .None,
    pub applied_tags: Option<Vec<ForumTagId>> = .None,
    /// For voice channels.
    pub video_quality_mode: Option<VideoQuality> = .None,
    /// What new threads start with, in seconds.
    pub default_thread_rate_limit_per_user: Option<u64> = .None,
    pub default_tag_setting: Option<Option<str>> = .None,
    pub icon: Option<Option<str>> = .None,
}
```

A channel to make, or changes to one or to a thread. `.None` leaves a part as it is, and
`.Some(.None)` removes it.

A new channel needs a `name`.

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

<h2 id="choice">Choice</h2>

```rust
pub struct Choice {
    pub name: str,
    pub value: ChoiceValue,
    pub name_localizations: Option<Map<str, str>> = .None,
    pub name_localized: Option<str> = .None,
}
```

A value to pick from, or a suggestion.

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

<h2 id="clienttheme">ClientTheme</h2>

```rust
pub struct ClientTheme {
    /// Up to five, such as `5865F2`.
    pub colors: Vec<str> = [],
    /// 0 to 360.
    pub gradient_angle: u64 = 0,
    /// How strong the colors are, 0 to 100.
    pub base_mix: u64 = 0,
    pub base_theme: Option<BaseTheme> = .None,
}
```

Colors for Discord's app that a message shares.

<h2 id="collectibles">Collectibles</h2>

```rust
pub struct Collectibles {
    pub nameplate: Option<Nameplate> = .None,
}
```

What someone has bought to decorate their name.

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
    /// Where it can be used. `.None` is everywhere the app is installed.
    pub contexts: Option<Vec<InteractionContextType>> = .None,
    /// Where the app must be installed. `.None` is as the app is set up.
    pub integration_types: Option<Vec<InstallType>> = .None,
    /// The name and description in other languages, such as `de`.
    pub name_localizations: Option<Map<str, str>> = .None,
    pub description_localizations: Option<Map<str, str>> = .None,
    pub nsfw: bool = false,
    /// Who answers a CommandType.PrimaryEntryPoint.
    pub handler: Option<CommandHandler> = .None,
    /// Set by Discord, like the rest.
    pub application_id: Option<ApplicationId> = .None,
    /// Set if it is only for one server.
    pub guild_id: Option<GuildId> = .None,
    /// Changes with the command.
    pub version: Option<Snowflake> = .None,
    pub name_localized: Option<str> = .None,
    pub description_localized: Option<str> = .None,
    pub dm_permission: Option<bool> = .None,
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
    pub kind: OptionType = .Other(0),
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
    pub name_localized: Option<str> = .None,
    pub description_localized: Option<str> = .None,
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

<h2 id="commandpermission">CommandPermission</h2>

```rust
pub struct CommandPermission {
    /// The role, user or channel.
    pub id: Snowflake,
    pub kind: CommandPermissionType,
    pub permission: bool,
}
```

Whether a role, user or channel may use a command.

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

<h2 id="connectedaccountguild">ConnectedAccountGuild</h2>

```rust
pub struct ConnectedAccountGuild {
    pub id: Snowflake,
    pub name: str = "",
    pub icon: Option<str> = .None,
}
```

The server of an integration.

<h2 id="connection">Connection</h2>

```rust
pub struct Connection {
    pub id: str = "",
    pub name: str = "",
    /// Such as `github`.
    pub kind: ConnectionType = .Other(""),
    pub verified: bool = false,
    pub revoked: bool = false,
    pub friend_sync: bool = false,
    pub show_activity: bool = false,
    pub two_way_link: bool = false,
    pub visibility: ConnectionVisibility = .None,
    pub integrations: Vec<Integration> = [],
}
```

An account that a user has linked.

<h2 id="contentscanmetadata">ContentScanMetadata</h2>

```rust
pub struct ContentScanMetadata {
    pub flags: ContentScanFlags = ContentScanFlags {},
}
```

What Discord found when it looked at a file.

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

<h2 id="defaultreaction">DefaultReaction</h2>

```rust
pub struct DefaultReaction {
    pub emoji_id: Option<EmojiId> = .None,
    pub emoji_name: Option<str> = .None,
}
```

The emoji that a forum suggests for posts.

<h2 id="defaultvalue">DefaultValue</h2>

```rust
pub struct DefaultValue {
    pub id: Snowflake,
    /// `user`, `role` or `channel`.
    pub kind: DefaultValueType,
}
```

Something that is picked from the start in an [`EntitySelect`](#entityselect).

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
    pub flags: Option<EmbedFlags> = .None,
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
    pub flags: Option<EmbedMediaFlags> = .None,
    pub is_animated: Option<bool> = .None,
}
```

A picture in an embed.

<h2 id="embedprovider">EmbedProvider</h2>

```rust
pub struct EmbedProvider {
    pub name: Option<str> = .None,
    pub url: Option<str> = .None,
}
```

The website that a link's preview is from.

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
    pub require_colons: bool = false,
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

<h2 id="entitlement">Entitlement</h2>

```rust
pub struct Entitlement {
    pub id: EntitlementId,
    pub sku_id: SkuId,
    pub application_id: ApplicationId,
    pub user_id: Option<UserId> = .None,
    pub guild_id: Option<GuildId> = .None,
    pub kind: EntitlementType = .ApplicationSubscription,
    pub deleted: bool = false,
    /// ISO 8601.
    pub starts_at: Option<str> = .None,
    pub ends_at: Option<str> = .None,
    /// For things that can be used up.
    pub consumed: bool = false,
    pub fulfilled_at: Option<str> = .None,
    pub fulfillment_status: Option<FulfillmentStatus> = .None,
    pub gifter_user_id: Option<UserId> = .None,
    pub parent_id: Option<EntitlementId> = .None,
}
```

Someone's right to something an app sells.

<h2 id="followedchannel">FollowedChannel</h2>

```rust
pub struct FollowedChannel {
    pub channel_id: ChannelId,
    pub webhook_id: WebhookId,
}
```

The messages of an announcement channel now also go to another channel, through this webhook.

<h2 id="formfield">FormField</h2>

```rust
pub struct FormField {
    /// Type of form field.
    pub field_type: FormFieldType = .Other(""),
    /// Label shown above field.
    pub label: Option<str> = .None,
    /// Optional helper text shown below label.
    pub description: Option<str> = .None,
    /// Whether applicant must fill in field.
    pub required: bool = false,
    /// Terms applicant must acknowledge.
    pub values: Vec<str> = [],
    /// Whether applicant accepted terms.
    pub response: str = "null",
    /// Placeholder text shown in empty input.
    pub placeholder: Option<str> = .None,
    /// Choices applicant can select from.
    pub choices: Vec<str> = [],
}
```

A question in a server's form for new members, with the answer.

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

<h2 id="forwardedmessage">ForwardedMessage</h2>

```rust
pub struct ForwardedMessage {
    pub content: str = "",
    /// ISO 8601.
    pub timestamp: str = "",
    pub attachments: Vec<Attachment> = [],
    pub embeds: Vec<Embed> = [],
    pub sticker_items: Vec<StickerItem> = [],
    pub kind: MessageType = .Default,
    pub mentions: Vec<User> = [],
    pub mention_roles: Vec<RoleId> = [],
    pub edited_timestamp: Option<str> = .None,
    pub flags: MessageFlags = MessageFlags {},
    pub components: Vec<Component> = [],
    pub stickers: Vec<Sticker> = [],
}
```

Discord doesn't say who wrote it.

<h2 id="gatewaybot">GatewayBot</h2>

```rust
pub struct GatewayBot {
    pub url: str = "",
    /// How many shards Discord recommends.
    pub shards: u64 = 0,
    pub session_start_limit: SessionStartLimit = SessionStartLimit {},
}
```

How Discord wants the bot to connect.

<h2 id="gatewayratelimit">GatewayRateLimit</h2>

```rust
pub struct GatewayRateLimit {
    /// 8 for member requests.
    pub opcode: u64 = 0,
    /// Seconds.
    pub retry_after: f64 = 0.0,
    pub meta: GatewayRateLimitMeta = GatewayRateLimitMeta {},
}
```

The bot asked for something too often.

<h2 id="gatewayratelimitmeta">GatewayRateLimitMeta</h2>

```rust
pub struct GatewayRateLimitMeta {
    pub guild_id: Option<GuildId> = .None,
    pub nonce: str = "",
}
```

Which request was refused.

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
    /// How much new members must have proved.
    pub verification_level: VerificationLevel = .None,
    pub nsfw_level: NsfwLevel = .Default,
    pub premium_tier: BoostLevel = .None,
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
    pub afk_timeout: AfkTimeout = .Other(0),
    pub default_message_notifications: NotificationLevel = .AllMessages,
    /// Whose pictures Discord scans.
    pub explicit_content_filter: ContentFilter = .Disabled,
    /// Whether moderators need two-factor authentication.
    pub mfa_level: MfaLevel = .None,
    /// Set if a bot made the server.
    pub application_id: Option<ApplicationId> = .None,
    /// Which system messages are off, as bits.
    pub system_channel_flags: SystemChannelFlags = SystemChannelFlags {},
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
    pub home_header: Option<str> = .None,
    pub region_: Option<str> = .None,
    pub premium_progress_bar_enabled_user_updated_at: Option<str> = .None,
    pub nsfw: Option<bool> = .None,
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

<h2 id="guildedit">GuildEdit</h2>

```rust
pub struct GuildEdit {
    pub name: Option<str> = .None,
    pub description: Option<Option<str>> = .None,
    /// From data_uri.
    pub icon: Option<Option<str>> = .None,
    pub banner: Option<Option<str>> = .None,
    pub splash: Option<Option<str>> = .None,
    pub verification_level: Option<VerificationLevel> = .None,
    pub default_message_notifications: Option<NotificationLevel> = .None,
    /// Whose pictures Discord scans.
    pub explicit_content_filter: Option<ContentFilter> = .None,
    pub afk_channel_id: Option<Option<ChannelId>> = .None,
    /// Seconds.
    pub afk_timeout: Option<AfkTimeout> = .None,
    pub system_channel_id: Option<Option<ChannelId>> = .None,
    pub system_channel_flags: Option<SystemChannelFlags> = .None,
    pub rules_channel_id: Option<Option<ChannelId>> = .None,
    pub public_updates_channel_id: Option<Option<ChannelId>> = .None,
    pub safety_alerts_channel_id: Option<Option<ChannelId>> = .None,
    pub preferred_locale: Option<str> = .None,
    /// All that should be on.
    pub features: Option<Vec<str>> = .None,
    pub premium_progress_bar_enabled: Option<bool> = .None,
    pub discovery_splash: Option<Option<str>> = .None,
    pub region_: Option<Option<str>> = .None,
    pub home_header: Option<Option<str>> = .None,
}
```

Changes to a server. `.None` leaves a part as it is, and `.Some(.None)` removes it.

<h2 id="guildemojis">GuildEmojis</h2>

```rust
pub struct GuildEmojis {
    pub guild_id: GuildId,
    pub emojis: Vec<Emoji> = [],
}
```

All emojis of a server.

<h2 id="guildjoinrequest">GuildJoinRequest</h2>

```rust
pub struct GuildJoinRequest {
    pub id: Snowflake,
    pub guild_id: GuildId,
    pub user_id: UserId,
    pub user: Option<User> = .None,
    pub created_at: str = "",
    pub application_status: JoinRequestStatus,
    pub reviewed_at: Option<str> = .None,
    pub rejection_reason: Option<str> = .None,
    pub actioned_by_user: Option<User> = .None,
    pub form_responses: Option<Vec<FormField>> = .None,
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
    pub home_header: Option<str> = .None,
}
```

A server as everyone can see it, if it can be discovered.

<h2 id="guildproductpurchase">GuildProductPurchase</h2>

```rust
pub struct GuildProductPurchase {
    pub listing_id: Snowflake,
    pub product_name: str = "",
}
```

Something bought in a server's shop.

<h2 id="guildrole">GuildRole</h2>

```rust
pub struct GuildRole {
    pub guild_id: GuildId,
    pub role: Role,
}
```

A role and its server.

<h2 id="guildroledelete">GuildRoleDelete</h2>

```rust
pub struct GuildRoleDelete {
    pub guild_id: GuildId,
    pub role_id: RoleId,
}
```

Which role was deleted.

<h2 id="guildsounds">GuildSounds</h2>

```rust
pub struct GuildSounds {
    pub guild_id: GuildId,
    pub soundboard_sounds: Vec<Sound> = [],
}
```

All sounds of a server.

<h2 id="guildstickers">GuildStickers</h2>

```rust
pub struct GuildStickers {
    pub guild_id: GuildId,
    pub stickers: Vec<Sticker> = [],
}
```

All stickers of a server.

<h2 id="guildtemplate">GuildTemplate</h2>

```rust
pub struct GuildTemplate {
    pub code: str = "",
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

<h2 id="guilduser">GuildUser</h2>

```rust
pub struct GuildUser {
    pub guild_id: GuildId,
    pub user: User,
}
```

A user and a server.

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

<h2 id="installparams">InstallParams</h2>

```rust
pub struct InstallParams {
    pub scopes: Vec<OAuth2Scope> = [],
    pub permissions: Permissions = Permissions {},
}
```

What the link that adds the app asks for.

<h2 id="integration">Integration</h2>

```rust
pub struct Integration {
    pub id: IntegrationId,
    /// Only in events.
    pub guild_id: Option<GuildId> = .None,
    pub name: str = "",
    /// `twitch`, `youtube`, `discord` or `guild_subscription`.
    pub kind: IntegrationType = .Other(""),
    pub enabled: bool = false,
    pub role_id: Option<RoleId> = .None,
    pub user: Option<User> = .None,
    pub account: IntegrationAccount = IntegrationAccount {},
    pub scopes: Vec<OAuth2Scope> = [],
    /// The app, if `kind` is `discord`.
    pub application: Option<Application> = .None,
    /// Only for Twitch and YouTube, like the rest.
    pub syncing: bool = false,
    pub enable_emoticons: bool = false,
    /// What happens to those who stop subscribing.
    pub expire_behavior: Option<ExpireBehavior> = .None,
    /// Days until then.
    pub expire_grace_period: Option<ExpireGracePeriod> = .None,
    /// ISO 8601.
    pub synced_at: Option<str> = .None,
    pub subscriber_count: Option<u64> = .None,
    pub revoked: bool = false,
    pub application_id: Option<ApplicationId> = .None,
    pub guild: Option<ConnectedAccountGuild> = .None,
}
```

An app, or a Twitch or YouTube account, that is connected to a server.

<h2 id="integrationaccount">IntegrationAccount</h2>

```rust
pub struct IntegrationAccount {
    pub id: str = "",
    pub name: str = "",
}
```

The account behind an integration.

<h2 id="integrationdelete">IntegrationDelete</h2>

```rust
pub struct IntegrationDelete {
    pub id: IntegrationId,
    pub guild_id: GuildId,
    pub application_id: Option<ApplicationId> = .None,
}
```

Which integration was removed.

<h2 id="integrationtypeconfig">IntegrationTypeConfig</h2>

```rust
pub struct IntegrationTypeConfig {
    pub oauth2_install_params: Option<InstallParams> = .None,
}
```

What the app asks for in one kind of installation.

<h2 id="interactionmetadata">InteractionMetadata</h2>

```rust
pub struct InteractionMetadata {
    pub id: InteractionId,
    pub user: Option<User> = .None,
    pub kind: InteractionType = .Other(0),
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
    pub triggering_interaction_metadata: Option<InteractionMetadata> = .None,
}
```

Who used which interaction to make the bot send a message.

<h2 id="invite">Invite</h2>

```rust
pub struct Invite {
    pub code: str = "",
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
    pub kind: InviteType = .Guild,
    /// What the invite opens in a voice channel.
    pub target_type: Option<InviteTargetType> = .None,
    pub target_application: Option<Application> = .None,
    pub flags: InviteFlags = InviteFlags {},
    pub is_contact: bool = false,
    pub guild_id: Option<GuildId> = .None,
    pub target_channel_id: Option<ChannelId> = .None,
    pub target_message_id: Option<MessageId> = .None,
    pub is_nickname_changeable: bool = false,
    pub friends_count: Option<i64> = .None,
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
    pub code: str = "",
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
    /// What the invite opens in a voice channel.
    pub target_type: Option<InviteTargetType> = .None,
    pub target_application: Option<Application> = .None,
    pub uses: u64 = 0,
}
```

Someone made an invite.

<h2 id="invitedelete">InviteDelete</h2>

```rust
pub struct InviteDelete {
    pub code: str = "",
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
}
```

Which invite was deleted.

<h2 id="invitetargetjob">InviteTargetJob</h2>

```rust
pub struct InviteTargetJob {
    pub status: TargetJobStatus,
    pub total_users: u64 = 0,
    pub processed_users: u64 = 0,
    pub created_at: Option<str> = .None,
    pub completed_at: Option<str> = .None,
    pub error_message: Option<str> = .None,
}
```

Progress of a target user upload. Status 1 is processing, 2 completed, 3 failed.

<h2 id="lobby">Lobby</h2>

```rust
pub struct Lobby {
    pub id: LobbyId,
    pub application_id: ApplicationId,
    pub metadata: Option<Map<str, str>> = .None,
    pub members: Vec<LobbyMember> = [],
    pub linked_channel: Option<Channel> = .None,
    pub flags: u64 = 0,
    pub override_event_webhooks_url: Option<str> = .None,
}
```

A group of players in a game, who can talk to each other.

<h2 id="lobbyedit">LobbyEdit</h2>

```rust
pub struct LobbyEdit {
    pub idle_timeout_seconds: Option<Option<u64>> = .None,
    pub metadata: Option<Option<Map<str, str>>> = .None,
    pub members: Option<Option<Vec<LobbyMemberOptions>>> = .None,
    pub flags: Option<Option<u64>> = .None,
    pub override_event_webhooks_url: Option<Option<str>> = .None,
    pub name: Option<Option<str>> = .None,
}
```

Changes to a lobby.

<h2 id="lobbyinvite">LobbyInvite</h2>

```rust
pub struct LobbyInvite {
    pub code: str = "",
}
```

An invite to the server of a lobby's channel.

<h2 id="lobbyjoin">LobbyJoin</h2>

```rust
pub struct LobbyJoin {
    pub idle_timeout_seconds: Option<u64> = .None,
    pub lobby_metadata: Option<Map<str, str>> = .None,
    pub member_metadata: Option<Map<str, str>> = .None,
    pub secret: str,
    pub flags: Option<u64> = .None,
    pub name: Option<str> = .None,
}
```

The lobby to join, or to make.

<h2 id="lobbylink">LobbyLink</h2>

```rust
pub struct LobbyLink {
    pub channel_id: Option<ChannelId> = .None,
}
```

The channel to link to a lobby. `.None` takes the link away.

<h2 id="lobbymember">LobbyMember</h2>

```rust
pub struct LobbyMember {
    pub id: UserId,
    pub metadata: Option<Map<str, str>> = .None,
    pub flags: LobbyMemberFlags = LobbyMemberFlags {},
    pub additional_name: Option<str> = .None,
}
```

A player in a lobby.

<h2 id="lobbymemberoptions">LobbyMemberOptions</h2>

```rust
pub struct LobbyMemberOptions {
    pub id: UserId,
    pub metadata: Option<Map<str, str>> = .None,
    pub flags: Option<LobbyMemberFlags> = .None,
    pub additional_name: Option<str> = .None,
}
```

A player to put into a new lobby.

<h2 id="lobbymemberupdate">LobbyMemberUpdate</h2>

```rust
pub struct LobbyMemberUpdate {
    pub id: UserId,
    pub metadata: Option<Map<str, str>> = .None,
    pub flags: Option<LobbyMemberFlags> = .None,
    pub additional_name: Option<str> = .None,
    pub remove_member: Option<bool> = .None,
}
```

Adds, changes or removes a player.

<h2 id="lobbymessage">LobbyMessage</h2>

```rust
pub struct LobbyMessage {
    pub id: MessageId,
    pub kind: MessageType = .Default,
    pub content: str = "",
    pub lobby_id: LobbyId,
    pub channel_id: ChannelId,
    pub author: User,
    pub lobby_member: Option<MessageLobbyMember> = .None,
    pub metadata: Map<str, str> = Map.new(),
    pub moderation_metadata: Map<str, str> = Map.new(),
    pub flags: MessageFlags = MessageFlags {},
    pub application_id: Option<ApplicationId> = .None,
}
```

A message in a lobby.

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
    pub flags: MemberFlags = MemberFlags {},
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
    pub flags: Option<MemberFlags> = .None,
}
```

Changes to a member. `.None` leaves a part as it is.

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
    pub kind: MessageType = .Default,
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
    pub flags: MessageFlags = MessageFlags {},
    pub message_reference: Option<MessageReference> = .None,
    /// What a reply answers. Missing if it was deleted.
    pub referenced_message: Option<Message> = .None,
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
    pub stickers: Vec<Sticker> = [],
    pub interaction: Option<MessageInteraction> = .None,
    pub nonce: str = "null",
    pub purchase_notification: Option<PurchaseNotification> = .None,
    pub lobby_member: Option<MessageLobbyMember> = .None,
    pub hit: bool = false,
    pub restriction_count: Option<i64> = .None,
    pub author_restriction_count: Option<i64> = .None,
    pub source_author_restriction_count: Option<i64> = .None,
    pub forward_source_author_id: Option<UserId> = .None,
}
```

A message in a channel.

<h3 id="message-url">Message.url</h3>

```rust
pub fn Message.url(m: Message) -> str
```

Opens the message in Discord.

<h2 id="messageactivity">MessageActivity</h2>

```rust
pub struct MessageActivity {
    pub kind: MessageActivityType = .Other(0),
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

<h2 id="messagedelete">MessageDelete</h2>

```rust
pub struct MessageDelete {
    pub id: MessageId,
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
}
```

Which message was deleted.

<h2 id="messagedeletebulk">MessageDeleteBulk</h2>

```rust
pub struct MessageDeleteBulk {
    pub ids: Vec<MessageId> = [],
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
}
```

Which messages were deleted at once.

<h2 id="messageinteraction">MessageInteraction</h2>

```rust
pub struct MessageInteraction {
    pub id: Snowflake,
    pub kind: InteractionType = .Other(0),
    pub name: str = "",
    pub user: Option<User> = .None,
    pub name_localized: Option<str> = .None,
}
```

The interaction that a message answers, in the old form. Use [`InteractionMetadata`](#interactionmetadata).

<h2 id="messagelobbymember">MessageLobbyMember</h2>

```rust
pub struct MessageLobbyMember {
    pub additional_name: str = "",
}
```

The author's membership of the lobby.

<h2 id="messagereaction">MessageReaction</h2>

```rust
pub struct MessageReaction {
    pub user_id: UserId,
    pub channel_id: ChannelId,
    pub message_id: MessageId,
    pub guild_id: Option<GuildId> = .None,
    pub emoji: Emoji = Emoji {},
    /// Only when a reaction is added in a server.
    pub member: Option<Member> = .None,
    /// Only when a reaction is added, like `burst_colors`.
    pub message_author_id: Option<UserId> = .None,
    /// True for a super reaction.
    pub burst: bool = false,
    pub burst_colors: Vec<str> = [],
    pub kind: ReactionType = .Normal,
}
```

Someone's reaction to a message.

<h2 id="messagereactionremoveall">MessageReactionRemoveAll</h2>

```rust
pub struct MessageReactionRemoveAll {
    pub message_id: MessageId,
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
}
```

All reactions to a message were removed.

<h2 id="messagereactionremoveemoji">MessageReactionRemoveEmoji</h2>

```rust
pub struct MessageReactionRemoveEmoji {
    pub message_id: MessageId,
    pub channel_id: ChannelId,
    pub guild_id: Option<GuildId> = .None,
    pub emoji: Emoji = Emoji {},
}
```

All reactions with one emoji were removed.

<h2 id="messagereference">MessageReference</h2>

```rust
pub struct MessageReference {
    pub kind: Option<MessageReferenceType> = .None,
    pub message_id: Option<MessageId> = .None,
    pub channel_id: Option<ChannelId> = .None,
    pub guild_id: Option<GuildId> = .None,
    /// Set this to false to send the message even if the other one is gone.
    pub fail_if_not_exists: Option<bool> = .None,
}
```

The message that another one replies to or forwards.

<h2 id="messagesnapshot">MessageSnapshot</h2>

```rust
pub struct MessageSnapshot {
    pub message: ForwardedMessage = ForwardedMessage {},
}
```

A message as it was when someone forwarded it.

<h2 id="nameplate">Nameplate</h2>

```rust
pub struct Nameplate {
    pub sku_id: Option<SkuId> = .None,
    pub asset: str = "",
    pub label: str = "",
    pub palette: NameplatePalette = .Other(""),
}
```

The background of a user's name in the list of members.

<h2 id="newattachment">NewAttachment</h2>

```rust
pub struct NewAttachment {
    pub id: AttachmentId,
    pub filename: Option<str> = .None,
    pub description: Option<str> = .None,
    pub duration_secs: Option<f64> = .None,
    pub waveform: Option<str> = .None,
    pub title: Option<str> = .None,
    pub is_spoiler: Option<bool> = .None,
}
```

A file to describe in a message.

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
    /// What to open in a voice channel: the stream of `target_user_id`, or the activity
    /// `target_application_id`.
    pub target_type: Option<InviteTargetType> = .None,
    pub target_user_id: Option<UserId> = .None,
    pub target_application_id: Option<ApplicationId> = .None,
}
```

An invite to make.

<h2 id="newlobby">NewLobby</h2>

```rust
pub struct NewLobby {
    pub idle_timeout_seconds: Option<u64> = .None,
    pub members: Option<Vec<LobbyMemberOptions>> = .None,
    pub metadata: Option<Map<str, str>> = .None,
    pub flags: Option<u64> = .None,
    pub override_event_webhooks_url: Option<str> = .None,
    pub name: Option<str> = .None,
}
```

A lobby to make.

<h2 id="newlobbymessage">NewLobbyMessage</h2>

```rust
pub struct NewLobbyMessage {
    pub content: Option<str> = .None,
    pub embeds: Option<Vec<Embed>> = .None,
    pub allowed_mentions: Option<AllowedMentions> = .None,
    pub sticker_ids: Option<Vec<StickerId>> = .None,
    pub components: Option<Vec<Component>> = .None,
    pub flags: Option<MessageFlags> = .None,
    pub attachments: Option<Vec<NewAttachment>> = .None,
    pub poll: Option<NewPoll> = .None,
    pub shared_client_theme: Option<ClientTheme> = .None,
    pub message_reference: Option<MessageReference> = .None,
    pub nonce: str = "",
    pub enforce_nonce: Option<bool> = .None,
    pub tts: Option<bool> = .None,
}
```

A message for a lobby.

<h2 id="newmemberaction">NewMemberAction</h2>

```rust
pub struct NewMemberAction {
    pub channel_id: ChannelId,
    pub action_type: NewMemberActionType = .View,
    pub title: str = "",
    pub description: str = "",
    pub emoji: Option<Emoji> = .None,
    pub icon: Option<str> = .None,
}
```

Something that new members should do.

<h2 id="newpoll">NewPoll</h2>

```rust
pub struct NewPoll {
    pub question: PollMedia,
    pub answers: Vec<NewPollAnswer> = [],
    /// Hours, at most 32 days.
    pub duration: u64 = 24,
    pub allow_multiselect: bool = false,
    /// The layout type of the poll.
    pub layout_type: Option<PollLayout> = .None,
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
pub struct NewPollAnswer {
    pub poll_media: PollMedia,
}
```

An answer for a poll that you make.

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

<h2 id="newthread">NewThread</h2>

```rust
pub struct NewThread {
    pub name: str,
    /// Only for a thread without a message. ChannelType.PrivateThread unless you say otherwise.
    pub kind: Option<ChannelType> = .None,
    pub auto_archive_duration: Option<ArchiveAfter> = .None,
    pub rate_limit_per_user: Option<u64> = .None,
    /// Whether members can add others to a private thread.
    pub invitable: Option<bool> = .None,
}
```

A thread to start.

<h2 id="nthweekday">NthWeekday</h2>

```rust
pub struct NthWeekday {
    pub n: u64,
    pub day: Weekday,
}
```

Such as the second Tuesday of a month: `n` 2, `day` 1.

<h2 id="oauth2key">OAuth2Key</h2>

```rust
pub struct OAuth2Key {
    pub kty: str = "",
    pub use_: str = "",
    pub kid: str = "",
    pub n: str = "",
    pub e: str = "",
    pub alg: str = "",
}
```

A key that checks a signature.

<h2 id="oauth2keys">OAuth2Keys</h2>

```rust
pub struct OAuth2Keys {
    pub keys: Vec<OAuth2Key> = [],
}
```

Discord's public keys.

<h2 id="onboarding">Onboarding</h2>

```rust
pub struct Onboarding {
    pub guild_id: Option<GuildId> = .None,
    pub prompts: Vec<OnboardingPrompt> = [],
    pub default_channel_ids: Vec<ChannelId> = [],
    pub enabled: bool = false,
    /// What counts towards Discord's minimum of channels.
    pub mode: OnboardingMode = .OnboardingDefault,
}
```

The questions that new members answer to get roles and channels.

<h3 id="onboarding-to-body">Onboarding.to_body</h3>

```rust
pub fn Onboarding.to_body(o: Onboarding) -> str
```

The settings as Discord takes them. It sends emojis as objects, but wants them in three fields.

<h2 id="onboardingoption">OnboardingOption</h2>

```rust
pub struct OnboardingOption {
    pub id: Snowflake,
    pub title: str = "",
    pub description: Option<str> = .None,
    pub channel_ids: Vec<ChannelId> = [],
    pub role_ids: Vec<RoleId> = [],
    pub emoji: Option<Emoji> = .None,
}
```

An answer to an [`OnboardingPrompt`](#onboardingprompt).

<h2 id="onboardingprompt">OnboardingPrompt</h2>

```rust
pub struct OnboardingPrompt {
    pub id: Snowflake,
    pub kind: OnboardingPromptType = .MultipleChoice,
    pub title: str = "",
    pub options: Vec<OnboardingOption> = [],
    pub single_select: bool = false,
    pub required: bool = false,
    pub in_onboarding: bool = true,
}
```

A question for new members.

<h2 id="onlyguild">OnlyGuild</h2>

```rust
pub struct OnlyGuild {
    pub guild_id: GuildId,
}
```

A server's id.

<h2 id="openiduser">OpenIdUser</h2>

```rust
pub struct OpenIdUser {
    pub sub: str = "",
    pub email: Option<str> = .None,
    pub email_verified: bool = false,
    pub preferred_username: Option<str> = .None,
    pub nickname: Option<str> = .None,
    pub picture: Option<str> = .None,
    pub locale: Option<str> = .None,
}
```

A user as OpenID Connect describes people.

<h2 id="overwrite">Overwrite</h2>

```rust
pub struct Overwrite {
    /// The role's or member's id.
    pub id: Snowflake,
    pub kind: OverwriteType = .Role,
    pub allow: Permissions = Permissions {},
    pub deny: Permissions = Permissions {},
}
```

Changes to what a role or member may do in one channel.

<h2 id="pin">Pin</h2>

```rust
pub struct Pin {
    /// ISO 8601.
    pub pinned_at: str = "",
    pub message: Message,
}
```

A message that is pinned.

<h2 id="pins">Pins</h2>

```rust
pub struct Pins {
    pub items: Vec<Pin> = [],
    pub has_more: bool = false,
}
```

One part of a channel's pinned messages.

<h2 id="playertoken">PlayerToken</h2>

```rust
pub struct PlayerToken {
    pub provisional_user_id: Option<UserId> = .None,
    pub external_user_id: str,
    pub preferred_global_name: Option<str> = .None,
}
```

One of your players, for a provisional account.

<h2 id="playerunmerge">PlayerUnmerge</h2>

```rust
pub struct PlayerUnmerge {
    pub external_user_id: str,
}
```

One of your players whose provisional account is separated again.

<h2 id="poll">Poll</h2>

```rust
pub struct Poll {
    pub question: PollMedia = PollMedia {},
    pub answers: Vec<PollAnswer> = [],
    /// ISO 8601.
    pub expiry: Option<str> = .None,
    pub allow_multiselect: bool = false,
    /// Missing if Discord hasn't counted, which doesn't mean that nobody voted.
    pub results: Option<PollResults> = .None,
    /// The layout type of the poll.
    pub layout_type: PollLayout = .Other(0),
}
```

A poll in a message.

<h2 id="pollanswer">PollAnswer</h2>

```rust
pub struct PollAnswer {
    pub answer_id: u64 = 0,
    pub poll_media: PollMedia = PollMedia {},
}
```

One answer of a poll.

<h2 id="pollanswercount">PollAnswerCount</h2>

```rust
pub struct PollAnswerCount {
    pub id: u64 = 0,
    pub count: u64 = 0,
    pub me_voted: bool = false,
}
```

How many chose one answer.

<h2 id="pollmedia">PollMedia</h2>

```rust
pub struct PollMedia {
    pub text: Option<str> = .None,
    pub emoji: Option<Emoji> = .None,
}
```

A question or an answer. Questions only have text.

<h2 id="pollresults">PollResults</h2>

```rust
pub struct PollResults {
    /// True once the votes are counted exactly.
    pub is_finalized: bool = false,
    pub answer_counts: Vec<PollAnswerCount> = [],
}
```

How people have voted.

<h2 id="pollvote">PollVote</h2>

```rust
pub struct PollVote {
    pub user_id: UserId,
    pub channel_id: ChannelId,
    pub message_id: MessageId,
    pub guild_id: Option<GuildId> = .None,
    pub answer_id: u64 = 0,
}
```

Someone's vote, given or taken back.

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

<h2 id="provisionaltoken">ProvisionalToken</h2>

```rust
pub struct ProvisionalToken {
    pub token_type: str = "",
    pub access_token: Token,
    pub expires_in: u64 = 0,
    pub scope_: str = "",
    pub id_token: Token,
    pub refresh_token: Option<Token> = .None,
    pub scopes: Option<Vec<str>> = .None,
    pub expires_at_s: Option<u64> = .None,
}
```

Access to a provisional account.

<h2 id="purchasenotification">PurchaseNotification</h2>

```rust
pub struct PurchaseNotification {
    pub kind: PurchaseType = .GuildProduct,
    pub guild_product_purchase: Option<GuildProductPurchase> = .None,
}
```

Someone bought something.

<h2 id="reaction">Reaction</h2>

```rust
pub struct Reaction {
    pub count: u64 = 0,
    /// True if the bot reacted like this too.
    pub me: bool = false,
    pub emoji: Emoji = Emoji {},
    pub count_details: ReactionCounts = ReactionCounts {},
    /// True if the bot used a super reaction.
    pub me_burst: bool = false,
    pub burst_colors: Vec<str> = [],
}
```

How often an emoji was used on a message.

<h2 id="reactioncounts">ReactionCounts</h2>

```rust
pub struct ReactionCounts {
    pub burst: u64 = 0,
    pub normal: u64 = 0,
}
```

How many reactions are super reactions, and how many aren't.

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

<h2 id="recurrencerule">RecurrenceRule</h2>

```rust
pub struct RecurrenceRule {
    /// ISO 8601.
    pub start: str,
    pub frequency: Frequency,
    pub interval: u64 = 1,
    pub by_weekday: Option<Vec<Weekday>> = .None,
    pub by_n_weekday: Option<Vec<NthWeekday>> = .None,
    pub by_month: Option<Vec<Month>> = .None,
    pub by_month_day: Option<Vec<u64>> = .None,
    /// ISO 8601. Discord doesn't let bots set it, or `count`.
    pub end: Option<str> = .None,
    pub count: Option<u64> = .None,
    /// Set of days within a year to recur on (1-364).
    pub by_year_day: Option<Vec<i64>> = .None,
}
```

How often an event repeats. Discord accepts only some combinations, which its documentation
lists.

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

<h2 id="resourcechannel">ResourceChannel</h2>

```rust
pub struct ResourceChannel {
    pub channel_id: ChannelId,
    pub title: str = "",
    pub emoji: Option<Emoji> = .None,
    pub icon: Option<str> = .None,
    pub description: str = "",
}
```

A channel with something to read, in a server's guide.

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
    pub flags: RoleFlags = RoleFlags {},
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

<h2 id="rolecolors">RoleColors</h2>

```rust
pub struct RoleColors {
    pub primary_color: u64 = 0,
    pub secondary_color: Option<u64> = .None,
    pub tertiary_color: Option<u64> = .None,
}
```

One color, or two for a gradient.

<h2 id="roleconnection">RoleConnection</h2>

```rust
pub struct RoleConnection {
    pub platform_name: Option<str> = .None,
    pub platform_username: Option<str> = .None,
    pub metadata: Map<str, str> = Map.new(),
}
```

What an app knows about a user, for linked roles.

<h2 id="roleconnectionmetadata">RoleConnectionMetadata</h2>

```rust
pub struct RoleConnectionMetadata {
    /// How the value is compared.
    pub kind: MetadataItemType,
    pub key: str,
    pub name: str,
    pub description: str,
    pub name_localizations: Option<Map<str, str>> = .None,
    pub description_localizations: Option<Map<str, str>> = .None,
}
```

One of the facts that a server can ask of members for a linked role.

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
    pub color: Option<Option<u64>> = .None,
}
```

A role to make, or changes to one. `.None` leaves a part as it is.

<h2 id="roleposition">RolePosition</h2>

```rust
pub struct RolePosition {
    pub id: RoleId,
    pub position: u64,
}
```

A new place for a role.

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
    pub status: ScheduledEventStatus = .Other(0),
    pub entity_type: ScheduledEventType = .None,
    pub entity_metadata: Option<ScheduledEventPlace> = .None,
    pub creator: Option<User> = .None,
    pub user_count: Option<u64> = .None,
    pub image: Option<str> = .None,
    pub recurrence_rule: Option<RecurrenceRule> = .None,
    /// The stage, once it has started.
    pub entity_id: Option<Snowflake> = .None,
    /// Privacy level of the scheduled event.
    pub privacy_level: ScheduledEventPrivacy = .Other(0),
    pub user_rsvp: Option<ScheduledEventUser> = .None,
    pub guild_scheduled_event_exceptions: Vec<ScheduledEventException> = [],
}
```

Something planned in a server.

<h3 id="scheduledevent-image-url">ScheduledEvent.image_url</h3>

```rust
pub fn ScheduledEvent.image_url(e: ScheduledEvent) -> Option<str>
```

The address of the picture at the top.

<h2 id="scheduledeventexception">ScheduledEventException</h2>

```rust
pub struct ScheduledEventException {
    pub event_id: ScheduledEventId,
    pub event_exception_id: Snowflake,
    pub scheduled_start_time: Option<str> = .None,
    pub scheduled_end_time: Option<str> = .None,
    pub is_canceled: bool = false,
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

<h2 id="scheduledeventinterest">ScheduledEventInterest</h2>

```rust
pub struct ScheduledEventInterest {
    pub guild_scheduled_event_id: ScheduledEventId,
    pub user_id: UserId,
    pub guild_id: GuildId,
}
```

Someone became interested in an event, or no longer is.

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
    pub privacy_level: ScheduledEventPrivacy = .GuildOnly,
}
```

An event to plan, or changes to one. `.None` leaves a part out, or as it is.

A new one needs `name`, `scheduled_start_time` and `entity_type`. In a channel it needs
`channel_id`, and elsewhere `entity_metadata` and `scheduled_end_time`.

<h2 id="scheduledeventplace">ScheduledEventPlace</h2>

```rust
pub struct ScheduledEventPlace {
    pub location: Option<str> = .None,
}
```

Where an event takes place, if that isn't on Discord.

<h2 id="scheduledeventuser">ScheduledEventUser</h2>

```rust
pub struct ScheduledEventUser {
    pub guild_scheduled_event_id: ScheduledEventId,
    pub user: Option<User> = .None,
    pub member: Option<Member> = .None,
    /// ID of the scheduled event exception.
    pub guild_scheduled_event_exception_id: Option<Snowflake> = .None,
    /// ID of the user.
    pub user_id: Option<UserId> = .None,
    /// User's RSVP status for the event.
    pub response: ScheduledEventResponse = .Uninterested,
}
```

Someone who is interested in an event.

<h2 id="scheduledeventusercount">ScheduledEventUserCount</h2>

```rust
pub struct ScheduledEventUserCount {
    /// The number of users subscribed to the scheduled event.
    pub guild_scheduled_event_count: i64 = 0,
    /// Map of exception IDs to user counts for each exception.
    pub guild_scheduled_event_exception_counts: Map<str, i64> = Map.new(),
}
```

How many people are interested in a scheduled event.

<h2 id="serverguide">ServerGuide</h2>

```rust
pub struct ServerGuide {
    pub guild_id: GuildId,
    pub enabled: bool = false,
    pub welcome_message: Option<WelcomeMessage> = .None,
    pub new_member_actions: Vec<NewMemberAction> = [],
    pub resource_channels: Vec<ResourceChannel> = [],
}
```

What new members see first.

<h2 id="sessionstartlimit">SessionStartLimit</h2>

```rust
pub struct SessionStartLimit {
    /// Connections allowed per day.
    pub total: u64 = 0,
    pub remaining: u64 = 0,
    /// Milliseconds until `remaining` is `total` again.
    pub reset_after: u64 = 0,
    /// How many shards may connect every five seconds.
    pub max_concurrency: u64 = 1,
}
```

How to connect to the gateway.

<h2 id="sku">Sku</h2>

```rust
pub struct Sku {
    pub id: SkuId,
    pub kind: SkuType,
    pub application_id: ApplicationId,
    pub name: str = "",
    pub slug: str = "",
    pub flags: SkuFlags = SkuFlags {},
}
```

Something an app sells.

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

<h2 id="sounddelete">SoundDelete</h2>

```rust
pub struct SoundDelete {
    pub sound_id: SoundId,
    pub guild_id: GuildId,
}
```

Which sound was deleted.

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

<h2 id="sourcechannel">SourceChannel</h2>

```rust
pub struct SourceChannel {
    pub id: ChannelId,
    pub name: str = "",
}
```

The channel that is followed.

<h2 id="sourceguild">SourceGuild</h2>

```rust
pub struct SourceGuild {
    pub id: GuildId,
    pub name: str = "",
    pub icon: Option<str> = .None,
}
```

The server that a followed channel is in.

<h2 id="stageinstance">StageInstance</h2>

```rust
pub struct StageInstance {
    pub id: StageInstanceId,
    pub guild_id: GuildId,
    pub channel_id: ChannelId,
    pub topic: str = "",
    pub guild_scheduled_event_id: Option<ScheduledEventId> = .None,
    pub privacy_level: StagePrivacy = .Other(0),
    pub discoverable_disabled: bool = false,
}
```

A stage that is live.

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
    pub kind: StickerType = .Guild,
    pub format_type: StickerFormatType = .Png,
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

<h2 id="stickeredit">StickerEdit</h2>

```rust
pub struct StickerEdit {
    pub name: Option<str> = .None,
    pub description: Option<str> = .None,
    pub tags: Option<str> = .None,
}
```

Changes to a sticker. `.None` leaves a part as it is.

<h2 id="stickeritem">StickerItem</h2>

```rust
pub struct StickerItem {
    pub id: StickerId,
    pub name: str = "",
    pub format_type: StickerFormatType = .Png,
}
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
    pub status: SubscriptionStatus = .Active,
    pub canceled_at: Option<str> = .None,
    pub country: Option<str> = .None,
}
```

What someone pays for regularly.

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
    pub role: TeamRole = .Other(""),
    pub membership_state: TeamMembership = .Accepted,
    pub team_id: Option<Snowflake> = .None,
    pub permissions: Vec<str> = [],
}
```

Someone in a [`Team`](#team).

<h2 id="threadlist">ThreadList</h2>

```rust
pub struct ThreadList {
    pub threads: Vec<Channel> = [],
    pub members: Vec<ThreadMember> = [],
    /// True if there are more to ask for.
    pub has_more: bool = false,
    pub first_messages: Vec<Message> = [],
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

<h2 id="threadmetadata">ThreadMetadata</h2>

```rust
pub struct ThreadMetadata {
    pub archived: bool = false,
    /// Minutes without a message until the thread is hidden.
    pub auto_archive_duration: ArchiveAfter = .OneDay,
    /// ISO 8601.
    pub archive_timestamp: str = "",
    /// True if only moderators can open it again.
    pub locked: bool = false,
    pub invitable: Option<bool> = .None,
    pub create_timestamp: Option<str> = .None,
}
```

The state of a thread.

<h2 id="threadsearchresult">ThreadSearchResult</h2>

```rust
pub struct ThreadSearchResult {
    pub threads: Vec<Channel> = [],
    pub members: Vec<ThreadMember> = [],
    pub first_messages: Vec<Message> = [],
    pub has_more: bool = false,
    pub total_results: u64 = 0,
}
```

Threads that fit a search.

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
    pub public_flags: UserFlags = UserFlags {},
    /// `0`, except for bots.
    pub discriminator: str = "0",
    /// The frame around the avatar.
    pub avatar_decoration_data: Option<AvatarDecoration> = .None,
    pub collectibles: Option<Collectibles> = .None,
    /// The server whose tag the user shows.
    pub primary_guild: Option<PrimaryGuild> = .None,
    /// All badges, as bits. Only for the bot itself, and with an access token, like the rest.
    pub flags: UserFlags = UserFlags {},
    /// The user's language.
    pub locale: str = "",
    pub mfa_enabled: bool = false,
    pub premium_type: NitroType = .None,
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

<h2 id="voiceregion">VoiceRegion</h2>

```rust
pub struct VoiceRegion {
    pub id: str = "",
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

<h2 id="webhook">Webhook</h2>

```rust
pub struct Webhook {
    pub id: WebhookId,
    pub kind: WebhookType = .Other(0),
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

<h2 id="webhooksupdate">WebhooksUpdate</h2>

```rust
pub struct WebhooksUpdate {
    pub guild_id: GuildId,
    pub channel_id: ChannelId,
}
```

The channel whose webhooks changed.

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

<h2 id="welcomemessage">WelcomeMessage</h2>

```rust
pub struct WelcomeMessage {
    pub author_ids: Vec<Snowflake> = [],
    pub message: str = "",
}
```

A greeting in a server's guide.

<h2 id="welcomescreen">WelcomeScreen</h2>

```rust
pub struct WelcomeScreen {
    pub description: Option<str> = .None,
    /// Up to five.
    pub welcome_channels: Vec<WelcomeChannel> = [],
}
```

What new members see first.

<h2 id="welcomescreenedit">WelcomeScreenEdit</h2>

```rust
pub struct WelcomeScreenEdit {
    pub enabled: Option<bool> = .None,
    pub description: Option<str> = .None,
    pub welcome_channels: Option<Vec<WelcomeChannel>> = .None,
}
```

Changes to the welcome screen. `.None` leaves a part as it is.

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

<h2 id="widgetactivity">WidgetActivity</h2>

```rust
pub struct WidgetActivity {
    pub name: str = "",
}
```

What someone in a widget is doing.

<h2 id="widgetchannel">WidgetChannel</h2>

```rust
pub struct WidgetChannel {
    pub id: ChannelId,
    pub name: str = "",
    pub position: i64 = 0,
}
```

A voice channel in a widget.

<h2 id="widgetmember">WidgetMember</h2>

```rust
pub struct WidgetMember {
    pub id: str = "",
    pub username: str = "",
    pub status: str = "",
    pub avatar_url: str = "",
    pub discriminator: str = "",
    pub avatar: str = "null",
    pub activity: Option<WidgetActivity> = .None,
    pub deaf: bool = false,
    pub mute: bool = false,
    pub self_deaf: bool = false,
    pub self_mute: bool = false,
    pub suppress: bool = false,
    pub channel_id: Option<ChannelId> = .None,
}
```

Discord doesn't say who it is: the `id` is only a number in this list.

<h2 id="widgetsettings">WidgetSettings</h2>

```rust
pub struct WidgetSettings {
    pub enabled: bool = false,
    pub channel_id: Option<ChannelId> = .None,
}
```

Whether the server has a widget, and for which channel.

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

<h2 id="parse-webhook-url">parse_webhook_url</h2>

```rust
pub fn parse_webhook_url(url: str) -> (WebhookId, Token) fails { Error }
```

The id and token in a webhook's address, as Discord's settings show it. Fails without repeating
the address, because it is as good as a password.

{% endraw %}
