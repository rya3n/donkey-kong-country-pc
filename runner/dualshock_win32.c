#define WIN32_LEAN_AND_MEAN
#include "dualshock_win32.h"
#include <stddef.h>
#include <xinput.h>
#include "desktop_input.h"

bool Rev1Ds4Register(HWND window) {
    /* Generic Desktop / Game Pad. Foreground only, including hot unplug. */
    RAWINPUTDEVICE device = { 1, 5, RIDEV_DEVNOTIFY, window };
    return RegisterRawInputDevices(&device, 1, sizeof device) != FALSE;
}

void Rev1Ds4Remove(Rev1DualShock *pad, HANDLE device) {
    if (pad->device == device) *pad = (Rev1DualShock){0};
}

uint32_t Rev1Ds4Poll(Rev1DualShock *pad, ULONGLONG now) {
    /* A DS4 streams reports even at rest. Release held input on a lost link. */
    if (pad->device && now - pad->last_report > 500) *pad = (Rev1DualShock){0};
    return pad->mask;
}

void Rev1Ds4Report(Rev1DualShock *pad, HANDLE device, const BYTE *data, size_t size, ULONGLONG now) {
    if (!size || !device) return;
    /* Shared stick/button layout follows one USB/basic BT or three enhanced BT bytes. */
    size_t offset = data[0] == 0x01 ? 1 : data[0] == 0x11 ? 3 : 0;
    if (!offset || size < offset + 6) return;
    const BYTE *p = data + offset;
    static const WORD hat[] = {
        1, 1 | 8, 8, 8 | 2, 2, 2 | 4, 4, 4 | 1, 0
    };
    unsigned direction = p[4] & 15;
    if (direction > 8) return;
    Rev1Ds4Poll(pad, now);
    if (pad->device && pad->device != device) return;
    pad->device = device;
    pad->last_report = now;
    WORD buttons = hat[direction];
    if (p[4] & 0x10) buttons |= XINPUT_GAMEPAD_X; /* square */
    if (p[4] & 0x20) buttons |= XINPUT_GAMEPAD_A; /* cross */
    if (p[4] & 0x40) buttons |= XINPUT_GAMEPAD_B; /* circle */
    if (p[4] & 0x80) buttons |= XINPUT_GAMEPAD_Y; /* triangle */
    if (p[5] & 0x01) buttons |= XINPUT_GAMEPAD_LEFT_SHOULDER;
    if (p[5] & 0x02) buttons |= XINPUT_GAMEPAD_RIGHT_SHOULDER;
    if (p[5] & 0x10) buttons |= XINPUT_GAMEPAD_BACK;
    if (p[5] & 0x20) buttons |= XINPUT_GAMEPAD_START;
    uint32_t mask = Dkc1MapGamepad(buttons, (p[0] - 128) * 256, (127 - p[1]) * 256,
                                  XINPUT_GAMEPAD_LEFT_THUMB_DEADZONE);
    if (!mask) pad->armed = true;
    pad->mask = pad->armed ? mask : 0;
}

void Rev1Ds4Input(Rev1DualShock *pad, HRAWINPUT input) {
    union { RAWINPUT raw; BYTE storage[4096]; } packet;
    UINT size = sizeof packet;
    UINT n = GetRawInputData(input, RID_INPUT, &packet, &size, sizeof(RAWINPUTHEADER));
    const size_t start = offsetof(RAWINPUT, data.hid.bRawData);
    if (n == (UINT)-1 || n < start || n > sizeof packet || packet.raw.header.dwType != RIM_TYPEHID)
        return;
    HANDLE device = packet.raw.header.hDevice;
    if (!device) return;
    if (device != pad->device) {
        RID_DEVICE_INFO info = {0};
        UINT bytes = info.cbSize = sizeof info;
        if (GetRawInputDeviceInfoW(device, RIDI_DEVICEINFO, &info, &bytes) == (UINT)-1 ||
            info.dwType != RIM_TYPEHID || info.hid.dwVendorId != 0x054c ||
            (info.hid.dwProductId != 0x05c4 && info.hid.dwProductId != 0x09cc)) return;
    }
    const RAWHID *hid = &packet.raw.data.hid;
    if (!hid->dwSizeHid || hid->dwCount > (n - start) / hid->dwSizeHid) return;
    ULONGLONG now = GetTickCount64();
    for (DWORD i = 0; i < hid->dwCount; ++i)
        Rev1Ds4Report(pad, device, packet.storage + start + i * hid->dwSizeHid, hid->dwSizeHid, now);
}
