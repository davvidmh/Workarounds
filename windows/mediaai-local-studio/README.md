# MediaAI Local Studio

Apuntes de cómo armé mi estudio local para generar y editar imagen, voz, música y video en mi PC (8 GB de VRAM y 16 GB de RAM) sin depender de servicios en la nube. Aquí solo dejo mis notas y un ejemplo de configuración, sin modelos ni archivos personales.

## Qué uso en cada cosa

- **Imágenes:** ComfyUI con DreamShaper 8 y FLUX.2 Klein 4B FP8 (512 y 1024 px).
- **Voz:** Qwen3-TTS (0.6B y 1.7B) para síntesis y clonación en español.
- **Música:** ACE-Step 1.5 Turbo.
- **Rostros:** FaceFusion + GFPGAN 1.4.
- **Video:** Wan 2.1 T2V 1.3B (vistas previas de 512x288).
- **Edición:** FFmpeg, Shotcut y Audacity.

Como tengo 8 GB de VRAM, corro un solo motor pesado a la vez.

## Notas

- [Instalación y enlaces](docs/instalacion.md)
- [Cómo lo organicé](docs/arquitectura.md)
- [Pruebas de calidad y límites](docs/calidad.md)
- [Qué dejo fuera del repo](docs/privacidad.md)
- [Configuración de ejemplo](examples/config.example.json)
