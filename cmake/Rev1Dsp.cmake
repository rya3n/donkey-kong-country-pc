# Keep the pinned upstream checkout untouched. Both hosts and the regression
# fixture must use the same DSP implementation.
set(upstream_dsp "${SNESRECOMP_RUNNER_ROOT}/src/snes/dsp.c")
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${upstream_dsp}")
file(READ "${upstream_dsp}" dsp_source)

# dsp_cycleChannel interpolates before polling KON. Clearing the old BRR
# buffer alone leaves the already interpolated value in 'sample', so the
# new envelope amplifies one sample of the previous note.
set(key_on_clear "memset(dsp->channel[ch].decodeBuffer, 0, sizeof(dsp->channel[ch].decodeBuffer));")
string(FIND "${dsp_source}" "${key_on_clear}" first_clear)
string(FIND "${dsp_source}" "${key_on_clear}" last_clear REVERSE)
if(NOT upstream_dsp IN_LIST ENGINE_SOURCES OR first_clear EQUAL -1 OR NOT first_clear EQUAL last_clear)
    message(FATAL_ERROR "Review the Rev 1 DSP key-on fix against the current engine")
endif()
string(REPLACE "${key_on_clear}" "${key_on_clear}\n      sample = 0;" dsp_source "${dsp_source}")
set(REV1_DSP_SOURCE "${CMAKE_CURRENT_BINARY_DIR}/rev1_dsp.c")
file(CONFIGURE OUTPUT "${REV1_DSP_SOURCE}" CONTENT "${dsp_source}" @ONLY)
list(REMOVE_ITEM ENGINE_SOURCES "${upstream_dsp}")
list(APPEND ENGINE_SOURCES "${REV1_DSP_SOURCE}")
unset(dsp_source)
