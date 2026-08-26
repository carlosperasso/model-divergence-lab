# Model Divergence Lab

[English](README.md) | [Español](README.es.md)

Un laboratorio independiente del proveedor para comparar respuestas copiadas desde cualquier modelo de lenguaje o motor de inferencia local. Compara superposición léxica, extensión, lenguaje de certeza y términos distintivos sin llamar a una API externa.

## Objetivos de diseño

- Se ejecuta localmente.
- Usa únicamente la biblioteca estándar de Python.
- No requiere cuenta, servicio externo ni API paga.
- Produce una salida determinista para la misma entrada.
- Declara sus límites en lugar de aparentar que demuestra más de lo que puede.

## Inicio rápido
```bash
python -m pip install -e .
model-divergence-lab examples/response_a.txt examples/response_b.txt examples/response_c.txt
```
## Límites
La similitud no equivale a corrección. El laboratorio expone divergencias; no decide qué respuesta es verdadera.
## Autor
Carlos Perasso
