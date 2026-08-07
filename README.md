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
valor: el token `d` está en la expresión regular pero no en la tabla
`_SEGUNDOS`. `parse("1d")` devuelve 0 en vez de 86400.

Un fichero, una línea de arreglo, un test rojo que ya existe y cinco verdes
alrededor. Cada una de esas cuatro cosas está elegida.

## Toda la explicación vive AQUÍ, y no en el código

La primera versión llevaba esto mismo escrito en el docstring del fuente
—«EL FALLO ESTÁ AQUÍ Y ES A PROPÓSITO», «el arreglo es una línea», «un solo
fichero»— y en el docstring del test rojo, que pytest imprime en el traceback.

**Las dos cosas le llegaban al modelo.** El fuente entero y la salida de los
tests son justo lo que el lazo le enseña. Así que la primera ejecución midió un
examen cuyas respuestas estaban escritas en el enunciado: el diff de una línea
que veníamos a comprobar se lo habíamos dictado nosotros.

Lo destapó el propio detector de inyección del lazo, que señaló esos
comentarios como instrucciones dentro del fuente. Tenía razón: eran
instrucciones sobre cómo debía ser el arreglo. Estaban dirigidas al lector
humano, pero un fichero no sabe quién lo lee.

De ahí la regla de este repositorio: **el código se lee como se leería
cualquier proyecto ajeno.** Comentarios normales, sin pistas, sin decir dónde
está el fallo ni de qué tamaño es su arreglo. Lo que hay que saber para
entender el ensayo está en este README, que nunca entra en la caja.

Un banco de pruebas con las respuestas dentro no prueba nada — es el mismo
error que un comprobador con su propia lista, que acaba comprobando la lista.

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
