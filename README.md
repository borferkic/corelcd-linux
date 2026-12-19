<div align="center">
  <h1>Core LCD Linux</h1>

  <img src="https://img.shields.io/badge/Platform-Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Platform: Linux" />
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="License: MIT" /></a>
  <br />
  <a href="https://paypal.me/borissdk"><img src="https://img.shields.io/badge/Donate-PayPal-00457C?style=flat-square&logo=paypal&logoColor=white" alt="Donate with PayPal" /></a>
  <a href="https://patreon.com/borissdk"><img src="https://img.shields.io/badge/Support-Patreon-F96854?style=flat-square&logo=patreon&logoColor=white" alt="Support on Patreon" /></a>

  <p><a href="#english">English</a> | <a href="#espanol">Español</a></p>
</div>

<a id="english"></a>

**A small Python script that shows your own images on the 6" screen of the Cooler Master MasterLiquid Core LCD cooler from Linux.**

---

## Features

- **Images**
  - Sends any image Pillow can open (PNG, JPEG, WebP and others).
  - Resizes it to 960×480 and compresses it to the size the screen accepts.
- **No extra software**
  - Talks to the screen through `hidraw`: no driver and no background service.
  - Works without root once the udev rule is installed.
- **Documented protocol**
  - [docs/PROTOCOL.md](docs/PROTOCOL.md) describes the messages, for anyone who wants to build on them.

## Quick start

1. Download the project:

   ```bash
   git clone https://github.com/borferkic/corelcd-linux.git
   cd corelcd-linux
   ```

2. Allow your user to use the screen:

   ```bash
   sudo cp 70-corelcd.rules /etc/udev/rules.d/
   sudo udevadm control --reload && sudo udevadm trigger
   ```

3. Send an image:

   ```bash
   python3 corelcd.py image.png
   ```

> [!IMPORTANT]
> This is an unofficial project, tested on one Core LCD 6" with firmware `0.0.0.14`. Use it at your own risk.

> [!NOTE]
> The image is stretched to 960×480. Prepare it at that size (2:1) to keep its proportions. The script sends one
> image and exits: it does not show temperatures or animations.

## Requirements

- Linux with `hidraw` and systemd-logind (for the udev rule).
- Cooler Master MasterLiquid Core LCD 6", USB `2516:023a`. Check it with `lsusb -d 2516:023a`.
- Python 3 and Pillow: `sudo pacman -S python-pillow` on Arch, `sudo apt install python3-pil` on Debian and Ubuntu.

## How it works

```text
┌─────────────┐    ┌──────────────────┐    ┌───────────────┐    ┌────────────┐
│ Your image  │ ─▶ │ 960×480 JPEG     │ ─▶ │ 1000-byte     │ ─▶ │ Core LCD   │
│ PNG, JPEG…  │    │ up to 160 KB     │    │ HID reports   │    │ 6" screen  │
└─────────────┘    └──────────────────┘    └───────────────┘    └────────────┘
```

The script asks the screen to enter its real-time mode, then sends the JPEG in numbered chunks.

## Privacy and safety

- **Only two operations:** it turns on the real-time mode and sends the image. It never resets the screen or touches its firmware.
- **No telemetry:** it makes no network connections.
- **Nothing stored:** it keeps no settings or logs.

## Build and run

There is nothing to build. An optional width and height can follow the image:

```bash
python3 corelcd.py image.png 960 480
```

## Project structure

```text
corelcd-linux/
├── corelcd.py         # the script
├── 70-corelcd.rules   # udev rule to use the screen without root
└── docs/              # protocol notes
```

## License and contributing

MIT, see [LICENSE](LICENSE). Issues and pull requests are welcome, above all reports from other firmware versions.

Core LCD Linux is not affiliated with or endorsed by Cooler Master. Cooler Master and MasterLiquid are trademarks of their owner.

## Support the project

If Core LCD Linux is useful to you, you can support it on [PayPal](https://paypal.me/borissdk) or [Patreon](https://patreon.com/borissdk). Thank you.

<a href="https://paypal.me/borissdk"><img src="https://img.shields.io/badge/Donate-PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white" alt="Donate with PayPal" /></a>
<a href="https://patreon.com/borissdk"><img src="https://img.shields.io/badge/Support-Patreon-F96854?style=for-the-badge&logo=patreon&logoColor=white" alt="Support on Patreon" /></a>

---

<a id="espanol"></a>

## Español

**Un script pequeño en Python que muestra tus propias imágenes en la pantalla de 6" del disipador Cooler Master MasterLiquid Core LCD desde Linux.**

### Funcionalidades

- **Imágenes**
  - Envía cualquier imagen que abra Pillow (PNG, JPEG, WebP y otras).
  - La ajusta a 960×480 y la comprime al tamaño que acepta la pantalla.
- **Sin programas extra**
  - Habla con la pantalla por `hidraw`: sin controlador ni servicio de fondo.
  - Funciona sin root una vez instalada la regla udev.
- **Protocolo documentado**
  - [docs/PROTOCOL.md](docs/PROTOCOL.md) describe los mensajes (en inglés), para quien quiera construir algo encima.

### Inicio rápido

1. Descarga el proyecto:

   ```bash
   git clone https://github.com/borferkic/corelcd-linux.git
   cd corelcd-linux
   ```

2. Permite que tu usuario use la pantalla:

   ```bash
   sudo cp 70-corelcd.rules /etc/udev/rules.d/
   sudo udevadm control --reload && sudo udevadm trigger
   ```

3. Envía una imagen:

   ```bash
   python3 corelcd.py imagen.png
   ```

> [!IMPORTANT]
> Es un proyecto no oficial, probado en una Core LCD 6" con firmware `0.0.0.14`. Úsalo bajo tu responsabilidad.

> [!NOTE]
> La imagen se estira a 960×480. Prepárala a ese tamaño (2:1) para conservar sus proporciones. El script envía una
> imagen y termina: no muestra temperaturas ni animaciones.

### Requisitos

- Linux con `hidraw` y systemd-logind (para la regla udev).
- Cooler Master MasterLiquid Core LCD 6", USB `2516:023a`. Compruébalo con `lsusb -d 2516:023a`.
- Python 3 y Pillow: `sudo pacman -S python-pillow` en Arch, `sudo apt install python3-pil` en Debian y Ubuntu.

### Privacidad y seguridad

- **Solo dos operaciones:** activa el modo en tiempo real y envía la imagen. Nunca reinicia la pantalla ni toca su firmware.
- **Sin telemetría:** no hace conexiones de red.
- **No guarda nada:** ni ajustes ni registros.

### Compilar y ejecutar

No hay nada que compilar. Después de la imagen se puede indicar el ancho y el alto:

```bash
python3 corelcd.py imagen.png 960 480
```

### Licencia y contribuciones

MIT, ver [LICENSE](LICENSE). Los issues y pull requests son bienvenidos, sobre todo si pruebas otras versiones de firmware.

Core LCD Linux no está afiliado a Cooler Master ni cuenta con su respaldo. Cooler Master y MasterLiquid son marcas de su propietario.

### Apoya el proyecto

Si Core LCD Linux te sirve, puedes apoyarlo en [PayPal](https://paypal.me/borissdk) o [Patreon](https://patreon.com/borissdk). Gracias.

<a href="https://paypal.me/borissdk"><img src="https://img.shields.io/badge/Donar-PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white" alt="Donar con PayPal" /></a>
<a href="https://patreon.com/borissdk"><img src="https://img.shields.io/badge/Apoyar-Patreon-F96854?style=for-the-badge&logo=patreon&logoColor=white" alt="Apoyar en Patreon" /></a>
