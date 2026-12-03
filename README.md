# TRES EN RAYA

Proyecto integrador de primer nivel · Lógica de Programación · UIDE · Paralelo B

Juego por turnos para dos jugadores con modo local y, un modo multijugador cliente-servidor en red LAN.

## Integrantes

- Christopher Barreno
- Marcos Castillo
- Ismael Moya

## Cómo ejecutarlo

Requiere Python 3. Desde la carpeta del repositorio:

```
python juego.py          (partida completa)
python game_logic.py     (lógica del juego, y sus funciones)
python server.py         (Jugador 1 - X; ejecuta primero el programa)
python cliente.py        (Jugador 2 - O; en otro terminal, ejecuta el programa al tener
el servidor encendido)
```

## Estructura del repositorio

| Archivo | Qué hace | Estado |
|---|---|---|
| `juego.py` | Es la parte donde se ejecuta una partida completa de modo local, utilizando todas las funciones y validaciones y siendo funcional. | Terminado |
| `game_logic.py` | Es la parte encargada de revisar toda la parte lógica y que contiene todas las funciones para el juego final, esta contiene las validaciones, la creación de tablero, la decisión del ganador, las jugadas ganadores, entre otros. Este nos permite tener las funciones en un archivo aparte y poder usarlas en cualquier momento en el código gracias a las funciones. | Terminado |
| `server.py` | Abre un socket TCP en el puerto 5000 (`0.0.0.0`), espera al Jugador 2, controla los turnos en red importando las funciones de `gamelogicp1.py` para validar jugadas, verificar ganador o empate, y envía el estado actualizado del tablero al cliente. | Terminado |
| `client.py` | Se conecta al servidor mediante una dirección IP asignada y mediante el puerto, envía el nombre del jugador 2 y continua con el programa según la configuración del servidor, recibe el tablero actualizado por parte del servidor y envía la casilla seleccionada cuando es su turno para que un nuevo tablero actualizado pueda ser recibido por el servidor. | Terminado |
| `diseno/` | Diagramas `.rap` de la Fase 2 | Subido |

## Tabla

| Función | Archivo | Recibe | Devuelve | Diagrama de la fase 2 |
|---|---|---|---|---|
| Inicializar tablero | game_logic.py | 9 posiciones | Lista t con las casillas del 1 al 9 vacía | DF2 (Validación de la jugada) |
| Validar nombres | game_logic.py | nombreX, nombreO | Actualiza "válida" o manda un mensaje de error | DF2 (Validación de jugada) | 
| Cambiar turno | game_logic.py | gana, turno, nombreX, nombreO | Actualiza "turno" y "actual" cuando "gana = 0" | DF1 (Partida completa)

## Del diseño al código

| Diagrama de la Fase 2 | Archivo y líneas | Qué cambió al traducirlo |
|---|---|---|
| DF1 Partida completa | `juego.py`, líneas 1-53 | En RAPTOR usamos la variable while para repetir el menú y que esta salga en el momento que el resultado sea false. En python usamos la variable while True para que el menú pueda seguir repitiendose hasta que exista la opción de salir o break. Mediante el uso de input() se guarda lo que los jugadores escriben mediante texto, comparandose de esta manera con "1" y no con el número uno en el momento del bucle, y para la opción jugar en este caso se implementó una partida completa, pidiendo el nombre al usuario, que en este caso en el diagrama simplemente se utilizaba dos bucles que hasta que sean letras y su longitud sea mayor a 1 y menor a 15 funcione, así mismo para el nombre del segundo jugador. Posterior en el diagrama se crea espacios en blancos utilizando un bucle, y guardándolo en una variable, en este caso en python se creo una función en el game_logic, que creará una lista con los espacios en blancos, para la validacion de casillas, en el diagrama se utilizaba bucles con condiciones, en este caso de igual forma se utiliza en python, pero este siendo implementado como una función en game_logic, a partir de ahi el diagrama funciona igual que el código comparando los resultados para determinar el ganador, y asignando el saiguiente turno mediante un if, sin embargo todo esto se realiza mediante funciones, y solo se observa las importaciones que se hace desde el game_logic. |
| DF2 Validación de la jugada | `game_logic.py`, líneas 26-35 |En Raptor se utilizo bucles con imput para poder validar la casilla y posterior seguir a la jugada, en python se realizo todas las validaciones y la estructura del juego sin ningún input ni print, así para tener la lógica del juego, y las funciones que va a realizar, la validación de casillas se realizó en una sola función, la cual luego es importada al juego.py . |
| DF3 Fin de la partida | `game_logic.py`, líneas 42-50 | En el diagrama el cilo termina cuando gana == 1 or jugadas == 9, ya que en python el while funciona al revés, al pasarlo al código se modifica, para ello se crea dos funciones diferentes, una que determine el ganador si lo hay y otra que evalue si el tablero está lleno, para de esta forma imprimir el empate, primero se valida si existe una línea ganadora en el tablero, sino se sigue jugando y evaluando, una vez que el programa detecte en otra función que el tablero ya no tiene un espacio en blanco, terminará la partida dando como empate. |

## Cambios desde la fase 3

