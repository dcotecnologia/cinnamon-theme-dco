# cinnamon-theme-dco

![Thumbnail](cinnamon/thumbnail.png)

**DCO** é um tema escuro para o Cinnamon, derivado do Mint-Y-Dark-Blue, com a barra e o menu inspirados no Windows 11 (modo escuro). Acompanha o pacote de ícones **Slot-Light-Icons** e um applet de menu que abre centralizado na tela.

## Screenshots

**Barra (painel)**

![Painel](docs/panel.png)

**Menu**

![Menu](docs/start-menu.png)

## O que está incluído

| Item | Descrição |
| --- | --- |
| Tema GTK 2/3/4 e libadwaita | Base Mint-Y-Dark-Blue, renomeada para DCO |
| Tema do shell (`cinnamon/`) | Painel de 48 px, translúcido, ícones de 24 px, botões com cantos arredondados e indicador azul na janela ativa. Menus e popups em estilo Windows 11 |
| Bordas de janela (`metacity-1/`) | As do Mint-Y |
| Ícones (`icons/Slot-Light-Icons`) | Pacote de ícones padrão do tema |
| Applet de menu (`applets/menu@cinnamon.org`) | Menu do Cinnamon alterado para abrir centralizado no monitor |
| Ícone do Iniciar (`assets/start.svg`) | Tux |

## Requisitos

- Cinnamon 6.x (testado no 6.6.9)
- Fonte Segoe UI é opcional; sem ela o painel usa Noto Sans

## Instalação

```bash
git clone git@github.com:dcotecnologia/cinnamon-theme-dco.git ~/Workspace/dco/cinnamon-theme-dco
cd ~/Workspace/dco/cinnamon-theme-dco
./install.sh --apply
```

Sem `--apply`, o script só instala (links em `~/.themes` e `~/.local/share/icons` e o applet em `~/.local/share/cinnamon/applets`) e você escolhe o tema em **Configurações → Temas**.

Depois, recarregue o Cinnamon com `Ctrl+Alt+Esc`.

### Ajustes manuais no painel

Algumas coisas ficam nas configurações do Cinnamon, não no tema:

- Painel na parte de baixo da tela, com altura de 48 px.
- Menu e **Grouped window list** na zona central do painel.
- Ícones da zona central em 24 px (`org.cinnamon panel-zone-icon-sizes`).
- Título dos botões da lista de janelas desativado.
- Ícone do menu apontando para `assets/start.svg` (configuração do applet Menu).
- Relógio com formato `%H:%M\n%d/%m/%Y`.

## Pacotes

Também dá para empacotar o tema para as principais famílias de distribuições Linux (`make help` lista tudo):

| Comando | Resultado | Distribuições |
| --- | --- | --- |
| `make deb` | `dist/dco-cinnamon-theme_<versão>_all.deb` | Debian, Ubuntu, Linux Mint |
| `make rpm` | `dist/dco-cinnamon-theme-<versão>-1.noarch.rpm` | Fedora (precisa do `rpmbuild`) |
| `make arch` | `dist/dco-cinnamon-theme-<versão>-1-any.pkg.tar.zst` | Arch Linux, Manjaro (precisa do `zstd`) |
| `make tar` | `dist/dco-cinnamon-theme-<versão>.tar.gz` | qualquer uma |
| `make packages` | todos os anteriores | |

Os pacotes instalam o tema em `/usr/share/themes/DCO` e os ícones em `/usr/share/icons`. Depois de instalar, cada usuário roda `dco-theme-setup --apply` para instalar o applet do menu centralizado e ativar o tema.

Os pacotes de cada versão são gerados pelo workflow **Release** quando se envia uma tag `v*` e ficam na página de releases do repositório. A versão está no arquivo `VERSION` e deve ser igual à da tag.

## Desinstalação

```bash
./uninstall.sh --restore
```

Isso remove os links e o applet instalados e volta para o Mint-Y-Dark-Blue. Sem `--restore`, as configurações atuais do Cinnamon não são alteradas. Reinicie o Cinnamon (`Ctrl+Alt+Esc`) depois.

## Limitações

- O Cinnamon não faz desfoque (acrílico/mica) no painel; há só transparência.
- O indicador da janela ativa ocupa a largura inteira do botão, não a pílula curta do Windows 11.
- O menu mantém o layout do Cinnamon, sem a grade de apps fixados do Windows 11.

## Créditos

- Base: [Mint-Y](https://github.com/linuxmint/mint-y-theme), do Linux Mint (GPL-3.0).
- Ícones: Slot-Light-Icons, por l4k1. Consulte a licença do pacote em `icons/Slot-Light-Icons`.
