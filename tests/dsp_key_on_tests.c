#include <stdio.h>
#include "dsp.h"

/* The trace module expects a guest clock and locks. This fixture is single-threaded. */
int snes_frame_counter;
void RtlApuLock(void) {}
void RtlApuUnlock(void) {}

#define CHECK(test) do { if (!(test)) { \
    fprintf(stderr, "line %d: %s\n", __LINE__, #test); return 1; \
} } while (0)

static int check_restart(int ch, int direct_gain, int previous) {
    static uint8_t ram[65536];
    Dsp *dsp = dsp_init(ram);
    dsp_reset(dsp);
    dsp_write(dsp, 0x6c, 0x20); /* unmute, disable echo writes */
    dsp_write(dsp, 0x0c, 100);
    dsp_write(dsp, 0x1c, 100);
    dsp_write(dsp, ch * 16, 90);
    dsp_write(dsp, ch * 16 + 1, 80);
    dsp_write(dsp, ch * 16 + 5, direct_gain ? 0 : 0x8f);
    dsp_write(dsp, ch * 16 + 7, 0x7f);
    DspChannel *voice = &dsp->channel[ch];
    for (int i = 0; i < 19; ++i) voice->decodeBuffer[i] = previous;
    voice->gain = 1024;
    dsp_write(dsp, 0x4c, 1 << ch);
    dsp_cycle(dsp); /* pending until the next key poll */
    CHECK(voice->keyOn && voice->sampleOut != 0);
    dsp_cycle(dsp);
    CHECK(!voice->keyOn && voice->gain != 0);
    CHECK(voice->sampleOut == 0);
    CHECK(dsp_read(dsp, ch * 16 + 9) == 0);
    dsp_cycle(dsp);
    int16_t pcm[6];
    CHECK(dsp_getSamples(dsp, pcm, 3) == 3);
    CHECK(pcm[0] != 0 && pcm[1] != 0);
    CHECK(pcm[2] == 0 && pcm[3] == 0 && pcm[4] == 0 && pcm[5] == 0);
    dsp_free(dsp);
    return 0;
}

int main(void) {
    for (int ch = 0; ch < 8; ++ch) {
        CHECK(check_restart(ch, 0, 6000) == 0);
        CHECK(check_restart(ch, 1, -6000) == 0);
    }
    return 0;
}
