/* Cartridge SRAM integration. Atomic I/O is the pinned MIT desktop_sram module.
 * This adapter keeps Rev 1 data isolated and protects one active writer.
 */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <process.h>
#include <stdio.h>
#include <string.h>
#include "common_rtl.h"
#include "desktop_sram.h"
#include "usa_rev1_saves.h"

static Dkc1SramStore s_store;
static HANDLE s_lock = INVALID_HANDLE_VALUE;
static int s_enabled;
/* Only the writer accesses s_store until the main thread joins it. The
 * worker never reads live cartridge RAM or calls the window procedure. */
static HANDLE s_writer;
static uint8_t s_snapshot[kDkc1SramSize];
static char s_write_error[512];
static int s_write_ok;

static int Fail(char *error, size_t size, const char *message) {
    if (error && size) snprintf(error, size, "%s", message);
    return 0;
}

int Rev1SavesOpen(const wchar_t *directory, char *error, size_t size) {
    if (s_enabled || s_lock != INVALID_HANDLE_VALUE)
        return Fail(error, size, "O salvamento ja esta aberto neste processo.");
    if (!directory || !SetCurrentDirectoryW(directory))
        return Fail(error, size, "Nao foi possivel abrir a pasta de dados do jogo.");
    if (!CreateDirectoryW(L"saves", NULL) && GetLastError() != ERROR_ALREADY_EXISTS)
        return Fail(error, size, "Nao foi possivel criar a pasta de saves.");
    s_lock = CreateFileW(L"saves/session.lock", GENERIC_READ | GENERIC_WRITE,
        FILE_SHARE_READ, NULL, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL);
    if (s_lock == INVALID_HANDLE_VALUE)
        return Fail(error, size, "Nao foi possivel reservar os saves. Feche outra janela do jogo que use esta pasta e tente novamente.");
    if (!Dkc1SramLoad(&s_store, g_sram, (size_t)g_sram_size, error, size)) {
        Rev1SavesClose();
        return 0;
    }
    DWORD attributes = GetFileAttributesW(L"saves/save.srm");
    if (attributes != INVALID_FILE_ATTRIBUTES &&
        !CopyFileW(L"saves/save.srm", L"saves/save.srm.bak", FALSE)) {
        Rev1SavesClose();
        return Fail(error, size, "Nao foi possivel criar o backup do save. O arquivo original foi preservado.");
    }
    s_enabled = 1;
    fprintf(stderr, "[rev1-saves] enabled; backup at saves/save.srm.bak\n");
    return 1;
}

static unsigned __stdcall WriteSnapshot(void *unused) {
    (void)unused;
    s_write_ok = Dkc1SramFlush(&s_store, s_snapshot, sizeof s_snapshot, true,
                               s_write_error, sizeof s_write_error);
    return 0;
}

static int JoinWriter(char *error, size_t size) {
    if (!s_writer) return 1;
    if (WaitForSingleObject(s_writer, INFINITE) != WAIT_OBJECT_0)
        return Fail(error, size, "Nao foi possivel aguardar a gravacao.");
    CloseHandle(s_writer);
    s_writer = NULL;
    return s_write_ok || Fail(error, size, s_write_error);
}

int Rev1SavesSubmit(char *error, size_t size) {
    if (!s_enabled) return 1;
    if (!g_sram || g_sram_size != kDkc1SramSize)
        return Fail(error, size, "Tamanho de save inesperado.");
    if (s_writer) {
        /* Poll identical frames without blocking. Serialize distinct saves
         * so an older snapshot can never replace a newer one. */
        if (!memcmp(s_snapshot, g_sram, sizeof s_snapshot) &&
            WaitForSingleObject(s_writer, 0) == WAIT_TIMEOUT) return 1;
        if (!JoinWriter(error, size)) return 0;
    }
    if (!memcmp(s_store.persisted, g_sram, sizeof s_snapshot)) return 1;
    memcpy(s_snapshot, g_sram, sizeof s_snapshot);
    s_writer = (HANDLE)_beginthreadex(NULL, 0, WriteSnapshot, NULL, 0, NULL);
    if (!s_writer) return Rev1SavesFlush(1, error, size);
    return 1;
}

int Rev1SavesFlush(int force, char *error, size_t size) {
    if (!JoinWriter(error, size)) return 0;
    return !s_enabled || Dkc1SramFlush(&s_store, g_sram, (size_t)g_sram_size,
                                      force != 0, error, size);
}

int Rev1SavesEnabled(void) { return s_enabled; }

void Rev1SavesClose(void) {
    /* Normal exit already flushed. On a core error only finish the last
     * good snapshot, never write the failed frame. */
    if (!JoinWriter(NULL, 0) && s_writer) return;
    s_enabled = 0;
    memset(&s_store, 0, sizeof s_store);
    if (s_lock != INVALID_HANDLE_VALUE) { CloseHandle(s_lock); s_lock = INVALID_HANDLE_VALUE; }
}
