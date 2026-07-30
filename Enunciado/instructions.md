## Introducción

La paz del mundo había sido restaurada después de una larga e incansable batalla contra el mal. Nuestros héroes estaban listos para regresar de vuelta a sus tierras, cuando de repente, ¡¡¡PEACHY HEAD APARECE DE NUEVO!!! Esta vez retorna con mayores aires de venganza y fuerza que nunca. Ante esto, todos tus compañeros, ya cansados de años de pelea te dicen que es tu turno de pelear y agarrar la pala finalmente. Por lo que te enfrentarás solo a PEACHY HEAD.

Diseña mediante OOP, recursividad y tus habilidades ganadas en programanji el combate final que se realizará en esta etapa.

## Objetivo

En esta actividad deberás crear dos clases que representen a los personajes de una batalla: `peachy_head` y `heroe`.

Cada personaje tendrá sus propios atributos, una forma distinta de atacar y un tipo diferente de defensa.

Finalmente, deberás crear una función que simule una batalla entre ambos personajes durante una cantidad determinada de rondas.

---

## Clase `peachy_head`

La clase `peachy_head` tendrá los siguientes atributos:

* `hp`
* `fuerza`
* `multiplicador`
* `defensa`
* `nombre`

Los valores de `hp`, `fuerza`, `multiplicador` y `defensa` serán entregados al momento de crear el objeto.

El atributo `nombre` siempre deberá ser igual a:

```py
"Peachy Head"
```

### Método `ataque()`

Este método deberá calcular y retornar el daño total causado por Peachy Head utilizando recursividad.

El ataque comenzará utilizando el atributo `fuerza`. Como Peachy Head odia los números impares, si su fuerza es impar se le deberá restar `1` antes de comenzar el cálculo.

En cada llamada recursiva, se deberá sumar la fuerza actual multiplicada por el atributo `multiplicador`. Luego, el cálculo deberá continuar disminuyendo la fuerza en `2`.

La recursión terminará cuando la fuerza actual sea menor o igual a `2`. En ese caso, se deberá retornar `2` multiplicado por el atributo `multiplicador`.

### Método `recibir_dano(dano)`

Este método deberá reducir la vida de Peachy Head según el daño recibido.

Su defensa funciona dividiendo el daño del ataque por el valor de `self.defensa`, utilizando solamente la parte entera del resultado.

Después de reducir su vida, se deberá imprimir:

```text
{self.nombre} ha recibido {daño recibido} de daño y le queda {self.hp} de vida!
```

---

## Clase `heroe`

La clase `heroe` tendrá los siguientes atributos:

* `hp`
* `fuerza`
* `multiplicador`
* `defensa`
* `nombre`

Los valores de `hp`, `fuerza`, `multiplicador` y `defensa` serán entregados al momento de crear el objeto.

El atributo `nombre` siempre deberá ser igual a:

```py
"Heroe"
```

### Método `ataque()`

Este método deberá calcular y retornar el daño total producido por el héroe.

El ataque se calcula multiplicando los atributos `fuerza` y `multiplicador`.

El héroe odia los números pares. Por esta razón, el resultado final de su ataque siempre deberá ser impar. Si el resultado de la multiplicación es par, se le deberá restar `1`.

### Método `recibir_dano(dano)`

Este método deberá reducir la vida del héroe según el daño recibido.

Su defensa funciona restando directamente el valor de `self.defensa` al daño del ataque.

Después de reducir su vida, se deberá imprimir:

```text
{self.nombre} ha recibido {daño recibido} de daño y le queda {self.hp} de vida!
```

---

## Función `batalla(rondas)`

Crea una función llamada `batalla`, la cual recibirá como parámetro la cantidad máxima de rondas del combate.

En cada ronda se deberá:

1. Imprimir el número de la ronda actual.
2. Hacer que el héroe ataque a Peachy Head.
3. Comprobar si Peachy Head fue derrotado.
4. Si Peachy Head sigue con vida, hacer que ataque al héroe.
5. Comprobar si el héroe fue derrotado.

El número de la ronda deberá imprimirse utilizando el siguiente formato:

```text
Ronda {número de la ronda}
```

### Victoria del héroe

Si Peachy Head llega a tener `0` o menos puntos de vida, se deberá imprimir:

```text
PEACHY HEAD CAE NUEVAMENTE ANTE EL BIEN.
```

Luego, la batalla deberá terminar inmediatamente.

### Victoria de Peachy Head

Si el héroe llega a tener `0` o menos puntos de vida, se deberá imprimir:

```text
PEACHY HEAD SALE NUEVAMENTE VICTORIOSO. GLORIA A PEACHY HEAD.
```

Luego, la batalla deberá terminar inmediatamente.

### Fin de las rondas

Si se completan todas las rondas y ninguno de los personajes ha sido derrotado, se deberá imprimir:

```text
Ambos contrincantes estan cansados y dejaran su duelo a muerte para la proxima
```

---

## Ejemplo

#### Input

```py
RONDAS = 10

P = peachy_head(30, 4, 1, 1)
H = heroe(200, 3, 2, 2)

batalla(RONDAS)
```

#### Output

```text
Ronda 0
Peachy Head ha recibido 5 de daño y le queda 25 de vida!
Heroe ha recibido 4 de daño y le queda 196 de vida!
Ronda 1
Peachy Head ha recibido 5 de daño y le queda 20 de vida!
Heroe ha recibido 4 de daño y le queda 192 de vida!
Ronda 2
Peachy Head ha recibido 5 de daño y le queda 15 de vida!
Heroe ha recibido 4 de daño y le queda 188 de vida!
Ronda 3
Peachy Head ha recibido 5 de daño y le queda 10 de vida!
Heroe ha recibido 4 de daño y le queda 184 de vida!
Ronda 4
Peachy Head ha recibido 5 de daño y le queda 5 de vida!
Heroe ha recibido 4 de daño y le queda 180 de vida!
Ronda 5
Peachy Head ha recibido 5 de daño y le queda 0 de vida!
PEACHY HEAD CAE NUEVAMENTE ANTE EL BIEN.
```

**Explicación:** 
El héroe tiene fuerza `3` y multiplicador `2`, por lo que inicialmente su ataque es igual a `6`. Como el resultado es par, se le resta `1` y finalmente causa `5` puntos de daño.

Peachy Head tiene defensa `1`, por lo que recibe los `5` puntos completos en cada ronda. Ya que x//1 = x siempre.

Peachy Head comienza su ataque con una fuerza de `4` y un multiplicador de `1`. En la primera llamada causa `4` puntos de daño y luego continúa recursivamente con una fuerza de `2`, causando otros `2` puntos. Por lo tanto, su ataque total es de `6`.

Como el héroe tiene defensa `2`, recibe finalmente `4` puntos de daño en cada ronda.

Durante la ronda `5`, Peachy Head recibe el sexto ataque del héroe y llega a `0` puntos de vida. La batalla termina antes de que Peachy Head pueda volver a atacar.
