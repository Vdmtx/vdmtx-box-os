#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y --no-install-recommends \
  xserver-xorg xinit xauth x11-xserver-utils openbox lightdm lightdm-gtk-greeter \
  python3-tk fonts-dejavu-core firefox-esr mpv pcmanfm xterm \
  udisks2 gvfs gvfs-backends dbus-x11 lxpolkit \
  network-manager nginx openssh-server samba rclone \
  retroarch retroarch-assets subliminal 7zip alsa-utils pulseaudio \
  usbutils iw ca-certificates
if apt-cache show libretro-fbneo >/dev/null 2>&1; then
  apt-get install -y --no-install-recommends libretro-fbneo || echo 'FBNeo indisponivel; adicionar core depois.'
fi
cp -a /tmp/overlay/boxos/. /
chmod 755 /usr/local/bin/boxos-* /opt/boxos/launcher.py /opt/boxos/subtitle.py
mkdir -p /srv/boxos/host /srv/boxos/share
chmod 0755 /srv/boxos/host /srv/boxos/share
rm -f /etc/nginx/sites-enabled/default
ln -sf /etc/nginx/sites-available/boxos /etc/nginx/sites-enabled/boxos
mkdir -p /run/nginx
nginx -t
mkdir -p /etc/ssh/sshd_config.d
printf 'PermitRootLogin no\n' > /etc/ssh/sshd_config.d/01-boxos.conf
systemctl set-default multi-user.target
systemctl disable lightdm.service smbd.service nmbd.service || true
systemctl enable nginx.service ssh.service
apt-get clean
