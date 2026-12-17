# Keep the pinned upstream checkout untouched. Rev 1 steps the guest and
# drains PCM synchronously on the same thread; WinMM owns the playback
# reserve, so holding four native blocks (2136 pairs, ~52 ms steady-state)
# inside the DSP ring adds redundant A/V latency without protecting the
# host against Windows stalls.
set(upstream_rtl "${SNESRECOMP_RUNNER_ROOT}/src/common_rtl.c")
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${upstream_rtl}")
file(READ "${upstream_rtl}" rtl_source)

set(audio_ring_target "#define RTL_AUDIO_TARGET_NATIVES 2136u /* 4 native blocks, ~67 ms cushion */")
string(FIND "${rtl_source}" "${audio_ring_target}" first_target)
string(FIND "${rtl_source}" "${audio_ring_target}" last_target REVERSE)
if(NOT upstream_rtl IN_LIST ENGINE_SOURCES OR first_target EQUAL -1 OR NOT first_target EQUAL last_target)
    message(FATAL_ERROR "Review the Rev 1 synchronous audio ring target against the current engine")
endif()
string(REPLACE "${audio_ring_target}"
    "#define RTL_AUDIO_TARGET_NATIVES 560u /* synchronous host: 1 block + 26 pairs (~1.4 ms steady cushion) */"
    rtl_source "${rtl_source}")
set(REV1_COMMON_RTL_SOURCE "${CMAKE_CURRENT_BINARY_DIR}/rev1_common_rtl.c")
file(CONFIGURE OUTPUT "${REV1_COMMON_RTL_SOURCE}" CONTENT "${rtl_source}" @ONLY)
list(REMOVE_ITEM ENGINE_SOURCES "${upstream_rtl}")
list(APPEND ENGINE_SOURCES "${REV1_COMMON_RTL_SOURCE}")
unset(rtl_source)
