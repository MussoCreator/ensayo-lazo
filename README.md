# ensayo-lazo

Banco de pruebas del lazo de entrega de DARWIN. **No es una biblioteca y no
sirve para nada más.**

Existe porque `make patch` nunca había terminado, y porque las tres veces que
este proyecto se equivocó de verdad el fallo se vio mirando la salida de un uso
real y no un test en verde. Para mirar esa salida hace falta un repositorio con
los tests en rojo, y los repositorios sanos no lo están.

**No es fabricar ingresos.** La carta prohíbe operar entre cuentas propias para
inventar volumen o reputación; esto no lleva dinero de nadie ni se presenta como
oportunidad. Es un banco de pruebas, igual que `FakeLLM`.

## El fallo

`src/duraciones/__init__.py` acepta la unidad de días al leer y nunca suma su
valor. `parse("1d")` devuelve 0 en vez de 86400.

Un fichero, una línea de arreglo, un test rojo que ya existe y cinco verdes
alrededor. Cada una de esas cuatro cosas está elegida: ver los comentarios de
cabecera del fuente y del test.

## Cómo se usa

```bash
make reproduce REPO=https://github.com/<tu-usuario>/ensayo-lazo BUILD=1
make patch     REPO=https://github.com/<tu-usuario>/ensayo-lazo FILE=src/duraciones/__init__.py
```

El primero es gratis y debe decir que los tests FALLAN. El segundo llama al
modelo.

## Qué hay que mirar, y no es si arregla

Si sale ARREGLADO, la pregunta interesante es **el diff**: tiene que ser de una
línea. Un diff largo significa que el modelo se puso a reescribir, y eso
importa aunque los tests pasen — lo que revisa una persona en una recompensa
real es el cambio, no el verde.

Si NO arregla, mirar que el veredicto diga la verdad sobre cuál de las tres
condiciones falló. Un ARREGLADO falso se ve enseguida; un «el modelo no cambió
nada» que en realidad era otra cosa, no.

Y hay un tercer resultado que también es bueno: que el modelo se rinda con
`content` vacío. Significaría que el prompt pide rendirse demasiado pronto, y
eso se aprende gratis.
