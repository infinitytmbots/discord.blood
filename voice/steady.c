/* Lets the thread that sends the sound go first, so that a busy computer doesn't make the sound stutter. */
#if !defined(_GNU_SOURCE)
#define _GNU_SOURCE
#endif
#if defined(__APPLE__) && !defined(_DARWIN_C_SOURCE)
#define _DARWIN_C_SOURCE
#endif
#include <pthread.h>
#include <stdint.h>
#if defined(__APPLE__)
#include <mach/mach.h>
#include <mach/mach_time.h>
#include <mach/thread_policy.h>

/* macOS wakes threads up to 10 ms late to save power, unless they say that they can't wait. Returns whether it worked. */
int32_t discord_voice_steady(uint32_t on) {
    thread_t me = pthread_mach_thread_np(pthread_self());
    if (!on) {
        thread_standard_policy_data_t usual = {0};
        return thread_policy_set(me, THREAD_STANDARD_POLICY, (thread_policy_t)&usual, THREAD_STANDARD_POLICY_COUNT) == KERN_SUCCESS;
    }
    mach_timebase_info_data_t base;
    mach_timebase_info(&base);
    double ms = 1e6 * base.denom / base.numer;
    /* Every 20 ms, for up to 1 ms, which has to be over 5 ms after it began. */
    thread_time_constraint_policy_data_t wish = {(uint32_t)(20 * ms), (uint32_t)ms, (uint32_t)(5 * ms), 1};
    return thread_policy_set(me, THREAD_TIME_CONSTRAINT_POLICY, (thread_policy_t)&wish, THREAD_TIME_CONSTRAINT_POLICY_COUNT) == KERN_SUCCESS;
}
#else
#include <sched.h>
#include <string.h>

/* Linux allows this only to programs with the right to it (CAP_SYS_NICE, or RLIMIT_RTPRIO). The sound is also fine
 * without it, unless the computer is very busy. Returns whether it worked. */
int32_t discord_voice_steady(uint32_t on) {
    struct sched_param wish;
    memset(&wish, 0, sizeof wish);
    wish.sched_priority = on ? sched_get_priority_min(SCHED_RR) : 0;
    return pthread_setschedparam(pthread_self(), on ? SCHED_RR : SCHED_OTHER, &wish) == 0;
}
#endif
