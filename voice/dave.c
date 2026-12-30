/* Discord's libdave for Blood: numbers instead of pointers, and flat buffers.
 *
 * The library is loaded when it is first needed, and not linked, so that a program without it still starts and can say
 * what is missing. Its functions are declared here, so that building needs none of its files.
 *
 * Up to three threads use one session: gateway, sender and receiver. Each has its own lock, so that a large group
 * change doesn't delay audio. A thread that needs more than one takes session_lock first. */
#if !defined(_GNU_SOURCE)
#define _GNU_SOURCE
#endif
#if defined(__APPLE__) && !defined(_DARWIN_C_SOURCE)
#define _DARWIN_C_SOURCE
#endif
#include <dlfcn.h>
#include <limits.h>
#include <pthread.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#if defined(__APPLE__)
#include <mach-o/dyld.h>
#define FILE_NAME "libdave.dylib"
#else
#define FILE_NAME "libdave.so"
#endif

typedef void (*failure_fn)(const char *source, const char *reason, void *data);
typedef void (*log_fn)(int severity, const char *file, int line, const char *message);

/* As in dave.h of libdave 1.3.0. */
#define DAVE_FUNCTIONS(X)                                                                                              \
    X(uint16_t, MaxSupportedProtocolVersion, (void))                                                                   \
    X(void, Free, (void *))                                                                                            \
    X(void *, SessionCreate, (void *, const char *, failure_fn, void *))                                               \
    X(void, SessionDestroy, (void *))                                                                                  \
    X(void, SessionInit, (void *, uint16_t, uint64_t, const char *))                                                   \
    X(void, SessionReset, (void *))                                                                                    \
    X(void, SessionSetExternalSender, (void *, const uint8_t *, size_t))                                               \
    X(void, SessionAddRecognizedUser, (void *, const char *))                                                          \
    X(void, SessionRemoveRecognizedUser, (void *, const char *))                                                       \
    X(void, SessionProcessProposals, (void *, const uint8_t *, size_t, uint8_t **, size_t *))                          \
    X(void *, SessionProcessCommit, (void *, const uint8_t *, size_t))                                                 \
    X(void *, SessionProcessWelcome, (void *, const uint8_t *, size_t))                                                \
    X(void, SessionGetMarshalledKeyPackage, (void *, uint8_t **, size_t *))                                            \
    X(void *, SessionGetKeyRatchet, (void *, const char *))                                                            \
    X(void, KeyRatchetDestroy, (void *))                                                                               \
    X(bool, CommitResultIsFailed, (void *))                                                                            \
    X(bool, CommitResultIsIgnored, (void *))                                                                           \
    X(void, CommitResultDestroy, (void *))                                                                             \
    X(void, WelcomeResultDestroy, (void *))                                                                            \
    X(void *, EncryptorCreate, (void))                                                                                 \
    X(void, EncryptorDestroy, (void *))                                                                                \
    X(void, EncryptorSetKeyRatchet, (void *, void *))                                                                  \
    X(void, EncryptorSetPassthroughMode, (void *, bool))                                                               \
    X(void, EncryptorAssignSsrcToCodec, (void *, uint32_t, int))                                                       \
    X(int, EncryptorEncrypt, (void *, int, uint32_t, const uint8_t *, size_t, uint8_t *, size_t, size_t *))            \
    X(void *, DecryptorCreate, (void))                                                                                 \
    X(void, DecryptorDestroy, (void *))                                                                                \
    X(void, DecryptorTransitionToKeyRatchet, (void *, void *))                                                         \
    X(void, DecryptorTransitionToPassthroughMode, (void *, bool))                                                      \
    X(int, DecryptorDecrypt, (void *, int, const uint8_t *, size_t, uint8_t *, size_t, size_t *))                      \
    X(void, SetLogSinkCallback, (log_fn))

#define DECLARE(result, name, arguments) result(*name) arguments;
static struct { DAVE_FUNCTIONS(DECLARE) } dave;
#undef DECLARE

enum { OPUS = 1, AUDIO = 0, SLOTS = 1024 };

/* What to decrypt: nothing, encrypted packets only, or unencrypted ones too. */
enum { NOTHING = 0, ENCRYPTED = 1, EVERYTHING = 2 };

