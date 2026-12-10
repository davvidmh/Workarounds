# Cómo lo organicé

Uso una estructura separada para no mezclar entornos, pesos y archivos generados:

```text
workspace/
  apps/
  envs/
  models/
  cache/
  inputs/
  outputs/
  workflows/
```

El panel local corre en `localhost`, guarda el PID y ejecutable de cada proceso que levanta para no cerrar cosas que no debe, y bloquea correr dos motores pesados al mismo tiempo.
