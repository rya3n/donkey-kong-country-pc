"""Stage a private portable copy and a separate ROM-free Windows test archive."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
GAME = "Donkey Kong Country.exe"
ROM = "Donkey Kong Country (USA) (Rev 1).sfc"
FOLDER = "Donkey Kong Country - PT-BR"
GUIDE = "LEIA-ME.txt"
NOTICES = "LICENCAS.txt"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def stage(parent, executable, rom, *, expected_exe, expected_rom, notices):
    """Only package exact, reviewed inputs. Never collect files from a profile."""
    sha = digest(executable)
    if sha != expected_exe.lower():
        raise ValueError("Unexpected executable SHA-256")
    if digest(rom) != expected_rom.lower():
        raise ValueError("Expected the headerless USA Rev 1 ROM")

    if not notices.strip() or notices.rstrip() not in executable:
        raise ValueError("Missing or mismatched embedded notices")

    output = parent / f"Windows-PT-BR-{sha[:8]}"
    output.mkdir(parents=True, exist_ok=False)
    local = output / "Jogar"
    local.mkdir()
    (local / GAME).write_bytes(executable)
    (local / ROM).write_bytes(rom)

    guide = f"""DONKEY KONG COUNTRY   |   EDIÇÃO PT-BR   |   WINDOWS x64
Pacote portátil   •   {sha[:8]}

COMO ABRIR

1. Extraia a pasta inteira para um local onde você possa salvar arquivos.
2. Coloque sua própria ROM USA v1.1 (Rev 1), sem cabeçalho, ao lado do
   executável. Use exatamente este nome
   {ROM}
3. Dê dois cliques em {GAME}

O ZIP não contém a ROM. Não é preciso abrir um terminal.
O progresso e a opção de imagem ficam na pasta data. Ao mover o jogo,
leve essa pasta junto. Conserve seus saves anteriores em local seguro.

CONTROLES

Setas   Mover                  Enter   Iniciar ou pausar
Z       Pular                  X       Correr ou rolar
C       Trocar personagem      F6      Alternar entre preencher e 4:3
F11     Tela cheia             Esc     Sair

DualShock 4    Direcional ou analógico esquerdo para mover
               ✕ para pular, □ para correr, ○ para trocar, Options para pausar
Solte os comandos ao conectar ou voltar para a janela. Se houver
um controle XInput conectado, ele tem prioridade sobre o DualShock 4.

Projeto independente de uso não comercial. Consulte LICENCAS.txt.

TESTE EM OUTRO PC

Use um Windows sem ferramentas de desenvolvimento e uma pasta nova.
Confira os menus em português, o teclado, o som dos pulos e a entrada
e saída do primeiro bônus. Use F6 para escolher 4:3. Salve na Candy em
um slot vazio e feche com Esc. Abra de novo, confira se a tela continua
em 4:3 e carregue o progresso salvo.

Informe a versão do Windows, o que passou e em qual etapa houve falha.
Se aparecer uma mensagem de erro, copie o texto. Não envie ROM ou saves.

SHA-256 do executável
{sha}
"""
    # Never build a ZIP by walking the local directory. It contains private data.
    members = {f"{FOLDER}/{GAME}": executable,
               f"{FOLDER}/{NOTICES}": notices,
               f"{FOLDER}/{GUIDE}": guide.replace("\n", "\r\n").encode("utf-8-sig")}
    archive = output / "DKC-PT-BR-Windows-x64.zip"
    with ZipFile(archive, "x") as package:
        for name, data in members.items():
            package.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    with ZipFile(archive) as package:
        if package.namelist() != list(members) or any(
                package.read(k) != v for k, v in members.items()):
            raise ValueError("Test archive verification failed")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected-exe", required=True, help="Reviewed executable SHA-256")
    args = parser.parse_args()
    profile = json.loads((ROOT / "config/roms/usa-rev1.json").read_text(encoding="utf-8"))
    print(stage(ROOT / "artifacts",
                (ROOT / "build/ptbr-pilot/DKC-Rev1-PTBR-Piloto.exe").read_bytes(),
                (ROOT / ROM).read_bytes(), expected_exe=args.expected_exe,
                expected_rom=profile["sha256"],
                notices=(ROOT / "build/ptbr-pilot/LICENCAS.txt").read_bytes()))
