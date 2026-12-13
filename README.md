# 🥭 MANGO

Modpack de **Minecraft 1.21.1** com foco em tecnologia, indústria, automação e exploração, gerenciado pelo [Packwiz](https://packwiz.infra.link/).

A proposta é oferecer uma experiência de progressão tecnológica com liberdade para explorar os mods e construir suas próprias soluções. As missões do **FTB Quests** servem como guia e ajudam a acompanhar a evolução, sem impor bloqueios gerais à jogabilidade.

## ⚙️ Características

- Progressão voltada para tecnologia, máquinas e automação.
- Exploração e desafios de diferentes mods.
- Missões organizadas pelo **FTB Quests**, com objetivos e dependências.
- Receitas e itens personalizados para a progressão da Mango Star.
- Experiência sandbox: as missões orientam o jogador, mas não obrigam a seguir um único caminho.

## 📋 Requisitos

| Item | Versão / recomendação |
| --- | --- |
| Minecraft | **1.21.1** |
| Mod Loader | **NeoForge 21.1.268** |
| Java | **21** |
| Memória alocada | **8 GB ou mais** |
| Launcher recomendado | **Prism Launcher** |

> A memória necessária pode variar conforme a quantidade de mods ativos e as configurações do jogo.

## 🛠️ Instalação

### 1. Criar a instância

1. Abra o **Prism Launcher**.
2. Crie uma nova instância de **Minecraft 1.21.1**.
3. Instale o **NeoForge 21.1.268** na instância.
4. Abra as configurações da instância e localize a opção para abrir a pasta do Minecraft.

### 2. Baixar o Packwiz Installer

Baixe o arquivo `packwiz-installer-bootstrap.jar` na [página oficial de releases](https://github.com/packwiz/packwiz-installer-bootstrap/releases).

Coloque o arquivo na pasta do Minecraft da instância criada.

### 3. Configurar a atualização automática

No Prism Launcher, abra:

**Editar Instância → Configurações → Comandos Personalizados**

Ative **Substituir configurações globais** e, no campo **Pré-lançamento**, adicione:

```text
"$INST_JAVA" -jar "packwiz-installer-bootstrap.jar" https://raw.githubusercontent.com/levinny21-dot/Mango/main/pack.toml
```

Salve as configurações e inicie a instância. Na primeira execução, o Packwiz fará o download dos mods e dos arquivos necessários.

## 🔄 Atualizações

Depois de configurar o instalador, basta iniciar o jogo pelo Prism Launcher. O Packwiz verifica o manifesto do modpack e baixa os arquivos adicionados ou modificados.

## 🧭 Missões e progressão

O **FTB Quests** reúne os capítulos de tecnologia e os demais desafios. As missões possuem objetivos e dependências para apresentar uma sequência recomendada, mas a proposta do modpack continua sendo sandbox: elas funcionam como orientação e não como um bloqueio geral dos conteúdos.

## 🐛 Problemas

Se encontrar erros, incompatibilidades ou dificuldades para instalar ou iniciar o modpack, abra uma [Issue no GitHub](https://github.com/levinny21-dot/Mango/issues), informando:

- O que você estava fazendo quando o erro aconteceu.
- A mensagem de erro, se houver.
- O arquivo `latest.log` ou o relatório de crash, quando disponível.

## 📌 Status

**Em desenvolvimento.**

O conteúdo, as missões e as configurações podem receber atualizações e correções durante o desenvolvimento.

---

**Mango** — tecnologia, automação e liberdade para construir do seu jeito.
