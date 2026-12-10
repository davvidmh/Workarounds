# Pruebas de calidad y límites (8 GB VRAM / 16 GB RAM)

Resumen rápido de lo que me funcionó y dónde topé límite en mi PC:

- **FLUX.2 Klein 4B FP8:** Saca 1024x1024 bien con offload de pesos y VAE en CPU. Para editar una imagen tarda ~2.5 min; el texto dentro de imágenes a veces sale con faltas.
- **Qwen3-TTS (0.6B y 1.7B):** Ambos caben bien y suenan decente en español cuando les paso la transcripción de la referencia.
- **FaceFusion + GFPGAN 1.4:** Mejora bastante la nitidez, aunque la fidelidad depende mucho de la foto base.
- **ACE-Step 1.5 Turbo:** Bien para instrumentales; con voz cantada en español todavía cuesta que meta toda la letra en clips de 30s.
- **Wan 2.1 1.3B:** A 512x288 (65 frames, ~4s) tarda ~104s y sale usable. A 832x480 con 50 pasos tarda demasiado (4–18 min según si el VAE corre en GPU o CPU) y me sacó bandas raras, así que me quedé con el perfil ligero de 512x288.
