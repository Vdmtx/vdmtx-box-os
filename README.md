# VDMTX Box OS — Home Edition Alpha 0.1

Sistema experimental Armbian Debian 13 para RK322x, ARMv7, 1 GB RAM. Launcher leve em português, filmes locais, navegação, arcade e serviços locais.

## Compilação
Actions > Box OS Alpha - RK3229. A compilação usa a ação oficial Armbian e, se bem-sucedida, publica imagem .img.xz e checksum em Releases como pré-release. Também pode ser iniciada manualmente. A referência upstream main é mutável nesta alpha.

## Segurança
- Receita de build, não firmware validado. Não grave o ZIP de código.
- Antes do primeiro boot, faça backup integral da NAND original pelo Multitool RK322x. Não use Jump Start, Erase flash, steP-nand ou armbian-install. Nenhum script de gravação da NAND está incluído.
- Desconecte o pendrive de filmes e demais unidades antes de gravar a mídia de teste. Use somente mídia confiável e vazia. A gravação apaga a mídia escolhida.
- Boot USB com NAND original ainda não confirmado. Se não iniciar, pare. Pode ser necessário microSD.
- Primeiro boot em console: crie conta e senha próprias no assistente Armbian, execute sudo boxos-ativar-interface e faça login gráfico. Não há senha compartilhada.
- Teste Ethernet, HDMI, áudio, USB, temperatura e RAM antes de Wi-Fi. Não selecione um chip Wi-Fi por tentativa. A variante física ainda não foi confirmada.
- Para testar a biblioteca de filmes depois de validar o boot, identifique sua partição com lsblk e monte somente leitura com udisksctl mount -b /dev/sdXN -o ro (substitua o exemplo pelo dispositivo correto). Não formate nem repare a unidade. Montagem automática somente leitura ainda não implementada.

## Componentes
- Launcher Tk/Openbox tela cheia, mouse e setas/Enter; gamepad e controle remoto pendentes.
- Firefox ESR, MPV, PCManFM, 7-Zip, RetroArch (FBNeo se disponível via apt), Rclone, Nginx, SSH/SFTP, Samba instalado mas desativado, NetworkManager.
- MPV busca legendas internas e externas e, na ausência, tenta Subliminal (PT-BR, PT, EN). B força busca. Cache local, não no pendrive de filmes. Envia metadados/hash a provedores; cobertura e autenticação variam. Sem garantia de OpenSubtitles.com. Remova --script de boxos-player para desativar.
- Nginx serve página de teste local; importação do host GoldHEN pendente. Não exponha portas à internet.
- Drive via navegador; Rclone exige OAuth manual. Nenhuma sincronização automática. Samba não compartilha arquivos pessoais automaticamente. Use SFTP em vez de FTP sem criptografia.
- Nenhuma ROM de jogo, filme, credencial ou firmware privado incluído.

## Validação pendente
Build e checksum; boot externo sem alterar NAND; interface, teclado/mouse, rede, Wi-Fi, HDMI, áudio, USB; reprodução 720p/1080p e legendas; HTTP/SFTP; arcade e estabilidade. A aceleração de vídeo depende dos drivers.

Referências: https://armbian.com/boards/rk322x-box ; https://docs.armbian.com/build-framework/getting-started/ ; https://docs.armbian.com/build-framework/user-configurations/ ; https://forum.armbian.com/topic/34923-csc-armbian-for-rk322x-tv-box-boards/