- 'juego.py': la opción "Jugar" ya no solo imprime la palabra "Juego". Ahora ya pide los nombres de los dos jugadores, crea el tablero y ejecuta la partida completa mediante el uso de turnos (DF1), hace uso de la validación de casillas (DF2) y en cada aronda detecta si hay un ganado o empate (DF3), adicional se utiliza un import con game_logic para hacer este código más simple, utilizando las funciones que se van a escribir en game_logic y solo importandolas al juego final.
- Se creó 'server.py': en este el jugador 1 (X) abre un socket en el puerto 5000 y con esto espera a que el jugador 2 se conecte al servidor para empezar a ejecutar el programa, se juega sus turnos por consola y se recibe la respuesta del jugador O mediante la red.
- Se creó 'cliente.py': el jugador 2 (O) se conecta a la IP indicada, en este caso usamos 127.0.0.1 por defecto, el cliente envía su nombre, recibe y muestra el tablero actualizado y envía la casilla elegida hacia el servidor cuando es su turno.
- El 'server.py': se encarga de calidar la casilla recibida, verificando que sea un número entre 1 y 9 y que su debida casilla esté libre, en caso contrario muestra un mensaje de error.
- Se agregó 'time.sleep(0.1)' en el servidor para que los dos mensajes seguidos no lleguen juntos al momento de que los datos o el mensaje llegue a la otra cmputadora.
- Conectamos el 'server.py' y el 'cliente.py' para que logren entenderse mediante mensajes fijos: usamos "Tablero" para que se mande el tablero, "tu_turno" para avisarle al cliente que le toca jugar, "Flipante" para mencionar que la jugada fue válida, un mensjae de error en caso que la casilla sea incorrecta y "Fin" junto al resultado cuando la partida se de por finalizada.
- Se modificó 'game_logic.py': a este se le cambió gran parte del código para asignarle funciones, las cuales van a ser utilizadas dentro del juego final, a este archivo se le utiliza como un lugar para guardar las funciones que necesitaremos para la ejecución correcta de nuestro juego, es por ello que a partir de este se realiza el juego.py

## Video explicativo

[https://youtu.be/flracy9UQKM] (máximo 5 minutos: el menú, la validación con una jugada inválida, el fin de la partida y cómo
tradujimos un diagrama a código).

[https://youtu.be/B0fSurpast4] (una partida completa con una jugada inválida y la explicación de dos funciones de game_logic.py. Participan todos los integrantes.)

## Licencia

Este proyecto se distribuye bajo la licencia [MIT]. El texto completo está en el archivo `LICENSE`.

## Declaración de autoría

Declaramos que el código de este repositorio fue escrito por los integrantes del equipo, salvo los recursos
citados en la sección «Créditos».

## Créditos

| Recurso (código, librería, imagen…) | Autor o fuente | Dónde se usa | Licencia |
|---|---|---|---|
| Pygame | Comunidad de Pygame (originalmente Pete Shinners) | Ventana gráfica, menú de selección de modo(local/en linea) y tablero | LGPL |
| Socket | Python Software Foundation (biblioteca estándar de Python) | Conexión cliente-servidor y envío de jugadas en el modo en línea | PSF License |
| Threading | Python Software Foundation (biblioteca estándar de Python) | Recepción de datos de red en segundo plano sin congelar la ventana gráfica | PSF License |
| Time | Python Software Foundation (biblioteca estándar de Python) | Pausas breves (time.sleep(0.1)) en server.py para evitar que los paquetes consecutivos de tablero y fin de partida se concatenen en el buffer TCP | PSF License |
### Uso de IA

<!-- Si no usaron IA, escriban: «No se usaron herramientas de IA». -->

| Herramienta | Para qué la usamos | Qué revisamos o cambiamos nosotros |
|---|---|---|
| GEMINI IA | Ayudó a corregir validaciones en ciertos while que daba error. | Cambiamos ciertos while que nos producía un error lógico al momento de ejecutar el programa. |
| Claude | Nos ayudó a realizar el server.py y el cliente.py, otorgando los import que necesitamos y ciertas partes del código que nosotros desconociamos como funcionaba, adicional, ayudó a realizar ciertas funciones de game_logic | Revisamos en base a nuestro poco conocimiento sobre programación para juegos online, y cambiamos ciertas partes del juego las cuales daban error al escribir el programa, también se quitaron funciones que nos dio la IA que entendemos que no son de gran importancia para el juego, nosotros intentamos simplificar lo más posible ciertas funciones |

## Cambios realizados en el Servidor ("server.py")
* Se programo "server.py" usando la librería "socket" (TCP, puerto 5000) y "time" para recibir la conexion en la red lan ("0.0.0.0").
*  Controla los turnos entre el Jugador 1 (local) y el Jugador 2 (cliente), valida las jugadas remotas para que no se ingresen letras o casillas ocupadas, y envía el tablero actualizado tras cada movimiento.

## Uso de IA (Servidor)
*  **Herramienta:** Gemini IA.
* **Para qué se usó:** Adaptar el flujo de mensajes TCP (`send` y `recv`) y las pausas (`time.sleep`) en `server.py` integrando las funciones modulares de `gamelogicp1.py`.
*  **Qué revisamos:** Probamos la conexión en consola y adaptamos las variables ("t", "gana", "jugadas") al código base del equipo. 