/* Another member of the call. The decryptor exists only while the bot listens. */
struct person {
    uint64_t user;
    void *decryptor;
};

struct slot {
    pthread_mutex_t session_lock, encryptor_lock, people_lock;
    /* Goes up when the slot is freed, so that an old number doesn't reach a new session. */
    uint32_t round;
    void *session, *encryptor;
    char user[24];
    /* The last answer, until it is taken. */
    uint8_t *answer;
    size_t answer_size;
    /* Why the group last failed. */
    char reason[200];
    struct person *people;
    size_t count, room;
    uint32_t hearing;
};

static struct slot slots[SLOTS];
static pthread_mutex_t table_lock = PTHREAD_MUTEX_INITIALIZER;
static bool is_loaded;
static char trouble[1200];

static void quiet(int severity, const char *file, int line, const char *message) {
    (void)severity, (void)file, (void)line, (void)message;
}

/* The folder of the program, with a `/` at its end. */
static bool program_folder(char *out, size_t room) {
    char raw[PATH_MAX];
#if defined(__APPLE__)
    uint32_t size = sizeof raw;
    if (_NSGetExecutablePath(raw, &size) != 0) return false;
#else
    ssize_t size = readlink("/proc/self/exe", raw, sizeof raw - 1);
    if (size <= 0) return false;
    raw[size] = 0;
#endif
    char real[PATH_MAX];
    if (!realpath(raw, real)) return false;
    char *end = strrchr(real, '/');
    if (!end) return false;
    end[1] = 0;
    return snprintf(out, room, "%s", real) < (int)room;
}

/* Opens a file if it is there. What is wrong with one that can't be used is worth more than that others are missing. */
static void *try_file(const char *path) {
    if (access(path, F_OK) != 0) return NULL;
    void *library = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    if (!library && !trouble[0]) snprintf(trouble, sizeof trouble, "%s", dlerror());
    return library;
}

static void *find_library(void) {
    char folder[PATH_MAX], path[PATH_MAX + 32];
    void *library = NULL;
    if (program_folder(folder, sizeof folder)) {
        snprintf(path, sizeof path, "%slib/%s", folder, FILE_NAME);
        library = try_file(path);
    }
    if (!library) library = try_file("/usr/local/lib/" FILE_NAME);
    /* Where the bot was started: `blood run` keeps the program somewhere else. */
    if (!library && getcwd(folder, sizeof folder)) {
        snprintf(path, sizeof path, "%s/lib/%s", folder, FILE_NAME);
        library = try_file(path);
    }
    return library;
}

