# Attach the notices to the standalone Windows executable and the portable ZIP.
set(NOTICES "Donkey Kong Country - PT-BR | https://github.com/rya3n/donkey-kong-country-pc\n")
string(APPEND NOTICES "Projeto independente de uso nao comercial. Avisos dos projetos de origem.\n")
foreach(DOC IN ITEMS
    upstream/LICENSE upstream/THIRD_PARTY_NOTICES.md
    upstream/snesrecomp/LICENSE upstream/snesrecomp/THIRD_PARTY_ATTRIBUTION.md
    upstream/snesrecomp/third_party/psxrecomp_color_lut/LICENSE-MIT.txt
    upstream/snesrecomp/third_party/psxrecomp_color_lut/LICENSE-APACHE-2.0.txt
    upstream/snesrecomp/third_party/psxrecomp_color_lut/LICENSE-POLYFORM-NONCOMMERCIAL-1.0.0.txt)
    set(PATH_DOC "${CMAKE_CURRENT_SOURCE_DIR}/${DOC}")
    set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${PATH_DOC}")
    file(READ "${PATH_DOC}" BODY)
    string(APPEND NOTICES "\n===== ${DOC} =====\n\n${BODY}\n")
endforeach()
file(CONFIGURE OUTPUT "LICENCAS.txt" CONTENT "@NOTICES@" @ONLY NEWLINE_STYLE UNIX)
string(HEX "${NOTICES}" BYTES)
string(REGEX REPLACE "(..)" "0x\\1," BYTES "${BYTES}")
file(CONFIGURE OUTPUT "rev1_notices.h"
    CONTENT "static const unsigned char rev1_notices[] = { @BYTES@ };\n" @ONLY)
target_include_directories(dkc_rev1_desktop PRIVATE "${CMAKE_CURRENT_BINARY_DIR}")
