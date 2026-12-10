# Java One-Way Hash Demo (SHA-256)

Demo simple en Java 17 para generar resúmenes SHA-256 de texto UTF-8 (sin dependencias externas) y comprobar que un hash es de una sola vía, no cifrado reversible.

Lo probé compilando y validando en una VM de Oracle Linux ARM64; los logs y el paquete devuelto por SSH están en `evidence/` y `oracle-java-return.zip`.

## Cómo correrlo

```bash
mkdir -p build
javac -encoding UTF-8 --release 17 -d build OneWayHash.java
java -cp build OneWayHash
java -cp build OneWayHash hola mundo
```

Si no pasas argumentos usa `hola`. Para correr las pruebas rápidas:

```bash
python verify.py
```
