#!/usr/bin/env python3
"""
Migra config/ftbquests/quests/lang/pt_br.snbt (arquivo unico, formato antigo)
para o formato novo do FTB Quests 1.21:

    lang/pt_br/chapter.snbt
    lang/pt_br/chapter_group.snbt
    lang/pt_br/chapters/<arquivo_do_capitulo>.snbt

Uso (na raiz do repositorio mango):
    python migrar_lang_ftbquests.py
    python migrar_lang_ftbquests.py caminho/para/config/ftbquests/quests

Depois rode `packwiz refresh` e faca commit/push.
"""
import re
import sys
from pathlib import Path

quests_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "config/ftbquests/quests")
lang_dir = quests_dir / "lang"
old_file = lang_dir / "pt_br.snbt"
chapters_dir = quests_dir / "chapters"
new_dir = lang_dir / "pt_br"

if not old_file.exists():
    sys.exit(f"Nao encontrei {old_file}. Rode na raiz do repositorio.")
if not chapters_dir.is_dir():
    sys.exit(f"Nao encontrei a pasta {chapters_dir}.")

# 1) Descobre a qual capitulo pertence cada ID (quest, task, reward...)
id_to_chapter = {}
for ch in sorted(chapters_dir.glob("*.snbt")):
    text = ch.read_text(encoding="utf-8")
    for m in re.finditer(r'\bid:\s*"([0-9A-Za-z]+)"', text):
        id_to_chapter.setdefault(m.group(1).upper(), ch.stem)

# 2) Le o arquivo antigo (uma entrada por linha: chave: valor)
entry_re = re.compile(r'^\s*(chapter_group|chapter|quest|task|reward)\.([0-9A-Za-z]+)\.(\S+?):\s*(.+?)\s*$')
chapter_lines, group_lines = [], []
per_chapter = {}
unmapped = []

for raw in old_file.read_text(encoding="utf-8").splitlines():
    if not raw.strip() or raw.strip() in ("{", "}"):
        continue
    m = entry_re.match(raw)
    if not m:
        print(f"[aviso] linha ignorada: {raw[:80]}")
        continue
    kind, ident, field, value = m.groups()
    line = f"\t{kind}.{ident}.{field}: {value}"
    if kind == "chapter":
        chapter_lines.append(line)
    elif kind == "chapter_group":
        group_lines.append(line)
    else:
        stem = id_to_chapter.get(ident.upper())
        if stem is None:
            unmapped.append(raw.strip())
        else:
            per_chapter.setdefault(stem, []).append(line)


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("{\n" + "\n".join(lines) + "\n}\n", encoding="utf-8", newline="\n")


write(new_dir / "chapter.snbt", chapter_lines)
write(new_dir / "chapter_group.snbt", group_lines)
for stem, lines in per_chapter.items():
    write(new_dir / "chapters" / f"{stem}.snbt", lines)

# 3) Fallback de idioma, para os nomes aparecerem mesmo se o jogo nao estiver em pt_br
data_file = quests_dir / "data.snbt"
if data_file.exists():
    data = data_file.read_text(encoding="utf-8")
    new_data = re.sub(r'fallback_locale:\s*"[^"]*"', 'fallback_locale: "pt_br"', data)
    if new_data != data:
        data_file.write_text(new_data, encoding="utf-8", newline="\n")
        print('data.snbt: fallback_locale definido como "pt_br"')

# 4) Remove o arquivo antigo (o historico do git guarda a versao anterior)
if unmapped:
    print(f"\n[ATENCAO] {len(unmapped)} entradas sem capitulo correspondente; "
          "o arquivo antigo foi MANTIDO. Entradas:")
    for u in unmapped[:20]:
        print("  ", u)
else:
    old_file.unlink()
    print("Arquivo antigo pt_br.snbt removido.")

print(f"\nConcluido: {len(chapter_lines)} capitulos, {len(group_lines)} grupos, "
      f"{len(per_chapter)} arquivos em lang/pt_br/chapters/.")
print("Proximo passo: rode `packwiz refresh`, depois commit e push.")
