#include "frame_clock.h"
#include <stdio.h>
#include <stdlib.h>

#define CHECK(expr) do { \
    if (!(expr)) { \
        fprintf(stderr, "line %d: %s\n", __LINE__, #expr); \
        exit(EXIT_FAILURE); \
    } \
} while (0)

int main(void) {
    const double period = 1000.0 / 60.0988;
    Rev1FrameClock clock;
    Rev1FrameReset(&clock, 0);
    /* Normal timer jitter must not shift the cadence. */
    for (int i = 0; i < 600; ++i) {
        double start = clock.deadline + 0.4;
        Rev1FrameAdvance(&clock, period, start, start + 7);
        CHECK(clock.deadline == clock.target);
    }
    CHECK(clock.deadline > 600 * period - 0.000001);
    CHECK(clock.deadline < 600 * period + 0.000001);

    /* A frame that fills the period is already due, as is a slow bonus frame. */
    Rev1FrameReset(&clock, 0);
    Rev1FrameAdvance(&clock, period, 0, period);
    CHECK(clock.deadline == period);
    for (int i = 0; i < 5; ++i) {
        double start = clock.deadline;
        Rev1FrameAdvance(&clock, period, start, start + 17.1);
        CHECK(clock.deadline == start + 17.1);
    }

    /* Synchronous save followed by a busy frame. Recover gradually. */
    Rev1FrameReset(&clock, 0);
    Rev1FrameAdvance(&clock, period, 0, 31.42);
    CHECK(clock.deadline == 31.42);
    for (int i = 0; i < 32; ++i) {
        double start = clock.deadline;
        Rev1FrameAdvance(&clock, period, start, start + 14.04);
        CHECK(clock.deadline >= start + period * 15 / 16);
        CHECK(clock.deadline >= clock.target);
    }
    CHECK(clock.deadline == clock.target);
    CHECK(clock.deadline < 33 * period + 0.000001);

    /* A blocked host or a late wake must not create catch-up frames. */
    Rev1FrameReset(&clock, 0);
    Rev1FrameAdvance(&clock, period, 0, 200);
    CHECK(clock.deadline == 200 && clock.target == 200);
    Rev1FrameAdvance(&clock, period, 500, 504);
    CHECK(clock.deadline == 500 + period && clock.target == clock.deadline);
    Rev1FrameReset(&clock, 900);
    CHECK(clock.deadline == 900 && clock.target == 900);
    return EXIT_SUCCESS;
}
