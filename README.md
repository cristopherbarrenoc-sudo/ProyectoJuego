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

## Cambios de la fase 4
- 'game_logic.py': Se le asignó todas las funciones que posteriormente se utilizaran en menu.py, interfaz.py y juego.py, en este archivo ahora se realiza toda la parte lógica del juego.
- 'juego.py': Se modificó el archivo para que simplemente con un import de game_logic.py se pueda llamar a las funciones y el código no sea tan extenso y se pueda modificar más fácil.
- 'server.py': Se modificó su código implementando las funciones de game_logic.py y de juego.py
- 'cliente.py': Se modificó el código implementando las funciones de game_logic.py y de juego.py

## Cambios de la fase 5
- 'juego.py': Se realizo una inerfaz y un menu para que se ejecute en juego.py
- Se creo 'menu.py': Este contiene el código para la ejecución del menú, en el cual podremos seleccionar el nombre, modo de juego y color de fichas.
- Se creó 'interfaz.py': Contiene el código para la interfaz gráfica del juego, incluyendo sonidos para saber que la acción se ejecutó y muestra un cartel el ganador o el empate.

## Pruebas y Calidad

### Plan y resultado de pruebas

| Caso | Tipo | Entradas | Resultado Esperado | Resultado Obtenido | ¿Pasa? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Gana el jugador 1 (X) | Funcional | Clics alternados: X en casillas 1, 2, 3; O en casillas 4, 5 | Se dibuja la línea ganadora de X, suena el efecto de victoria, aparece el cartel grande indicando que ganó el Jugador 1 y se bloquean los clics en el tablero | Se detectó la victoria de X, sonó el acorde de victoria, se mostró el cartel grande de ganador y el tablero quedó bloqueado | Si |
| Gana el jugador 2 (O) | Funcional | Clics alternados: X en 1, 2, 4; O en casillas 3, 5, 7 (diagonal) | Se detecta victoria de O, suena el efecto de victoria, se muestra el cartel grande indicando que ganó el Jugador 2 y finaliza la partida | Se detectó la victoria de O, sonó el efecto de victoria y apareció el cartel grande anunciando al Jugador 2 | Si |
| Empate | Funcional / Límite | Clics hasta llenar las 9 casillas sin tres en línea (X: 1, 2, 6, 7, 8; O: 3, 4, 5, 9) | Se detecta tablero lleno sin ganador, se muestra el cartel grande de "¡EMPATE!" y se bloquean más jugadas | Al colocarse la última ficha sin ganador, apareció el cartel grande de empate y finalizó la ronda | Si |
| Jugada inválida por formato / zona no jugable | Validación de interfaz | Hacer clic izquierdo fuera de la cuadrícula, en la barra superior donde está el nombre y el turno o presionar teclas de letras/números en el teclado | El programa ignora los clics fuera del tablero y las teclas no asignadas sin alterar el turno ni lanzar errores | Los clics en la barra superior y las pulsaciones de teclado fueron ignorados; el turno y el tablero permanecieron intactos | Si |
| Jugada inválida por las reglas | Reglas del Juego | Hacer clic izquierdo sobre una casilla que ya tiene una ficha, o hacer clic cuando ya terminó la partida | validar_jugada rechaza la casilla ocupada, se muestra el mensaje de aviso en la barra superior y se mantiene el turno del jugador actual | Se mostró el mensaje de casilla ocupada, no se sobrescribió la ficha y el jugador conservó su turno | Si |
| Acción / opción de control inválida | Validación de controles | Hacer clic derecho o central del mouse sobre una casilla libre, o presionar la tecla R estando en modo red | Solo se procesa el clic izquierdo y el reinicio con R queda deshabilitado en modo red | El clic derecho no colocó fichas y la tecla R fue bloqueada en modo red sin afectar la partida | Si |
| Entrada vacía / clic sin movimiento válido | Validación / Borde | Ejecutar el programa sin pasar argumentos por consola o hacer clic exactamente sobre el borde divisor sin completar jugada en turno rival | Si no hay argumentos, carga valores por defecto Jugador 1, Jugador 2, paleta rojo y azul en modo red, si no es tu turno, los clics no hacen nada | Al iniciar sin parámetros cargó los valores por defecto correctamente; en red, los clics fuera de turno fueron ignorados sin error | Si |
| Salir del juego | Usabilidad / Cierre | Hacer clic en la X de cierre de la ventana de Pygame o presionar la tecla ESC en medio de la partida | Se cierra el socket, se finaliza y el programa termina limpiamente sin congelarse | En cierre local y sin cuelgues, pero al cerrarse desde la otra máquina el programa no se congela aunque sí muestra un error en la interfaz, sin embargo es parte de la interfaz para indicar que algún jugador se desconectó. | Si |
| Desconexión del cliente en red | Red / Tolerancia a fallos | Iniciar partida en red entre ambas máquinas y cerrar bruscamente el cliente a mitad de la partida | El servidor detecta la desconexión sin colapsar y muestra un aviso claro sin errores técnicos expuestos | El servidor no colapsó y reportó la desconexión, aunque mostró un mensaje de error en la interfaz | Parcial |

