#ifndef DKC_REV1_DUALSHOCK_WIN32_H
#define DKC_REV1_DUALSHOCK_WIN32_H

#include <windows.h>
#include <stdbool.h>
#include <stdint.h>

typedef struct Rev1DualShock {
    HANDLE device;
    ULONGLONG last_report;
    uint32_t mask;
    bool armed;
} Rev1DualShock;

bool Rev1Ds4Register(HWND window);
void Rev1Ds4Input(Rev1DualShock *pad, HRAWINPUT input);
void Rev1Ds4Remove(Rev1DualShock *pad, HANDLE device);
void Rev1Ds4Report(Rev1DualShock *pad, HANDLE device, const BYTE *data, size_t size, ULONGLONG now);
uint32_t Rev1Ds4Poll(Rev1DualShock *pad, ULONGLONG now);

#endif
