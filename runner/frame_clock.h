#pragma once

/* Both deadlines use performance-counter ticks. Keep the original timeline
 * across short stalls, but never run a burst of guest frames after a pause. */
typedef struct {
    double target;
    double deadline;
} Rev1FrameClock;

static inline void Rev1FrameReset(Rev1FrameClock *clock, double now) {
    clock->target = clock->deadline = now;
}

static inline void Rev1FrameAdvance(Rev1FrameClock *clock, double period,
                                    double started, double finished) {
    clock->target += period;
    /* Leave long stalls behind. The first new frame may start immediately
     * if a full period has already elapsed since the last start. */
    if (finished - clock->target >= 2.0 * period) {
        double restart = started + period;
        Rev1FrameReset(clock, restart > finished ? restart : finished);
        return;
    }
    /* Recover at most 1/16 of a period per frame, never ahead of target. */
    double earliest = started + period * (15.0 / 16.0);
    clock->deadline = earliest > clock->target ? earliest : clock->target;
    if (clock->deadline < finished) clock->deadline = finished;
}