### Registro de errores

| Error | ¿Cómo se detectó? | Causa | Corrección | ¿Ayudó la IA? |
| :--- | :--- | :--- | :--- | :--- |
| Excepción de red en la interfaz al cerrar el cliente en medio de la partida (ConnectionResetError / BrokenPipeError) | Al probar la partida en red entre las dos máquinas virtuales y cerrar bruscamente la ventana del cliente (O), el servidor (X) no se colgó pero mostró un mensaje técnico de error en la barra superior (Error de red: ...) | El hilo de escucha o el envío de jugada intentaba leer o escribir en un socket TCP que el equipo remoto ya había cerrado | Se capturaron específicamente ConnectionResetError, BrokenPipeError y OSError en try/except, cerrando el socket de forma segura y mostrando un aviso amigable en pantalla | Si |
| Congelamiento de la ventana de Pygame durante la conexión y espera de jugadas en red | Al iniciar la partida en modo servidor (X) esperando al jugador O, la ventana de Pygame dejaba de responder ("No responde") hasta que el cliente se conectaba | srv.accept() y sock.recv() son llamadas bloqueantes que se estaban ejecutando dentro del bucle principal gráfico. | Se separó la comunicación por sockets a un hilo secundario en segundo plano mediante threading.Thread(..., daemon=True) para mantener fluido el bucle de dibujo a 60 FPS | Si |
| Jugada duplicada o turno desincronizado en modo multijugador en red | Durante las pruebas entre cliente y servidor, ambos jugadores podían hacer clic en el tablero, aunque no fuera su turno, sobrescribiendo el estado local | La condición que habilitaba los clics en la interfaz solo verificaba que la partida no hubiera terminado, sin validar si el turno actual correspondía al rol local | Se añadió la validación rol is None or turno == rol dentro de puede_jugar para bloquear los clics del jugador mientras espera la respuesta del rival | Si |
| Cartel de ganador permanente al reiniciar una partida local | Al ganar una ronda en modo local y presionar la tecla R para jugar de nuevo, el tablero se limpiaba pero el mensaje de victoria seguía tapando la pantalla | El botón de reinicio restablecía tablero, turno y terminado = False, pero olvidaba limpiar la variable que almacenaba el texto del cartel grande | Se reinició también la variable de estado del cartel (ganador_info = None) al presionar R en modo local | Si |

### Manejo de errores

| Entrada | Error posible | Cómo se maneja | Mensaje |
| :--- | :--- | :--- | :--- |
| Clic izquierdo en casilla ocupada | Intentar colocar una ficha en una posición del tablero donde ya existe una X o una O | game_logic.validar_jugada() detecta que la casilla no está vacía (!= " "), lanza un ValueError y el bloque try/except evita cambiar el turno o enviar datos por red | "Casilla ocupada" |
| Click izquierdo fuera del tablero o click derecho/central | Hacer click en la barra superior (y < ALTO_ARRIBA), en los bordes o con un botón distinto al izquierdo | La interfaz filtra evento.button == 1 y verifica y >= ALTO_ARRIBA antes de calcular fila y columna; cualquier otro clic se descarta sin afectar el estado | Sin mensaje de acción, solo se ignora |
| Click en el tablero cuando no es tu turno | Intentar hacer clic mientras el rival aún no envía su jugada | La bandera puede_jugar exige turno == rol en modo red; mientras no coincida, los eventos de mouse sobre el tablero no se procesan | "Turno de [Nombre del rival] ([X/O])" |
| Click en el tablero con la partida finalizada o sin conexión | Hacer clic cuando ya hay un ganador, empate o antes de que se conecte el jugador 2 | puede_jugar verifica conectado and not terminado; si alguna condición falla, no se permite modificar tablero | "Esperando jugador 2 (O)..." / "Gana [Nombre] ([X/O])" / "Empate" |
| Teclas no asignadas o tecla R en modo red | Presionar teclas de letras/números durante el juego o intentar reiniciar con R en una partida en red | El bucle de eventos solo escucha K_ESCAPE para salir y K_r exclusivamente cuando rol is None (modo local); el resto de las teclas se ignoran | La tecla R se bloquea, no muestra ningún mensaje |
| Argumentos de inicio vacíos o paleta inválida por consola | Ejecutar interfaz.py sin pasar nombres, paleta, rol o IP por la línea de comandos | Se usan valores por defecto seguros mediante len(sys.argv) y .get(arg_paleta, PALETAS_FICHAS["rojo_azul"]) | Carga automáticamente "Jugador 1", "Jugador 2" y la paleta "rojo_azul" |
| Fallo de dispositivo de audio al iniciar | Ejecutar el juego en una máquina virtual o equipo sin tarjeta de sonido configurada | pygame.mixer.init() está envuelto en try/except pygame.error; si falla, desactiva los efectos (sonido_ficha = None) y continúa el juego normalmente | No muestra ningún mensaje, simplemente el juego se ejecuta sin sonido |
| Desconexión brusca del cliente o caída de red | El cliente cierra la ventana, pierde conexión o falla el enlace TCP en medio de la partida | En manejar_red(), si sock.recv(1024) devuelve una cadena vacía (not datos) o lanza una excepción de socket, se marca terminado = True, se bloquea el tablero y se cierra la conexión al salir | "El rival se desconectó" |