/* Loads the library, once. 0 if it is there. */
int32_t discord_voice_dave_load(void) {
    pthread_mutex_lock(&table_lock);
    if (!is_loaded) {
        trouble[0] = 0;
        void *library = find_library();
        if (library) {
            const char *missing = NULL;
#define LOOK_UP(result, name, arguments)                                                                               \
    *(void **)&dave.name = dlsym(library, "dave" #name);                                                               \
    if (!dave.name && !missing) missing = "dave" #name;
            DAVE_FUNCTIONS(LOOK_UP)
#undef LOOK_UP
            if (missing) {
                snprintf(trouble, sizeof trouble, "this version of libdave has no %s", missing);
                dlclose(library);
            } else {
                for (int i = 0; i < SLOTS; i++) {
                    pthread_mutex_init(&slots[i].session_lock, NULL);
                    pthread_mutex_init(&slots[i].encryptor_lock, NULL);
                    pthread_mutex_init(&slots[i].people_lock, NULL);
                }
                dave.SetLogSinkCallback(quiet);
                is_loaded = true;
            }
        } else if (!trouble[0]) {
            snprintf(trouble, sizeof trouble, "there is no lib/%s", FILE_NAME);
        }
    }
    int32_t result = is_loaded ? 0 : -1;
    pthread_mutex_unlock(&table_lock);
    return result;
}

static int64_t give_text(const char *text, uint8_t *out, size_t room) {
    size_t size = strlen(text);
    if (size > room) size = room;
    memcpy(out, text, size);
    return (int64_t)size;
}

/* Why the library couldn't be loaded. */
int64_t discord_voice_dave_trouble(uint8_t *out, size_t room) {
    pthread_mutex_lock(&table_lock);
    int64_t size = give_text(trouble, out, room);
    pthread_mutex_unlock(&table_lock);
    return size;
}

/* The highest version of the protocol that the library has, or 0 without a library. */
uint32_t discord_voice_dave_version(void) {
    pthread_mutex_lock(&table_lock);
    uint32_t version = is_loaded ? dave.MaxSupportedProtocolVersion() : 0;
    pthread_mutex_unlock(&table_lock);
    return version;
}

static struct slot *slot_of(uint64_t number) {
    uint32_t index = (uint32_t)number;
    return is_loaded && index >= 1 && index <= SLOTS ? &slots[index - 1] : NULL;
}

/* Locks the session behind a number, or returns NULL. */
static struct slot *lock_session(uint64_t number) {
    struct slot *s = slot_of(number);
    if (!s) return NULL;
    pthread_mutex_lock(&s->session_lock);
    if (s->session && s->round == (uint32_t)(number >> 32)) return s;
    pthread_mutex_unlock(&s->session_lock);
    return NULL;
}

static void unlock_session(struct slot *s) { pthread_mutex_unlock(&s->session_lock); }

static void failed(const char *source, const char *reason, void *data) {
    struct slot *s = data;
    snprintf(s->reason, sizeof s->reason, "%s: %s", source, reason);
}

/* Opens a session for a user, and returns its number, or 0 if that isn't possible. */
uint64_t discord_voice_dave_open(uint64_t user) {
    uint64_t number = 0;
    pthread_mutex_lock(&table_lock);
    for (uint32_t i = 0; is_loaded && i < SLOTS && !number; i++) {
        struct slot *s = &slots[i];
        pthread_mutex_lock(&s->session_lock);
        if (!s->session) {
            s->reason[0] = 0;
            void *session = dave.SessionCreate(NULL, NULL, failed, s);
            void *encryptor = dave.EncryptorCreate();
            if (session && encryptor) {
                snprintf(s->user, sizeof s->user, "%llu", (unsigned long long)user);
                pthread_mutex_lock(&s->encryptor_lock);
                s->session = session;
                s->encryptor = encryptor;
                number = (uint64_t)s->round << 32 | (i + 1);
                pthread_mutex_unlock(&s->encryptor_lock);
            } else {
                if (session) dave.SessionDestroy(session);
                if (encryptor) dave.EncryptorDestroy(encryptor);
                i = SLOTS;
            }
        }
        pthread_mutex_unlock(&s->session_lock);
    }
    pthread_mutex_unlock(&table_lock);
    return number;
}

static void stop_hearing(struct person *p) {
    if (p->decryptor) dave.DecryptorDestroy(p->decryptor);
    p->decryptor = NULL;
}

void discord_voice_dave_close(uint64_t number) {
    struct slot *s = lock_session(number);
    if (!s) return;
    pthread_mutex_lock(&s->encryptor_lock);
    pthread_mutex_lock(&s->people_lock);
    for (size_t i = 0; i < s->count; i++) stop_hearing(&s->people[i]);
    free(s->people);
    s->people = NULL;
    s->count = s->room = 0;
    s->hearing = NOTHING;
    dave.EncryptorDestroy(s->encryptor);
    dave.SessionDestroy(s->session);
    if (s->answer) dave.Free(s->answer);
    s->session = s->encryptor = NULL;
    s->answer = NULL;
    s->answer_size = 0;
    s->round++;
    pthread_mutex_unlock(&s->people_lock);
    pthread_mutex_unlock(&s->encryptor_lock);
    unlock_session(s);
}

static int64_t keep(struct slot *s, uint8_t *answer, size_t size) {
    if (s->answer) dave.Free(s->answer);
    s->answer = answer;
    s->answer_size = answer ? size : 0;
    return (int64_t)s->answer_size;
}

/* Starts a new group, and returns the size of the key package to send. */
int64_t discord_voice_dave_begin(uint64_t number, uint32_t version, uint64_t group) {
    struct slot *s = lock_session(number);
    if (!s) return -1;
    dave.SessionReset(s->session);
    dave.SessionInit(s->session, (uint16_t)version, group, s->user);
    uint8_t *package = NULL;
    size_t size = 0;
    dave.SessionGetMarshalledKeyPackage(s->session, &package, &size);
    int64_t kept = keep(s, package, size);
    unlock_session(s);
    return kept;
}

/* Takes the last answer. `out` must have room for all of it. */
int64_t discord_voice_dave_take(uint64_t number, uint8_t *out, size_t room) {
    struct slot *s = lock_session(number);
    if (!s) return -1;
    int64_t size = -1;
    if (s->answer && s->answer_size <= room) {
        memcpy(out, s->answer, s->answer_size);
        size = (int64_t)s->answer_size;
    }
    keep(s, NULL, 0);
    unlock_session(s);
    return size;
}

/* Why the group last failed. */
int64_t discord_voice_dave_reason(uint64_t number, uint8_t *out, size_t room) {
    struct slot *s = lock_session(number);
    if (!s) return 0;
    int64_t size = give_text(s->reason, out, room);
    unlock_session(s);
    return size;
}

/* libdave 1.3.0 crashes if `size` is 0, so nothing empty reaches it, here and below. */
void discord_voice_dave_sender(uint64_t number, const uint8_t *data, size_t size) {
    struct slot *s = size ? lock_session(number) : NULL;
    if (!s) return;
    dave.SessionSetExternalSender(s->session, data, size);
    unlock_session(s);
}

/* Gives a member's decryptor the current key. libdave accepts the previous keys for ten more seconds. */
static void give_key(struct slot *s, struct person *p) {
    char id[24];
    snprintf(id, sizeof id, "%llu", (unsigned long long)p->user);
    void *ratchet = p->decryptor ? dave.SessionGetKeyRatchet(s->session, id) : NULL;
    if (!ratchet) return;
    dave.DecryptorTransitionToKeyRatchet(p->decryptor, ratchet);
    dave.KeyRatchetDestroy(ratchet);
}

/* Updates all decryptors after a key change. */
static void give_keys(struct slot *s) {
    pthread_mutex_lock(&s->people_lock);
    if (s->hearing != NOTHING) for (size_t i = 0; i < s->count; i++) give_key(s, &s->people[i]);
    pthread_mutex_unlock(&s->people_lock);
}

static void start_hearing(struct slot *s, struct person *p) {
    if (!p->decryptor) p->decryptor = dave.DecryptorCreate();
    if (p->decryptor) dave.DecryptorTransitionToPassthroughMode(p->decryptor, s->hearing == EVERYTHING);
}

static size_t place_of(struct slot *s, uint64_t user) {
    size_t i = 0;
    while (i < s->count && s->people[i].user != user) i++;
    return i;
}

static void add_person(struct slot *s, uint64_t user) {
    if (place_of(s, user) < s->count) return;
    if (s->count == s->room) {
        size_t room = s->room ? 2 * s->room : 8;
        struct person *more = realloc(s->people, room * sizeof *more);
        if (!more) return;
        s->people = more;
        s->room = room;
    }
    struct person *p = &s->people[s->count++];
    *p = (struct person){user, NULL};
    /* The key follows with the group change that adds them. */
    if (s->hearing != NOTHING) start_hearing(s, p);
}

static void remove_person(struct slot *s, uint64_t user) {
    size_t i = place_of(s, user);
    if (i == s->count) return;
    stop_hearing(&s->people[i]);
    s->people[i] = s->people[--s->count];
}

void discord_voice_dave_user(uint64_t number, uint64_t user, uint32_t is_here) {
    struct slot *s = lock_session(number);
    if (!s) return;
    char id[24];
    snprintf(id, sizeof id, "%llu", (unsigned long long)user);
    if (is_here) dave.SessionAddRecognizedUser(s->session, id);
    else dave.SessionRemoveRecognizedUser(s->session, id);
    pthread_mutex_lock(&s->people_lock);
    if (is_here) add_person(s, user);
    else remove_person(s, user);
    pthread_mutex_unlock(&s->people_lock);
    unlock_session(s);
}

void discord_voice_dave_hear(uint64_t number, uint32_t hearing) {
    struct slot *s = lock_session(number);
    if (!s) return;
    pthread_mutex_lock(&s->people_lock);
    bool is_new = s->hearing == NOTHING;
    s->hearing = hearing;
    for (size_t i = 0; i < s->count; i++) {
        struct person *p = &s->people[i];
        if (hearing == NOTHING) stop_hearing(p);
        else start_hearing(s, p);
        if (is_new) give_key(s, p);
    }
    pthread_mutex_unlock(&s->people_lock);
    unlock_session(s);
}

/* Returns the size of the commit to send, or 0 if there is none. */
int64_t discord_voice_dave_proposals(uint64_t number, const uint8_t *data, size_t size) {
    struct slot *s = size ? lock_session(number) : NULL;
    if (!s) return -1;
    uint8_t *commit = NULL;
    size_t commit_size = 0;
    dave.SessionProcessProposals(s->session, data, size, &commit, &commit_size);
    int64_t kept = keep(s, commit, commit_size);
    unlock_session(s);
    return kept;
}

/* 0 if the group has changed, 1 if the commit doesn't matter to us, and -1 if it failed. */
int32_t discord_voice_dave_commit(uint64_t number, const uint8_t *data, size_t size) {
    struct slot *s = size ? lock_session(number) : NULL;
    if (!s) return -1;
    void *result = dave.SessionProcessCommit(s->session, data, size);
    int32_t code = !result || dave.CommitResultIsFailed(result) ? -1 : dave.CommitResultIsIgnored(result) ? 1 : 0;
    if (result) dave.CommitResultDestroy(result);
    if (code == 0) give_keys(s);
    unlock_session(s);
    return code;
}

/* 0 if we are in the group now, and -1 if it failed. */
int32_t discord_voice_dave_welcome(uint64_t number, const uint8_t *data, size_t size) {
    struct slot *s = size ? lock_session(number) : NULL;
    if (!s) return -1;
    void *result = dave.SessionProcessWelcome(s->session, data, size);
    int32_t code = result ? 0 : -1;
    if (result) dave.WelcomeResultDestroy(result);
    if (code == 0) give_keys(s);
    unlock_session(s);
    return code;
}

/* Encrypts with the key of the current group from now on. -1 if there is none. */
int32_t discord_voice_dave_use_key(uint64_t number, uint32_t ssrc) {
    struct slot *s = lock_session(number);
    if (!s) return -1;
    void *ratchet = dave.SessionGetKeyRatchet(s->session, s->user);
    if (ratchet) {
        pthread_mutex_lock(&s->encryptor_lock);
        dave.EncryptorAssignSsrcToCodec(s->encryptor, ssrc, OPUS);
        dave.EncryptorSetPassthroughMode(s->encryptor, false);
        dave.EncryptorSetKeyRatchet(s->encryptor, ratchet);
        pthread_mutex_unlock(&s->encryptor_lock);
        dave.KeyRatchetDestroy(ratchet);
    }
    unlock_session(s);
    return ratchet ? 0 : -1;
}

/* Encrypts one packet, and returns its size, or a negative number if that failed. */
int64_t discord_voice_dave_encrypt(uint64_t number, uint32_t ssrc, const uint8_t *frame, size_t size, uint8_t *out,
                                   size_t room) {
    struct slot *s = slot_of(number);
    if (!s) return -100;
    int64_t written = -100;
    pthread_mutex_lock(&s->encryptor_lock);
    if (s->encryptor && s->round == (uint32_t)(number >> 32)) {
        size_t n = 0;
        int code = dave.EncryptorEncrypt(s->encryptor, AUDIO, ssrc, frame, size, out, room, &n);
        written = code ? -code : (int64_t)n;
    }
    pthread_mutex_unlock(&s->encryptor_lock);
    return written;
}

/* Decrypts a member's packet. Returns its size, or a negative number if it is invalid or a duplicate, or if the bot
 * isn't listening. */
int64_t discord_voice_dave_decrypt(uint64_t number, uint64_t user, const uint8_t *frame, size_t size, uint8_t *out,
                                   size_t room) {
    struct slot *s = size ? slot_of(number) : NULL;
    if (!s) return -100;
    int64_t written = -100;
    pthread_mutex_lock(&s->people_lock);
    size_t i = place_of(s, user);
    if (s->round == (uint32_t)(number >> 32) && i < s->count && s->people[i].decryptor) {
        size_t n = 0;
        int code = dave.DecryptorDecrypt(s->people[i].decryptor, AUDIO, frame, size, out, room, &n);
        written = code ? -code : (int64_t)n;
    }
    pthread_mutex_unlock(&s->people_lock);
    return written;
}