## Video explicativo

[https://youtu.be/flracy9UQKM] (máximo 5 minutos: el menú, la validación con una jugada inválida, el fin de la partida y cómo
tradujimos un diagrama a código).

[https://youtu.be/B0fSurpast4] (una partida completa con una jugada inválida y la explicación de dos funciones de game_logic.py. Participan todos los integrantes.)

[https://youtu.be/i-vZVoNl4Ho] (Muestra el juego funcionando: una partida completa en modo local con jugadas inválidas y sus mensajes, y la partida en red entre las dos máquinas virtuales.)
## Licencia

Este proyecto se distribuye bajo la licencia [MIT]. El texto completo está en el archivo `LICENSE`.

## Declaración de autoría

Declaramos que el código de este repositorio fue escrito por los integrantes del equipo, salvo los recursos
citados en la sección «Créditos».

## Créditos

| Recurso (código, librería, imagen...) | Autor o fuente | Dónde se usa | Licencia |
| :--- | :--- | :--- | :--- |
| **Pygame** | Comunidad de Pygame (originalmente Pete Shinners) | Ventana gráfica, menú de selección de modo/colores, tablero, eventos de mouse/teclado, fuentes y efectos de sonido (`pygame.mixer`) en `menu.py`, `interfaz.py` e `interfaz_2.py` | LGPL |
| **Socket** | Python Software Foundation (biblioteca estándar de Python) | Conexión TCP cliente-servidor y envío/recepción de nombres y jugadas en red en `interfaz.py`, `interfaz_2.py`, `trecliente.py` y `server.py` | PSF License |
| **Threading** | Python Software Foundation (biblioteca estándar de Python) | Ejecución de la lógica de red (`manejar_red`) en un hilo secundario en segundo plano para no congelar la interfaz gráfica en `interfaz.py` e `interfaz_2.py` | PSF License |
| **Sys** | Python Software Foundation (biblioteca estándar de Python) | Lectura de argumentos de línea de comandos (`sys.argv`), ruta del intérprete (`sys.executable`) y cierre de ejecución (`sys.exit()`) en `menu.py`, `interfaz.py`, `interfaz_2.py` y `trecliente.py` | PSF License |
| **Subprocess** | Python Software Foundation (biblioteca estándar de Python) | Lanzamiento de `interfaz.py` como proceso hijo desde `menu.py` al iniciar una partida local o multijugador | PSF License |
| **Math** | Python Software Foundation (biblioteca estándar de Python) | Cálculo de ondas senoidales (`math.sin`, `math.pi`) para generar los tonos de sonido en memoria en `interfaz_2.py` | PSF License |
| **Array** | Python Software Foundation (biblioteca estándar de Python) | Creación de arreglos de muestras de audio (`array.array("h")`) para los efectos de sonido sintetizados en `interfaz_2.py` | PSF License |
| **Time** | Python Software Foundation (biblioteca estándar de Python) | Pausas breves (`time.sleep(0.1)`) en `server.py` para evitar que los mensajes consecutivos por red se junten en el buffer TCP | PSF License |
| **game_logic** | Autoría propia del proyecto (`game_logic.py`) | Reglas del juego, creación y formato de tablero, validación de nombres y jugadas, detección de ganador/empate y cambio de turno en `menu.py`, `interfaz.py`, `interfaz_2.py`, `juego.py`, `trecliente.py` y `server.py` | Propia / Proyecto académico |
| **interfaz** | Autoría propia del proyecto (`interfaz.py`) | Inicio de la ventana gráfica de partida local desde `juego.py` | Propia / Proyecto académico |
| **menu** | Autoría propia del proyecto (`menu.py`) | Apertura del menú gráfico inicial al ejecutar `juego.py` | Propia / Proyecto académico |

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
