# Plan de trabajo: llevar la mutilación de DERP a RS Completo (UZDoom)

Creado el 20 dic 2026 (v1). Pensado para retomarlo en sesiones nuevas, con esta misma IA u otra: adjunta este archivo y di en qué etapa estás.

**v11 (20 dic 2026): parches 0009–0012 (reventón, corte por la mitad, manos, cabezas) aplicados y compilados con MSVC por el usuario; SIN PROBAR en el juego. Estado y pendientes al día en la sección 16, que manda sobre las secciones anteriores.**

**v8 (20 dic 2026): parche 0002 escrito (sección 15.3): las heridas siguen la pose y nacen de impactos reales. Compilados con gcc los archivos tocados; sin enlazar ni probar en el motor. El 0001 ya funciona en la PC del usuario.**

**v7 (20 dic 2026): DECISIÓN DEL USUARIO: lo más fiel posible a DERP y SÍ agujeros de bala en monstruos vivos, por lo tanto FORK de UZDoom (sección 15). `gore_cortes.py` corrido con DOOM2.WAD: funciona (POSS/SPOS H–L). Nada probado en el motor.**

**v6 (20 dic 2026): lectura COMPLETA de todo el código de DERP que toca gore, muerte, sangre y sonido de gore (sección 14). Resultado de la prueba de canvas del usuario: funciona salvo la transparencia (fondo negro tras `Clear`). Cambia la decisión de vía: ver 14.5. Nada compilado en UZDoom ni probado en el motor.**

**v5 (20 dic 2026): entregado `rs_prueba_canvas_corte.pk3` (experimento de canvas, sin probar). Ver sección 13. Decisión del usuario: lo más fiel a DERP posible.**

**v4 (20 dic 2026): sesión de lectura 2 (UZDoom 5.0.3, sprites y ZScript) y resto de `head_burst.cpp` y `ragdoll_gore.cpp`. Ver sección 12. Aparece una vía sin motor y sin sprites derivados del WAD: texturas canvas. Nada compilado ni probado.**

**v3 (20 dic 2026): sesión de lectura 1 hecha (dibujo del gore en DERP). Ver sección 11. Cambia la decisión entre fork y solo mod. Nada compilado ni probado.**

**v2 (20 dic 2026): Etapa 0 hecha (solo lectura del mod r491). Ver sección 10. Cambia el plan de las etapas 1 y 2. Nada compilado ni probado.**

**v1 (20 dic 2026): primer plan. Leídas las reglas de `gore.cpp` de DERP y las cabeceras de los demás archivos de gore. De UZDoom no se ha leído nada en esta sesión. Nada compilado ni probado.**

Este plan reemplaza al de Tuin/destrucción de entorno (`Plan_Destruccion_UZDoom_v6_5`). Aquel se abandonó porque el rumbo cambió a DERP. Lo que sirve de aquel plan se reutiliza: el entorno de compilación (sección 1) y la forma de trabajar (sección 0).

Convención de certeza:
- **[LEÍDO]**: el código o texto fue leído y lo citado es literal (archivo y commit indicados).
- **[NO LEÍDO]**: no se ha leído. No lo des por cierto; léelo antes de cambiar nada.
- **[INFERIDO]**: conclusión derivada de lo leído o de memoria, no verificada ejecutando ni leyendo el código.
- **[DEL USUARIO]**: lo dijo el usuario en la conversación; no se ha comprobado.

---

## 0. Enfoque de trabajo

- Todo ocurre en la computadora Windows del usuario: compilar y probar. La IA no ejecuta el motor ni toca los archivos del usuario.
- La IA puede clonar DERP y UZDoom en su propio entorno para **leer**. En esta sesión clonó DERP sin problema (GitHub está permitido en su red). Al empezar cada sesión se dice el commit del usuario y la IA lee ese mismo commit.
- **Regla de lectura obligatoria:** no se entrega un cambio sin haber leído completo el código que toca y el que lo llama. Si no se leyó, se dice y primero se lee.
- Cambios al mod: pk3 nuevo con nombre nuevo, como hasta ahora (rXXX). El usuario prueba en el motor; la IA solo pasa `comprobar_mod.py` y busca en el código.
- Cambios al motor (si llegan): parche con `git apply` o ediciones con archivo, línea y texto exacto.
- Pasos pequeños; cada etapa termina en algo que el usuario puede probar.
- El usuario escribe en español; las respuestas, en español.

---

## 1. Proyectos y versiones

| | Dato |
|---|---|
| Referencia | DERP v0.8.0.1-hotfix2, https://github.com/robongrui/derp, commit `7d10b8de243939ca7e58f437e61ea20c0b939f72` (clonado por la IA el 20 dic 2026, `Release notes for v0.8.0.1-hotfix2`). GPL-3.0 con un término adicional de atribución (sección 7(b)); ver 6. **[LEÍDO]** |
| Qué es DERP | Port del código de DOOM 1997 (C) con renderizador GPU propio en C++ (SDL3, Vulkan/Metal). No lee ZScript, GLDEFS ni pk3 de GZDoom. **[LEÍDO]** (README) |
| Motor objetivo | UZDoom 5.0.3, tag `5.0.3` = commit `7910df7102033fd7754a317f3254f24101135926`, el que corre el usuario. **[DEL USUARIO]** (plan anterior, sección 1) |
| Entorno de compilación del usuario | Clon en `C:\Users\GABRIEL\UZDoom`, rama `rs-destruccion`. Visual Studio Community 2026 (MSVC 19.52), CMake 4.5.2, Python 3.15.3, generador "Visual Studio 18 2026" x64. Compiló 5.0.3 sin cambios (6 min 23 s) y corre. Hay que desmarcar `BUILD_TESTING` y `ABSL_BUILD_TEST_HELPERS` en CMake. **[DEL USUARIO]** (plan anterior, 10.4 y 11.1; no se ha vuelto a comprobar hoy) |
| Mod del usuario | RS Completo. Última entrega probada por el usuario: ver CAMBIOS. Última entrega en esta conversación: `rs_r491_bordes_nitidos.pk3` (sprites de Saiga y granada de humo; sin probar en el motor) |

Recomendación **[INFERIDO]**: no mezclar este trabajo con la rama `rs-destruccion` (parches del cráter de Tuin). Si llega a hacer falta tocar el motor, crear una rama nueva desde `5.0.3` (por ejemplo `rs-gore`).

---

## 2. Decisión de fondo: qué se traduce y dónde

DERP separa **las reglas** (cuándo y cuánto se mutila) del **dibujo** (cómo se ve). Esa separación es la que hace posible el plan.

| Parte | Dónde vive en DERP | Dónde iría en RS Completo | Certeza |
|---|---|---|---|
| Reglas: cuándo sale la cabeza, un brazo, una pierna, el corte por la mitad, el reventón | `platform/scene3d/gore.cpp` (173 líneas) | ZScript, traducción casi línea por línea | **[LEÍDO]** el origen; el destino **[INFERIDO]** |
| Efectos: cabeza o miembro volando, chorro del cuello, sonido | `ragdoll_gore.cpp`, `head_burst.cpp`, `tear_fibres.cpp`, audio sintetizado | ZScript: actores con sprite propio, partículas, sonidos | **[INFERIDO]** |
| Dibujo del cuerpo: agujeros en el sprite que siguen entre cuadros, recorte por altura, ragdoll redibujado a sprite, mapa de huesos | `wounds.cpp`, `wound_attachment.h`, `gore_cut.cpp`, `ragdoll_pixels.cpp` y más | No se porta tal cual. Aproximar con actores pegados, cuadros propios o, solo si hace falta, un cambio al motor (etapa 6) | **[LEÍDO]** las cabeceras; el destino **[INFERIDO]** |

DERP es C/C++ sobre otro motor: no se copia código, se traducen reglas y se reconstruyen efectos.

---

## 3. Reglas de gore de DERP **[LEÍDO]** (`platform/scene3d/gore.cpp`, commit `7d10b8d`)

Constantes y definiciones:

- **Dureza (`toughness`)** = `clamp(spawnhealth, 20, 50)`. Cabezas y miembros son del mismo tamaño en todos los monstruos, así que no se usa la salud completa.
- **Muerte por encima de la línea de gib (`gibKill`)**: un disparo (hitscan) que mata pasando la salud negativa de gib de Doom. En DERP el gore lo toma como "mutilar" en vez de la animación de gib, con reglas más permisivas.
- **Perdigones por zona**: cada perdigón de la muerte lleva su posición (`u` a lo ancho, `z` de alto). La cabeza es lo que queda sobre `neck`; el cuello es una franja de ±1,2 unidades alrededor de `neck` (`ragdoll_gore.cpp`, `goreHeadOf`).

| Efecto | Regla (muerte normal) | Con `gibKill` |
|---|---|---|
| Cabeza **reventada** (`BLOWN`) | ≥2 perdigones en la cabeza y daño en cabeza ≥ `max(dureza, 30)` | ≥2 en la cabeza |
| Cabeza **cortada entera** (`SEVERED`) | ≥4 perdigones en el cuello, no menos que en la cabeza, y daño en cuello ≥ `max(dureza·6/5, 30)` | ≥3 en el cuello (y ≥ los de la cabeza) |
| Cabeza **rota** (`TORN`) | ≥1 perdigón en la cabeza y daño ≥ `max(dureza/2, 15)` | ≥1 en la cabeza |
| **Brazo** arrancado | ≥2 perdigones con daño ≥ `max(dureza·3/5, 20)` | cualquier perdigón |
| **Pierna** arrancada | igual que el brazo | ≥2 perdigones |
| Miembros por **explosión** | daño ≥ `dureza·3/2` arranca 1; ≥ `dureza·5/2` arranca 2 | — |
| **Corte por la mitad** | solo monstruos "hefty" (`spawnhealth` entre 300 y 1999). Con puntería libre: ≥4 perdigones en la cintura con daño ≥ `max(2·saludCintura, 40)`; sin ella: ≥6 y `max(4·saludCintura, 70)`. `saludCintura` = 100 si es hefty, si no su `spawnhealth` | 3 perdigones (libre) o 5 (autoapuntado) |
| Cuerpo **reventado** (`goreBurst`) | telefrag siempre; daño ≥10000; cohete directo con daño ≥ 2·salud; monstruos sin rig: daño ≥ `max(salud/2, 80)` en un tic | — |
| **Pulso del muñón** | latido cada `7 + 0,5·n + azar(0..3)` tics; fuerza `exp(−t/90)`; se apaga bajo 0,08 | — |
| **Chorro inicial** | 28 tics, `(1 − t/28)²·(0,75 + 0,25·azar)` | — |

Otros datos leídos:
- Ajustes de prueba por línea de comandos (`-gorehead`, `-gorearm`, `-goreleg`, `-gorecut`, `-goreburst`, `-goreblast`) que fuerzan cada resultado: útil para probar.
- El gore **cambia las reglas del juego**, está activado por defecto y se apaga en demos y partidas en red. Puede romper partidas guardadas y demos (README).
- Los cuerpos arrancados siempre caen como ragdolls (README).
- Tamaño de los archivos de gore: `gore.cpp` 173, `gore_blow.cpp` 437, `gore_legs.cpp` 103, `gore_guts.cpp` 62, `gore_cut.cpp` 60, `gore_cuts_stock.h` 97, `head_burst.cpp` 208, `ragdoll_gore.cpp` 515, `tear_fibres.cpp` 305, `wounds.cpp` 786. En total unas 2.750 líneas, de las cuales solo `gore.cpp` es "reglas puras".

---

## 4. Lo que RS Completo ya tiene y sirve de base **[LEÍDO en el pk3 r487 extraído]**

- **Impacto por zona de las balas.** `salud_enemigos.zs` usa `RealBullet.hitLoc` y `RealEnemyFire.ZoneOf(v, b.hitLoc)` con una zona `Z_HEAD`. Eso reemplaza lo que en DERP son los "perdigones con posición `u`, `z`". Hay que comprobar que el escopetero y los perdigones de escopeta también pasan por `RealBullet` (**[NO LEÍDO]**).
- **Tirada de cabeza.** `RSTrauma.HeadRoll` ya decide letal, grave o roce en un balazo a la cabeza (solo para humanos, con la cvar `rs_enem_trauma`). Habría que decidir si las reglas de DERP la sustituyen o se suman (ver 7).
- **Muerte forzada.** `After` llama a `v.DamageMobj(... DMG_FORCED ...)` para matar tras el tiro letal. **[LEÍDO]**
- **Zonas de cuerpo de compañeros**: `companero_cuerpo_zonas.zs` (269 líneas). **[NO LEÍDO]** a fondo; solo existen sus nombres.
- **Estado `XDeath` del zombieman** existe (`enemigos_zombieman.zs` l. 125). **[LEÍDO]** solo la línea.
- Sangre y salpicaduras del mod: **[NO LEÍDO]** para este plan.

---

## 5. Etapas (una por sesión; cada una termina en algo que se puede probar)

### Etapa 0 – Antes de escribir código (solo lectura)
Leer en el mod: cómo pasa un perdigón de escopeta por `RealBullet`, `ZoneOf` y su tabla de zonas, la tirada `HeadRoll`, el estado `XDeath` y `Death` de zombieman y escopetero, y qué sangre y gibs ya se sueltan. Leer en DERP `ragdoll_gore.cpp` (`goreHeadOf` completo) y `head_burst.cpp`. Resultado: lista exacta de qué hay y qué falta.

### Etapa 1 – Cabeza arrancada del zombieman y el escopetero (solo mod)
Reglas de la cabeza (sección 3) sobre las zonas del mod. Resultados: cabeza que sale volando como actor, cuerpo que cae sin cabeza, chorro de sangre del cuello con el pulso de DERP, sonido. Probar con un cvar que fuerce el resultado (a imagen de `-gorehead`). Hace falta arte: sprite de cabeza y de cuerpo sin cabeza por monstruo (ver 7).

### Etapa 2 – Brazos y piernas
Reglas de brazo y pierna por disparo y por explosión (`dureza·3/2`, `·5/2`). Actores de miembro y sprite del cuerpo con el miembro de menos.

### Etapa 3 – Cuerpo reventado
`goreBurst` sobre el `XDeath` existente, con trozos sueltos como actores.

### Etapa 4 – Corte por la mitad (monstruos hefty)
Dos cuadros por monstruo (piernas y torso) o, si el arte no alcanza, decidirlo en la etapa 6.

### Etapa 5 – Ajuste y rendimiento
Tope de gibs simultáneos (DERP limita a 12 cabezas reventándose a la vez, `maxHeadBursts`), cvars, opción para apagarlo, y revisar guardado de partidas.

### Etapa 6 – Solo si hace falta: cambios al motor
Decidir **después** de ver las etapas 1 a 4. Candidatos: recortar un sprite por altura (para cortes y agujeros sin dibujar cada cuadro) y dibujar marcas de herida en el sprite. Requiere leer primero el dibujo de sprites de UZDoom 5.0.3 (`hw_sprites.cpp` y relacionados), **[NO LEÍDO]**. Todo cambio va en rama nueva desde `5.0.3`. No se empieza esta etapa sin una lista de lo que ZScript no pudo hacer.

### Fuera de este plan
- **IA de escuadra de DERP** (cobertura, turnos, imps en manada). DERP la describe en su README, pero su código (`platform/games/doom/` y otros) **[NO LEÍDO]**. Si se quiere, se hace un plan aparte; el mod ya tiene IA propia de cobertura y desvío.
- **Iluminación, clima, sonido sintetizado, reflejos**: el usuario las cubrirá con otros mods.

---

## 6. Licencia y créditos

- DERP es GPL-3.0 con un término de atribución obligatoria (sección 7(b)): las obras derivadas que contengan sus aportaciones originales deben conservar el texto "DERP, the DOOM Engine Remaster Project — https://github.com/robongrui/derp". El texto completo está en `NOTICE.txt` del repo. **[LEÍDO]** (README).
- Reescribir las reglas desde cero en ZScript sigue siendo basarse en su diseño; si se traduce directamente su código, aplica la licencia. **Decisión del usuario pendiente**: añadir DERP a `CREDITOS.txt` del mod en cualquier caso, y revisar el texto de `NOTICE.txt` antes de publicar.
- Un fork del motor (etapa 6) obliga a publicar el código fuente (GPL) y que quien juegue use tu ejecutable.
- Lo mismo con el arte: los sprites de DERP se generan desde los sprites del WAD con scripts del repo. Si se reutilizan, revisar su licencia primero (**[NO LEÍDO]**).

---

## 7. Decisiones abiertas (resolver antes de la etapa 1)

1. **Cabeza: ¿reglas de DERP o `HeadRoll` del mod?** Ya existe una tirada de cabeza con probabilidades (letal, grave, roce). Opciones: dejar que `HeadRoll` decida *si* muere y que las reglas de DERP decidan *cómo se ve* (reventada, cortada, rota); o reemplazar una por otra.
2. **Arte.** Cada mutilación necesita sprites: cabeza suelta, cuerpo sin cabeza, miembros. Opciones: dibujarlos a mano; recortarlos de los sprites del WAD con un script de Python (como se hizo con las herramientas del mod); o tomarlos de DERP si la licencia lo permite. Hay que elegir antes de la etapa 1.
3. **Qué monstruos.** Propuesta: empezar con zombieman y escopetero (humanos, cabeza clara), luego el imp.
4. **Con qué armas.** En DERP importa la escopeta y la súper escopeta (muchos perdigones). Hay que ver cómo tira los perdigones la escopeta del mod.
5. **Rama.** Confirmar que el trabajo de motor, si llega, va en una rama nueva y no en `rs-destruccion`.
6. **Guardado de partidas.** DERP avisa de que el gore puede romper guardados. Ver qué pasa con los actores de miembros al cargar.

---

## 8. Lista de lo no leído (para no suponer)

De DERP:
- Todo `ragdoll_gore.cpp` salvo `goreHeadOf` en sus primeras 35 líneas; `gore_blow.cpp`, `gore_legs.cpp`, `gore_guts.cpp`, `gore_cuts_stock.h` salvo cabeceras; `head_burst.cpp` salvo cabecera y estructuras; `tear_fibres.cpp` salvo cabecera; el cuerpo de `wounds.cpp`.
- El mapa de huesos (`skeletons.cpp`) y los scripts de Python de `scripts/`.
- La IA de escuadra y todo lo que no sea gore.
- `PLAY.md`, `heretic/README.md`, `doom-ragdoll-to-sprite.pdf` (solo se leyó el resumen del principio).

De UZDoom 5.0.3 en esta sesión: **nada**. Lo que hay del plan anterior (secciones de destrucción de geometría) es lectura de otra sesión y de otro tema. Falta, para las etapas 1 a 5: la API de ZScript para soltar actores con velocidad y sprite propios, `A_SpawnItemEx`, cómo se cambia el sprite de un actor muerto en tiempo de ejecución, y límites de actores.

Del mod: `RealBullet` completo, `ZoneOf` y su tabla, `RSTrauma.HeadRoll`, sangre y salpicaduras, las muertes de zombieman y escopetero, `companero_cuerpo_zonas.zs`.

---

## 9. Cómo trabajar para gastar poco uso

- Una etapa por sesión. Adjuntar este archivo, el pk3 vigente, y decir la etapa.
- No volver a leer DERP entero: la sección 3 resume las reglas y la sección 8 lista lo pendiente.
- Al cerrar cada etapa, actualizar este archivo: qué quedó, qué cambió, qué sigue **[NO LEÍDO]**.

---

## 10. v2: resultado de la Etapa 0 (lectura del mod r491, 20 dic 2026)

Leído completo en `rs_r491_bordes_nitidos.pk3`: `nucleo_bala.zs` (256), `nucleo_dano.zs` (cola de daño), `salud_enemigos.zs` (109), `enemigos.zs` líneas 1–125 (zonas), `enemigos_zombieman_dano.zs` desde la 100, `enemigos_zombieman.zs` 90–150, y de `salud_trauma.zs` solo `HeadRoll` (l. 225–262). Del resto solo líneas sueltas por `grep`. **[LEÍDO]** salvo lo indicado.

### 10.1 Lo que ya existe

1. **Los perdigones llevan posición.** La escopeta (`armas_escopeta.zs` l. 90), el AA-12 y la súper escopeta disparan `RealBullet` con `queued = true`. Cada perdigón llama a `BulletHitActor` con su `hitLoc`, y de ahí sale su zona con `RealEnemyFire.ZoneOf`.
2. **Las zonas son 5**: cuerpo, cabeza, piernas, brazo izquierdo, brazo derecho. Salen de la altura relativa: cabeza si `h ≥ 0,78`, piernas si `h < 0,38`; brazo si el desvío lateral es ≥ 0,45 del radio (no cuenta en disparos de costado, entre 60° y 120°). **No hay cuello ni cintura.**
3. **`HeadRoll`** (letal / grave / roce, según calibre, centro o borde y casco) ya decide si un balazo a la cabeza mata. En enemigos solo corre con `rs_enem_trauma` (apagada por defecto), solo en humanos (zombieman, sargento, chaingunner) y solo con balas `RealBullet`. `RSEnemTrauma.After` mata con `DamageMobj(vida+1, DMG_FORCED)`. Ese punto es el enganche natural para la decapitación.
4. **El desmembramiento de brazos ya existe** (`rs_desmembrar`, apagado por defecto, r100): en zombieman y sargento el brazo izquierdo y luego el derecho se pierden al acumular `ARM_LOSS = 14` de daño en ese brazo. Hay estados `mut` 0/1/2, sprites de vida `ZSBR` y `ZNBR`, y el arma cae. Chaingunner no pierde brazos, solo apunta peor.
5. **Piernas**: solo cojera (`legDmg` ≥ `LEG_LIMP`), no se pierden.
6. **`XDeath`** del zombieman usa los cuadros vanilla `POSS M–U`; el del sargento reutiliza los mismos para los tres estados de brazos. Las muertes `Death1` y `Death2` usan los cuadros `POSS H–L` (los de muerte de `ZSBR` y `ZNBR` no existen).
7. **Control de gibs ya hecho a mano**: `RealDamageQueue.WorldTick` limita el daño a justo por debajo del umbral de gib salvo a quemarropa (`gibDist`; 32 unidades en escopeta y AA-12), y `rs_cabeza_sin_gib` evita que un balazo a la cabeza reviente al soldado.

### 10.2 Lo que falta o estorba

- **La cola de daño pierde la zona.** `RealDamageEntry` solo suma `totalDamage` por (víctima, atacante) y lo aplica en el siguiente `WorldTick`. Las reglas de DERP cuentan **perdigones por zona** y **daño por zona**. Hay que añadir a `RealDamageEntry` contadores y daño por zona (cabeza, cuello, brazo, pierna, cintura) y que `BulletHitActor` los rellene. Es el cambio central de la etapa 1.
- **Falta definir cuello y cintura** en `ZoneOf`. Propuesta **[INFERIDO]**: cuello = franja justo bajo `ZONE_HEAD`; cintura = franja alrededor de la mitad de la altura. Anchos por decidir con pruebas.
- **No hay ningún actor ni sprite de cabeza, miembro o trozo.** El arte de la sección 7.2 sigue sin decidir.
- **Súper escopeta: `b.gibD = 0.0`** (`armas_superescopeta.zs` l. 90). Con la lógica de la cola eso significa que **nunca revienta a nadie**, ni a quemarropa. Puede ser intencional, pero choca con DERP (donde la súper escopeta a quemarropa arranca la cabeza). Hay que preguntar al usuario.
- **`rs_enem_trauma` está apagada** por defecto: sin ella no corre `HeadRoll` en enemigos.
- El gore de DERP solo corre con `RealBullet`. Los disparos de compañeros pasan por `companero_punteria.zs`, que aquí **[NO LEÍDO]**.

### 10.3 Cambios al plan

- **Etapa 1 (cabeza)** ahora empieza por ampliar `RealDamageEntry` con datos por zona, y define cuello y cintura. Después: reglas de cabeza (reventada, cortada, rota) en `WorldTick`, cuando ya se conoce el conjunto de perdigones.
- **Etapa 2 (brazos y piernas)** deja de partir de cero: ya hay estados de brazo perdido. Pasa a ser: unir `ARM_LOSS` con la regla de DERP (≥2 perdigones y daño ≥ `max(dureza·3/5, 20)`), soltar el brazo como actor, y añadir pierna arrancada.
- **Decisión 7.1 (cabeza)** con recomendación: `HeadRoll` decide *si* muere el balazo a la cabeza (se conserva); las reglas de DERP deciden *cómo se ve* (rota, cortada, reventada). Para perdigones de escopeta, que `HeadRoll` no cubre bien (su tabla es por bala), mandan las reglas de DERP. **[INFERIDO]**

### 10.4 Lo que sigue **[NO LEÍDO]** tras la etapa 0

`ZoneHit` del sargento y del chaingunner; `companero_punteria.zs`; `armas_escopeta.zs` completo (solo se leyó `Ballistics`); `SpawnBlood`/salpicaduras; cómo cae el arma al perder un brazo (`DropWeapon`); `ZONE_*` en compañeros (`companero_cuerpo_zonas.zs`); la API de ZScript para soltar actores con velocidad y sprite propios (de UZDoom 5.0.3, nada leído).

---

## 11. v3: lectura del dibujo del gore en DERP (commit `7d10b8d`, 20 dic 2026)

Leído **completo**: `gore_cut.cpp` (60), `ragdoll_pixels.cpp` (103). Leído **en parte**: `wounds.cpp` l. 1–260 de 786 (estructura `Wound`, `surfaceHit`, `woundHit`, `boneOf`, `bonePoint`, `cutOf`); `wound_attachment.h` l. 1–80 de 122; `head_burst.cpp` l. 1–70 de 208; `ragdoll_gore.cpp` l. 1–110 de 515 (`goreHeadOf`, `goreHalvesOf`, `goreLegsStart`); `ragdoll_body.cpp` l. 1–45 de 478; `ragdoll_card.cpp` l. 1–30 de 407. Solo **cabecera (20–25 líneas)**: `gore_legs.cpp`, `gore_guts.cpp`, `tear_fibres.cpp`, `gore_blow.cpp`, `skeletons.cpp`. **[LEÍDO]** lo citado.

### 11.1 Hallazgos

1. **El gore pesado es un efecto de la muerte, sobre un ragdoll.** `goreHeadOf` y `goreHalvesOf` reciben "los perdigones del golpe que mata" y deciden entonces. Cabeza arrancada, cortes por la mitad, miembros y reventón ocurren **al morir el monstruo**. **[LEÍDO]**
2. **El ragdoll es un cuerpo 3D levantado desde el sprite.** `ragdoll_body.cpp`: "un dibujo con esqueleto elevado a relieve"; cada texel sube según el tubo que halla `sprite_normals.cpp`; el sprite lateral (rotación 3) da la profundidad, el trasero (rotación 5) pinta la espalda; cada esquina lleva pesos de las partes que sigue (pelvis, pecho, cabeza, muslo, espinilla, brazos). `ragdoll_card.cpp` lo vuelve a dibujar como sprite en cada tic con una cámara virtual. **[LEÍDO]** Los umbrales de cabeza usan datos de ese cuerpo (`body->neck`, `headMiddle`, `headWidth`, `hasHead`). **Esto no se porta**: es el renderizador y el rig propio de DERP.
3. **Hay datos hechos a mano por monstruo.** Los incluye `death_rigs_stock.h`, `skeletons_stock.h`, `skeletons3d_stock.h`, `gore_cuts_stock.h` (las manos que cuelgan junto a la cadera del zombieman, según `gore_cut.cpp`). Valen para los sprites vanilla; **no valen** para los sprites propios del mod (`ZSBR`, `ZNBR`). **[LEÍDO]** que existen; contenido **[NO LEÍDO]**.
4. **Lo que sí es lógica de píxeles, sin ragdoll:**
   - `cutMask` (gore_cut.cpp): recibe una imagen (`pixels[i*2]` = índice de paleta, `pixels[i*2+1]` = alfa) y una altura de corte. Marca como agujero todo lo que queda sobre el corte, con borde irregular (±0,8 texel por columna con semilla), dibuja la cara del corte con la textura de tripas y dos puntos de hueso, y quita las manos que cuelgan. Es una función pura de imagen, altura y semilla.
   - `doom_wounds::map` / `mapNear` (wound_attachment.h): sigue un punto herido de un cuadro al siguiente comparando parches de 5×5 y posición de filas. Solo usa `Frame{ancho, alto, left, top, píxeles}`. Dice que es una heurística acotada para cuadros de la misma vista.
   - Biblioteca de tripas (`gore_guts.cpp`): el último cuadro de `xdeath` del monstruo se usa como textura de su carne; si no tiene, toma el de otro. Idea simple y portable.
   - Reventón de cabeza (`head_burst.cpp`): parte los texels de la cabeza en piezas con un Voronoi irregular, las separa del punto de impacto y las desvanece con tramado. Necesita los texels de la cabeza (`HeadTexel`); su origen es el relieve.
5. **Los agujeros de bala (`wounds.cpp`) corren con el juego en marcha**: guardan hasta 10 heridas por monstruo, calculan el texel golpeado cortando un rayo contra los cuadriláteros del sprite dibujado, y lo siguen entre cuadros. Para llevarlos a UZDoom haría falta modificar la textura del sprite por actor en tiempo de ejecución. **[LEÍDO]** el mecanismo; el diseño del motor **[NO LEÍDO]**.
6. **Formato de píxel**: DERP trabaja con índices de paleta de Doom (`PLAYPAL`) y un alfa de todo o nada; sus heurísticas de color (`paletteDifference`, `nearestPalette`) dependen de eso. UZDoom dibuja con texturas en color; esas funciones habría que reescribirlas, o ejecutar el trabajo fuera del juego sobre los sprites del WAD.

### 11.2 Qué cambia para la decisión (fork o solo mod)

**[INFERIDO]**, a verificar leyendo UZDoom (sesión 2) y el resto de DERP:

- Como el gore pesado ocurre **al morir**, no hace falta editar sprites vivos. Basta con **sprites ya hechos** para las poses de muerte. En el zombieman de Doom los cuadros de muerte `H` a `L` tienen una sola rotación. Para cabeza arrancada se necesitarían versiones sin cabeza de esos cuadros, más un sprite de cabeza. Para corte por la mitad, piernas y torso por separado.
- Esos sprites se pueden **generar fuera del juego con un script de Python** que haga lo que hacen `cutMask` y la biblioteca de tripas, sobre los sprites del WAD del usuario. Habría que elegir a mano o con regla la fila del cuello de cada cuadro (en DERP la da el rig). No haría falta tocar el motor. Dudas: la calidad del resultado en cada cuadro, y que el script necesita el WAD en la PC del usuario (la IA no lo tiene).
- Lo que **sí exige motor**: agujeros de bala en el sprite de un monstruo vivo, y el ragdoll redibujado. Quedan fuera del plan, o para la etapa 6 si el usuario lo pide.
- El reventón de cabeza y las fibras (`tear_fibres.cpp`) se aproximan con actores pequeños y partículas en ZScript, no con el método de DERP.

### 11.3 Sin leer todavía

`wounds.cpp` l. 260–786 (`addWound`, `woundMask`, `woundHoles`, profundidades de herida); `wound_attachment.h` l. 80–122 (`mapNear`); `head_burst.cpp` l. 70–208; `ragdoll_gore.cpp` l. 110–515; `gore_legs.cpp`, `gore_blow.cpp`, `gore_guts.cpp`, `tear_fibres.cpp` salvo cabeceras; `ragdoll_body.cpp`, `ragdoll_card.cpp`, `ragdoll_doll.h`, `ragdoll.cpp`, `stump_rim.cpp`, `body_burst.cpp`, `spray.cpp`; los `*_stock.h`; `scripts/` de Python (para ver si hay algo reutilizable ya hecho para generar cuadros fuera del juego). **De UZDoom 5.0.3: sigue sin leerse nada sobre sprites ni la API de ZScript para actores sueltos.**

---

## 12. v4: lectura de UZDoom 5.0.3 y del resto del gore de DERP (20 dic 2026)

UZDoom clonado por la IA en `tag 5.0.3`, `git log` da `7910df7102033fd7754a317f3254f24101135926` (el mismo commit del usuario). **[LEÍDO]** lo citado.

### 12.1 Lo que se leyó

- DERP: `head_burst.cpp` l. 70–208 (resto); `ragdoll_gore.cpp` l. 110–300 de 515 (`goreLegsStart`, `goreHeadStart`, `goreArmsOf`, `goreBlastLimbsOf`, inicio de `goreArmsStart`).
- UZDoom: `hw_sprites.cpp` solo l. 697–800 (`PerformSpriteClipAdjustment`, inicio de `Process`), 975–1030 (selección de textura, incluido `picnum`) y 1100–1135; el archivo tiene 1821 líneas. `wadsrc/static/zscript/visualthinker.zs` completo. `engine/base.zs` l. 330–350 (`TexMan`), 435–495 (opciones `DTA_*`, solo las líneas que citan recorte) y 535–600 (`Canvas`, `Screen`). `v_2ddrawer.cpp` l. 1236–1259 (`GetTextureCanvas`). `animations.cpp` l. 694–760 (`ParseCanvasTexture`, `ParseCameraTexture`). De `actor.zs` solo líneas sueltas por `grep` (campos `sprite`, `picnum`, `SpriteOffset`, `Translation`, `A_SpawnDebris`, `A_SetRenderStyle`, `SetShade`).

### 12.2 Hallazgos sobre DERP

1. La cabeza reventada es un cuadro de 64×64 que **se rehace cada tic durante ~⅓ de segundo**: reparte los texels de la cabeza en 5–11 piezas con un Voronoi irregular, las separa del punto del disparo y las desvanece con tramado. Detrás va una nube de sangre con ruido. Máximo 12 a la vez. Es lógica de píxeles, pero parte de la lista de texels de la cabeza (`HeadTexel`), que en DERP sale del relieve 3D.
2. La **cabeza cortada** vuela como "pieza voladora": un sprite hecho con los texels de la cabeza (colores del frente y de la espalda), sujeto al cuello unos tics por fibras que se estiran y luego se sueltan; al soltarse se oye el desgarro y el cuello chorrea. Los brazos y las piernas igual, con el muñón con borde desgarrado.
3. Brazo: cuenta perdigones **a ≤3,0 unidades de los huesos** (hombro, codo, mano) y no sobre el torso. Pierna: a ≤2,5 de los huesos de la cadera, rodilla y tobillo; si el perdigón cae en el muslo, sale la pierna entera por la cadera; en la espinilla, solo desde la rodilla. Todo lo toma de la pose de reposo del rig, no del sprite.
4. Para las piernas de un monstruo cortado por la mitad, por defecto DERP **usa los cuadros de muerte del propio monstruo recortados con `cutMask`**, que caen hacia atrás como Doom los dibujó (el modo con rig propio es opcional, `-gorelegsrig`).
5. El gore también se aplica a **cadáveres** (`goreCorpseHit`, mencionado en comentarios): disparar un cuerpo ya muerto puede arrancarle partes. **[LEÍDO]** solo el nombre.

### 12.3 Hallazgos sobre UZDoom 5.0.3

1. **`Actor.picnum` ya existe y se usa en el dibujo** (`hw_sprites.cpp` l. 805–806 y 984–1000): si un actor tiene `picnum` válido, el motor lo dibuja con esa textura (`TexMan.GetGameTexture(thing->picnum)`) en vez de con su sprite, incluso con `sprite == 0`. El comentario del código lo llama "CustomSprite-style direct picnum specification". Si la textura tiene rotaciones, elige la vista según el ángulo. No exige cambiar el motor.
2. **Texturas canvas**: se declaran en ANIMDEFS (`canvastexture NOMBRE ancho alto`, `animations.cpp` l. 323 y 698) y se obtienen con `TexMan.GetCanvas(nombre)`. La clase `Canvas` (base.zs l. 540) ofrece `DrawTexture(tex, animate, x, y, ...)`, `Clear`, `Dim`, `SetClipRect`. Las opciones de `DrawTexture` incluyen **`DTA_ClipTop/Bottom/Left/Right`, `DTA_SrcX/Y/Width/Height`, `DTA_FlipX`, `DTA_FillColor`, `DTA_Alpha`, `DTA_Rotate`, `DTA_TranslationIndex`**. Es decir: se puede dibujar un sprite del juego, recortado por altura o por columna, sobre una textura propia, **sin tocar el motor y sin guardar ningún archivo derivado**.
3. **`VisualThinker`** (visualthinker.zs) es un sprite ligero: `Pos`, `Vel`, `Scale`, `Offset`, `Roll`, `Alpha`, `Texture` (cualquier `TextureID`), traducción de color y estilo de render; se puede derivar y sobrescribir `Tick`. Sirve para cabezas y trozos que vuelan sin colisión de actor.
4. `PerformSpriteClipAdjustment` solo hunde los sprites en el suelo y no tiene que ver con el recorte por altura que necesitamos.

### 12.4 Lo que NO se pudo comprobar leyendo (hay que probarlo)

- **Si un `picnum` apuntando a una textura canvas se dibuja bien en el mundo 3D.** Es probable (el motor la trata como textura de juego), pero no leí el código que sube y actualiza las canvas.
- **En qué ámbito y momento se puede dibujar en una canvas** (¿solo en `ui`, p. ej. en eventos de render, o también desde el `play` del actor?) y **cuándo se refresca**. En el motor `Canvas` está sin etiqueta de ámbito en `base.zs`, pero `Screen.*` y varias variables sí son `ui`. Sin leer eso no sé si el recorte debe pedirse desde un manejador de eventos de interfaz. Esto importa en multijugador y al cargar partidas.
- **Si el canvas se guarda en partidas**: no se guarda (es un dibujo, no estado), así que al cargar hay que volver a dibujarlo. **[INFERIDO]**
- El tamaño de una canvas es fijo y se declara de antemano, así que cada pieza simultánea necesita su canvas ya declarada (N fijo, como el límite de 12 cabezas de DERP).
- `DrawTexture` con un sprite del WAD: la forma de obtener el `TextureID` de un cuadro sprite (`TexMan.CheckForTexture("POSSH0", Type_Sprite)`) **[INFERIDO]**.

### 12.5 Tres vías para cuerpo sin cabeza, piernas, torso y piezas

| Vía | Qué es | Pro | Contra |
|---|---|---|---|
| **A. Sprites generados antes** | Script de Python en la PC del usuario, sobre su WAD, hace los PNG recortados y se meten al pk3 | Robusto; cualquier ámbito; sin dudas sobre guardado | **El pk3 llevaría arte derivado de los sprites de id Software (doom2.wad).** Hay que decidir si eso es aceptable antes de publicar. Cada cuadro hecho a mano o con regla |
| **B. Canvas en vivo (ZScript)** | Dibujar el sprite del WAD recortado en una canvas cada vez que haga falta, y mostrarlo con `picnum` o `VisualThinker` | No se distribuye arte derivado; funciona con cualquier sprite (también los del mod); sin motor | Sin probar; ámbito `ui` por confirmar; cada pieza gasta una canvas; hay que redibujar tras cargar partida |
| **C. Fork del motor** | Tocar `hw_sprites.cpp` | Solo esto permite agujeros de bala en sprites de monstruos vivos | Fork; compilar siempre; distribución del ejecutable |

**Recomendación [INFERIDO]:** probar B con un **experimento mínimo** (una canvas, un sprite recortado a media altura, mostrado en un actor con `picnum`) antes de decidir. Si falla, caer a A. C solo si el usuario insiste en los agujeros de bala.

### 12.6 Sigue sin leerse

`wounds.cpp` l. 260–786; `ragdoll_gore.cpp` l. 300–515; `gore_legs.cpp`, `gore_blow.cpp`, `gore_guts.cpp`, `tear_fibres.cpp` (salvo cabeceras); `ragdoll_body.cpp`, `ragdoll_card.cpp`, `ragdoll_doll.h`, `stump_rim.cpp`, `body_burst.cpp`, `spray.cpp`. UZDoom: casi todo `hw_sprites.cpp`; el código que sube y refresca las canvas (`FCanvasTexture`, `RenderTextureViews`/`UpdateCanvasTextures` o equivalente, **[NO LEÍDO]**); el ámbito `ui`/`play` de `Canvas`; `A_SpawnItemEx` y compañía. Mod: lo listado en 10.4.

---

## 13. v5: experimento de canvas (20 dic 2026)

**Decisión del usuario:** "lo que veas más conveniente y que sea lo más fiel posible a DERP". Se elige la vía B (canvas en vivo, ver 12.5): recorta el sprite original al morir, con borde irregular como `cutMask`, y no mete arte derivado del WAD en el pk3.

**Leído en esta ronda (UZDoom 5.0.3) [LEÍDO]:** `hw_entrypoint.cpp` l. 335–400 (las canvas con `NeedUpdate` se dibujan al empezar cada fotograma desde una lista de órdenes que luego se vacía; el contenido de la textura queda), `v_draw.cpp` `FCanvas::DrawTexture` (encola y marca `NeedUpdate`), `hw_sprites.cpp` l. 826–870 y 1036–1099 (con `picnum` **no** se corrige que las canvas están al revés: `if (!isPicnumOverride && isHardwareCanvas) swap(vt,vb)`), `animations.cpp` (opción `offset x y` de `canvastexture`), `zcc_compile.cpp` (ámbito de clases, sin concluir el de `Canvas`), `events.zs` (`RenderOverlay` es `ui`, `NetworkProcess` es `play`).

**Entregado:** `rs_prueba_canvas_corte.pk3` (ANIMDEFS con 4 canvas de 64×64 y anclaje (32,64); `zscript/gorecanvas.zs`: `GoreCanvasTest` dibuja desde `RenderOverlay` y crea 5 actores con `picnum` desde `netevent gorecut`; `netevent gorecut 1` voltea en vertical). Comprobado solo contra la sintaxis del código de UZDoom; **no compilado ni ejecutado**.

**Supuestos que la prueba verifica:** (1) una canvas recién creada es transparente o hay que limpiarla (figuras 2 y 3 sin `Clear`, 4 y 5 con `Clear`); (2) con `picnum` la canvas sale al revés y `bYFlip` lo arregla; (3) se puede dibujar en la canvas desde `ui` y verla en el mundo; (4) cambiar el corte y volver a dibujar actualiza la textura; (5) `SetClipRect` columna por columna da el borde irregular.

**Según el resultado:** todo bien → siguiente paso: piernas y torso reales del zombieman en el cuadro de muerte (`POSSH`–`POSSL`), con `VisualThinker` o actor, y la regla de corte de la sección 3 en la cola de daño (sección 10.2). Fondo negro → limpiar antes. Nada o error → vía A (sprites generados con Python) o preguntar por `ui` vs `play`.

**Decidido por el usuario (20 dic):** la súper escopeta a quemarropa **sí** puede arrancar cabezas (hay que cambiar `gibD = 0.0` en `armas_superescopeta.zs` l. 90; ver 10.2).

**Sigue pendiente:** lo de 12.6; si al usuario le importa distribuir arte derivado de doom2.wad (afecta a la vía A); si quiere agujeros de bala en sprites vivos (solo con fork).

---

## 14. v6: lectura completa de DERP (commit `7d10b8d`, 20 dic 2026)

### 14.1 Qué se leyó y qué no

**Leído completo [LEÍDO]:** `gore.cpp`, `gore_blow.cpp`, `gore_legs.cpp`, `gore_guts.cpp`, `gore_cut.cpp`, `gore_cuts_stock.h`, `stump_rim.cpp/.h`, `tear_fibres.cpp`, `flying_piece.cpp`, `body_burst.cpp`, `head_burst.cpp`, `wounds.cpp`, `ragdoll_gore.cpp`, `ragdoll_card.cpp`, `death_director.cpp`, `bone_map.cpp` (cabecera y arranque), `audio/gore_synth.c`; de `spray.cpp` las funciones de gore (`throwDrop`, `burst`, `sprayCutSpill`, `sprayKill`, `sprayHeadPop`, `sprayGush`, `sprayStump`, `sprayRain`); de `body_motion.cpp` la recogida de perdigones (`bodyHit`, `bodyKillingPellet`); de `ragdoll.cpp` el tramo de `startRagdoll` que aplica las reglas (l. 247-365); de `ragdoll_doll.h` los tests de corte y los campos de gore (l. 140-170, 285-335, 1060-1200); `NOTICE.txt`, `THIRD_PARTY.md`, README (secciones Blood, Wounds, Gore, Ragdolls), el PDF `doom-ragdoll-to-sprite.pdf` (solo trata el ragdoll, nada de gore), y los scripts de Python (cabeceras de todos los de `tests/`, cuerpo completo de `scripts/make_kick_frames.py` y `scripts/make_kneel_frames.py`, primeras 330 líneas de `death_ragdoll.py`).

**No leído, y por qué [NO LEÍDO]:** el cuerpo de la física del ragdoll (`ragdoll.cpp` resto, `ragdoll_doll.h` resto, `ragdoll_moves`, `ragdoll_body` resto, `death_falls`, `body_ball`, `caco_pop`, `standing_legs`, `skeleton_fit`) y los cuerpos de los laboratorios de Python (`death_*.py`, `skeleton_*.py`, `joint_finder.py`, `kneel_pose*.py`). Es simulación de cuerpo rígido y herramientas de edición; no se porta (14.4). Tampoco se leyó nada ajeno a gore (clima, luces, cielo, agua, música, IA de escuadra).

### 14.2 Correcciones a lo que decía el plan

1. **Los scripts de Python de DERP NO generan sprites de gore.** `scripts/make_kick_frames.py` y `make_kneel_frames.py` convierten PNG hechos con IA (patada y soldados arrodillados) a cabeceras C. Los de `tests/` son laboratorios que escriben páginas HTML con el arte del WAD, o editores de huesos que escriben tablas C. No existe en DERP un generador de cuerpos cortados que se pueda reusar tal cual.
2. **DERP no trae arte de gore.** Todo (mitades, cabezas, trozos) se recorta en tiempo real de los texels del sprite del WAD que se está jugando (`THIRD_PARTY.md`: "The game reads every other graphic, font, sound... from the WAD you play"). Los sonidos de gore se sintetizan (no hay samples).
3. **Pero el corte por la mitad es exactamente un recorte de imagen.** Ver 14.3.A. Eso era lo que el usuario recordaba: la parte portable de DERP es esa, y es una traducción directa a un script de Python que corre fuera del juego.

### 14.3 Catálogo de lo reutilizable

**A. Corte por la mitad (`cutMask`, `gore_cut.cpp`) [LEÍDO]**
- Es la vía por defecto de DERP para las piernas: se usan los **propios cuadros de muerte** del monstruo (POSS H–L, etc.), recortados. Cae "hacia atrás como Doom lo dibujó".
- `share = clamp(cutZ / standingTop, 0.05, 0.95)`, donde `standingTop` es la altura (`image.top`) del primer cuadro de reposo. Cada cuadro se corta al `share` de su propia altura.
- Borde por columna: `edge = share*image.top + 1.6*(hash(col,seed) − 0.5)` (±0,8 texel). Distancia `beyond = (image.top − (fila+0,5)) − edge`.
- Por texel: `beyond > 0` agujero; `−2,2 < beyond ≤ 0` **cara del corte**; `−3,2 < beyond ≤ −2,2` borde de sangre (estado 3, tono medio de la rampa de sangre); resto intacto.
- Luego se quitan las **manos que cuelgan junto a la cadera** con la tabla `gore_cuts_stock.h` (rectángulos `x0,y0,x1,y1` inclusivos, en el dibujo sin espejar, verificados por tamaño y hash FNV-1a del lump original). Ya hechos a mano: `POSSH0–POSSL0`, `SPOSH0–SPOSL0`, `CPOSH0–CPOSN0`, `SSWVI0–SSWVM0`, `TROOI0–TROOM0`, `BOSSI0–BOSSO0` y `BOS2I0–BOS2O0`, `SKELL1`, `SKELP0`, `VILER0–VILEZ0`. **Este es el dato que yo decía que faltaba.**
- Cara del corte: borde izquierdo/derecho de cada fila = color oscuro (estado 2); textura de tripas = el **último cuadro de `xdeath`** del monstruo muestreado desde un desplazamiento semillado (`gutsColour`); si no tiene, toma el de otro monstruo con el tinte de sangre del suyo; en la fila superior de la cara, dos puntos de hueso (fémures) al 30 % y 70 % del ancho de la cara (color paleta más cercano a (160,136,104)).
- Cuándo corta: reglas de la sección 3 (`goreHalves`). Los cortes en diagonal (`cutSlant`) existen solo en `gore_blow.cpp`, con ragdoll; el recorte de cuadros de muerte es siempre horizontal.
- **La mitad de arriba** en DERP es el ragdoll (no se porta). Para nosotros: el mismo cuadro de muerte, quedándose con lo que está sobre el corte + las manos de la tabla.

**B. Reglas de qué se arranca (ya en la sección 3) más lo nuevo [LEÍDO]**
- **Perdigones**: `GorePellet { z (altura sobre los pies), u (a lo ancho), damage, across, earlier }`. Se juntan **todos los de la tic del golpe que mata** (`bodyHit`, y `bodyKillingPellet` para los que atraviesan el cuerpo ya muerto, 10 de daño cada uno) más los **golpes anteriores** como "cicatrices": `earlier=true`, `damage=(damage+1)/2`, `u` reescalado por `across*sgn/acrossShot`; si `|acrossShot|<0,3` (disparo de costado) se descartan. Soldados arrodillados: la altura se corrige a la del dibujo de pie (`standingHeight`).
- Orden de decisión (`startRagdoll`): `goreHalvesOf` → si no, `goreHeadOf`; `goreArmsOf`; piernas solo si no hubo mitades; muerte en el aire (patada): brazo siempre, el otro 45 %, pierna 60 %; `goreBlastLimbsOf`; si fue "gib" con ≥8 perdigones y no arrancó nada, mitades forzadas.
- Brazo: perdigones a ≤ 3,0 unidades del hueso (hombro-codo-mano) y `(q.x − hombro.x)*lado ≥ −1,5`. Pierna: ≤ 2,5 de los huesos y en su lado de la cadera; si hay un perdigón en el muslo sale por la cadera, si no por la rodilla.
- **Disparos a cadáveres** (`goreCorpseHit`, 10 por disparo, `health = clamp(spawnhealth, 20, 80)`): cabeza arrancada a `health`, rota a `health/2`; brazo fuera a `health/2`; torso: mordiscos desde 20 acumulados (radio 2,5–4,5, máx. 8), reventón a `clamp(4·spawnhealth, 60, 200)`. Cadáver sin ragdoll: reventón a `clamp(spawnhealth, 30, 80)`.
- **Explosión sobre cadáveres** (`goreExplosion`): revienta si `daño − distancia ≥ min(spawnhealth, 60)`, `|dz| ≤ 64`; fuerza `clamp(0,8 + hurt/128, 1, 1,8)`.
- **Reventón de cuerpo** (`body_burst.cpp`): parte los texels del sprite que se ve en `count = clamp(6 + texels/150, 6, 28)` trozos (Voronoi irregular, `burstCut`); los `clamp(texels/500 + 2, 2, 6)` mayores de ≥ 24 texels vuelan como piezas; el resto se disuelve como imagen. Fuerza `blow = clamp(0,8 + daño/(4·spawnhealth), 1, 2)`; telefrag: 2. Aplastado: reventón con `blow` 1,3. **Parte de los texels del sprite directamente, sin ragdoll** (`seenTexels`): es portable.

**C. Sangre y pulso: cifras para ZScript [LEÍDO]** (velocidades en unidades/s; la gravedad de gotas es 1225 u/s² = 1 u/tic², la de piezas es 0,45 u/tic²)
- `stumpPulse`: latido en la tic `round(Σ(7 + 0,5·n + 3·azar))`, fuerza `exp(−t/90)`, se apaga bajo 0,08. `stumpStream`: 28 tics, `(1 − t/28)²·(0,75 + 0,25·azar)`.
- `sprayStump`: `round(6·fuerza)` gotas a `60..180·(0,4 + 0,6·fuerza)` a lo largo del eje ±0,25, subida `0..40`; chorro: `1 + round(2·stream)` gotas a `150..230·(0,5 + 0,5·stream)`, ±0,08 de dispersión; la primera gota es grande.
- `sprayHeadPop`: ráfaga 1 = 26 gotas (6 grandes), abanico ±1,1 rad, velocidad 70..250, subida 60..320; ráfaga 2 = 12 gotas, 360°, velocidad 20..100, subida 90..240.
- `sprayGush(size)`: 10+24·size gotas (2+5·size grandes), abanico ±0,9π, velocidad 40..(90+110·size), subida 30..(120+140·size); más 4+8·size lentas y una mancha en el suelo. Tamaño: 0,5 cráneo o trozo, 1 miembro o cabeza, hasta 2 cuerpo.
- `sprayCutSpill` (corte por la mitad): 28 gotas en anillo plano a 260..560, 10 en cascada hacia abajo, 5 trozos de tripa, charco grande al instante.
- `sprayKill` normal: `count = clamp(6 + overkill/3 + speed·2, 6, 26)`, `big = min(5, 2 + overkill/20)`. Gib: 32 gotas 360°.
- Gotas: máx. `maxDrops` vivas; una gota que cae a más de 2,5 s no deja mancha; caen en pared, suelo, techo o cristal; rápidas (>420 u/s) rebotan en 2-3 gotitas.

**D. Piezas voladoras (`flying_piece.cpp`) [LEÍDO]**
- Gravedad 0,45 u/tic². Cabeza: rebote de suelo 0,35 (agarre 0,6), de pared 0,45. Carne (todo lo demás): rebote 0,12 (agarre 0,4), de pared 0,15; **se pega a la pared** si llega a >1,0 u/tic y tiene ≤ 260 texels, 10–50 tics, resbalando 0,25 u/tic y dejando churrete cada 3 unidades; se pega al techo igual.
- Gira 22,5° por paso (16 pasos); muestra frente y espalda alternando cada media vuelta. Reposo: `still ≥ 6` tics o 350 tics desde el último empujón; se acuesta sobre su lado largo y deja un charco pequeño.
- Tope **64 piezas** vivas; la nueva retira la más vieja. Solo la **cabeza** se puede patear (decisión del usuario de DERP). Las piezas reaccionan a disparos y explosiones.
- Chorro del cuello mientras la cabeza vuela y no ha aterrizado.

**E. Fibras de desgarro (`tear_fibres.cpp`) [LEÍDO]**: puramente cosmético; la pieza queda unida unos tics (cabeza 5–7 fibras, aguantan 12–20 tics; miembro 4–6, 9–15), la última que se rompe suelta el chorro y el sonido de desgarro (al menos tic 2; todas fuera en la tic 11). Hecho para cámara lenta; el propio README dice que a velocidad normal es un parpadeo. **Se omite.** Lo que sí se conserva: la pieza sale con el 40 % de velocidad los primeros 2 tics (`flyingPieceHold`), gush y sonido de desgarro al soltarse.

**F. Sonido de gore [LEÍDO y probado]**: `platform/audio/gore_synth.c` es C puro y compila solo (necesita `synth_kit.h` e `impact_synth.h`). Con un `main` de 20 líneas y stubs para los otros sintetizadores generé **27 WAV** (9 tipos × 3 semillas) a 11025 Hz: `gore-burst, slap, tear, crack, blowup, thud, squelch, stretch, snap` (el generador y su salida están en `/mnt/user-data/outputs/gore_sonidos/`). Algunos picos pasan de 1,0 (DERP los pasa por un `tanh` al pasar a 8 bits); el generador los recorta. **Esto resuelve el sonido sin tocar nada del motor**: son archivos para el pk3 y `SNDINFO`.

**G. Licencia [LEÍDO]**: DERP es GPL-3.0 con el término 7(b) de `NOTICE.txt`: las obras derivadas que contengan sus aportaciones originales deben conservar el texto `DERP, the DOOM Engine Remaster Project — https://github.com/robongrui/derp`. En general, lo que produce un programa (WAV, PNG) no queda cubierto por la licencia del programa, pero el código traducido (ZScript, scripts) sí es obra derivada. No es asesoría legal: conviene confirmarlo antes de publicar. Excepciones del repo: las voces (`derp-cries.wad`, `derp-voices.wad`) tienen licencia propia y no se tocan; la patada y los arrodillados son arte de IA bajo GPL-3. **Decisión que queda:** añadir DERP a `CREDITOS.txt` del mod con ese texto exacto.

### 14.4 Lo que NO se puede portar (necesita el relieve 3D / el renderizador de DERP)
- **El ragdoll** (cuerpo 3D levantado del sprite, física Verlet, redibujado como sprite): fuera del plan.
- **Agujeros de bala que siguen al sprite vivo** (`wounds.cpp`, ~10 por monstruo, seguimiento por parches 5×5): hace falta modificar la textura de un actor en el motor. Solo con fork (vía C de 12.5).
- **Mordidas en forma** (`gore_blow.cpp`) y **muñones desgarrados con hueso** (`stump_rim.cpp`): dependen del mapa de huesos por texel (`bone_map.cpp`) y del relieve. Se aproximan con el corte recto irregular de `cutMask` y la tabla de tripas.
- **Cabeza voladora con sus texels reales**: en DERP sale del relieve (`headLost` por cara). Para nosotros hay que sacarla del sprite con una fila de cuello. **Dato disponible:** `skeletons_stock.h` trae, hecho a mano, el cuello, la cabeza, los hombros, los codos y las manos de **los cuadros de vida** de POSS, SPOS, CPOS, TROO, SSWV, BOSS/BOS2, SKEL, CYBR, FATT y VILE (verificado en POSS: los 35 lumps de A–G con sus rotaciones; en los demás solo el recuento por prefijo). **Dato que NO existe:** el cuello en los cuadros de muerte tumbados (H–L), porque DERP los hace con ragdoll. Habría que marcarlos a mano (5 cuadros × 3 monstruos), como ya hizo DERP con las manos en `gore_cuts_stock.h`.

### 14.5 Consecuencia para las vías (reemplaza la recomendación de 12.5)
- **Vía A (Python fuera del juego) pasa a ser la traducción directa de lo que hace DERP.** `cutMask` es una función pura imagen→imagen; con la tabla de rectángulos ya hecha y la regla de la cara del corte, generar piernas y torso de POSS/SPOS/CPOS/TROO/SSWV/BOSS H–L es un script corto. Salida: PNG con transparencia real, offsets calculados, `TEXTURES`/`SPRITES`/estados en ZScript.
- **Vía B (canvas)**: la prueba del usuario funcionó (dibujo desde `ui`, texturas en actores con `picnum`, corte por columna, redibujo) **pero `Clear(Color(0,0,0,0))` deja fondo negro opaco.** Sin transparencia no sirve para sprites recortados. Queda como idea para trozos dinámicos (reventón) solo si se resuelve la transparencia (no investigado).
- **Quedan por decidir al implementar** (ya no son bloqueos): (1) arte derivado del WAD en el pk3 (afecta solo a la vía A; la alternativa es que el script corra en la PC de quien juega); (2) marcas de cuello de H–L (hacerlas a mano); (3) la súper escopeta (`gibD`, ya decidido que sí).
- **Siguiente paso concreto:** script `gore_cortes.py` que lea `doom2.wad`, aplique `cutMask` a los cuadros de muerte con la tabla de rectángulos y la textura de tripas (último `xdeath`), y escriba un pk3 de prueba con piernas y torso de POSS H–L para ver cómo salen. Necesita `doom2.wad` en la PC del usuario (o subirlo a la sesión).

### 14.6 Lista de lo que sigue sin leer (para no suponer)
Física del ragdoll y laboratorios de Python (14.1); `ragdoll_gore.cpp` l. 1–100 solo de sesiones anteriores; `mod`: `ZoneHit` de sargento y chaingunner, `companero_punteria.zs`, `armas_escopeta.zs` completo, `DropWeapon`, sangre y salpicaduras del mod (sin cambios desde 10.4). UZDoom: `ui` vs `play` de `Canvas` en detalle, `A_SpawnItemEx` y compañía, y cómo dejar una canvas transparente.


---

## 15. v7: decisión de fork (20 dic 2026)

**Decisión del usuario [DEL USUARIO]:** lo más fiel posible a DERP; sí agujeros de bala en monstruos vivos. Esto activa la vía C (12.5) y la etapa 6. La vía A (gore_cortes.py) se conserva: sus PNG sirven para el corte por la mitad mientras el motor aprende a recortar en vivo.

**gore_cortes.py [PROBADO fuera del motor]:** corrido contra DOOM2.WAD, salió sin errores y la hoja de contacto muestra el corte a ~60 % de la altura con borde irregular, cara de tripas y manos que cuelgan en el torso. UZDoom 5.0.3 clonado por la IA en el mismo commit (7910df7).

**Lo leído hoy de UZDoom [LEÍDO]:** `hw_sprites.cpp` l. 97-352 (`HWSprite::DrawSprite`) y l. 975-1035 (elección de textura). Hallazgos:
1. El sprite se dibuja con `state.SetMaterial(texture, UF_Sprite, ..., translation, OverrideShader)` (l. 228). `texture` se fija en `Process` (l. 797 en adelante). Es el punto donde se puede sustituir la textura de un actor por otra con agujeros.
2. Un `OverrideShader` existe, pero solo se usa para fuzz (l. 1301-1313); no recibe datos por actor.

**Diseño provisto [INFERIDO]:** guardar por actor hasta 10 heridas (como DERP) y, al dibujar, usar una copia enmascarada de la textura del cuadro actual, en caché por (textura, versión de heridas). El seguimiento entre cuadros se porta de `wound_attachment.h` (`map`/`mapNear`, puro píxeles). La misma pieza sirve después para recortar por altura (cuerpo sin cabeza, corte por la mitad) sin PNG derivados.

**Falta leer antes de escribir código [NO LEÍDO]:** `HWSprite::Process` completo (l. 797-1469); cómo crear una `FGameTexture` desde un buffer de píxeles en tiempo de ejecución y cómo se sube a la GPU (`FImageSource`, `FImageTexture`, `FMaterial`); dónde vive el estado por actor (`AActor` en `actor.h`) y cómo se guarda en partidas; cómo exponer a ZScript (`DEFINE_ACTION_FUNCTION`); `wounds.cpp` l. 260-786 y `wound_attachment.h` completos para el seguimiento.

**Siguiente paso:** sesión de lectura del motor para crear texturas en ejecución y el estado por actor; luego una rama `rs-gore` desde `5.0.3` con el primer parche: un agujero de bala fijo en un actor, visible.

### 15.1 Lectura del motor, sesión 1 (UZDoom 5.0.3, commit 7910df7) [LEÍDO]

- **Punto de inyección:** `HWSprite::Process`, `hw_sprites.cpp` l. 1069: `texture = tex;`, donde `tex = TexMan.GetGameTexture(patch, false)` (l. 1039). Ahí se puede sustituir por una textura con agujeros. Justo antes (l. 1041-1067) se toman de `tex` los datos de posicionamiento del sprite (`GetSpritePositioning`), así que la textura sustituta debe copiar offsets, escala y tamaño de la original. `DrawSprite` l. 228 la usa tal cual en `state.SetMaterial(texture, ...)`.
- **Cómo crear una textura en ejecución:** `FImageSource` NO sirve (se aloja en un arena que se libera en bloque y no admite datos destruibles, `image.h` l. 82-110). Sí sirve derivar de `FTexture` y sobrescribir `GetBgraBitmap(const PalEntry*, int* trans)`: lo hacen `FBurnTexture` (`common/2d/wipe.cpp`) y `AnimTexture` (`animtexture.cpp` l. 196, que además se envuelve en un `FGameTexture`). El `FGameTexture` se crea con `new FGameTexture(tex, nombre)` (`gametexture.cpp` l. 46); `Setup` copia los offsets de la imagen base y tamaño. Para el sprite hay que copiar a mano offsets y escala.
- **Limpieza:** `AnimTextures::Clean` llama `CleanHardwareData(true)` antes de soltar la textura; habrá que hacer lo mismo al cambiar las heridas, para no dejar texturas en GPU.
- **Estado por actor:** `AActor` en `playsim/actor.h`; campos de ejemplo: `picnum` (l. 1161), expuesto a ZScript con `DEFINE_FIELD(AActor, picnum)` (`vmthunks_actors.cpp` l. 1976) y serializado con `A("picnum", picnum)` (`p_mobj.cpp` l. 224). Eso es lo que hay que imitar para las heridas (las heridas se guardan en partidas; el caché de texturas, no).

**Diseño del primer parche [INFERIDO]:**
1. `AActor`: lista de hasta 10 heridas (columna, fila en el cuadro, radio) y un número de versión; serializada.
2. Clase `FWoundedTexture : FTexture`: guarda un puntero a la `FGameTexture` base y la lista de heridas; `GetBgraBitmap` copia el bitmap base y borra los texels de las heridas (transparente) con un borde oscurecido.
3. `HWSprite::Process`: si el actor tiene heridas, pedir su textura enmascarada a un caché (clave: textura base + versión de heridas) y poner `texture` a ella; si no, el camino de siempre.
4. ZScript: `A_AddWound(double x, double y, double z)` convierte el punto del impacto a columna y fila del cuadro visible. Primera prueba: un agujero fijo en el centro.

**Todavía [NO LEÍDO] y necesario:** l. 797-975 de `Process` (cómo se elige el cuadro antes de `patch`); `FGameTexture::CleanHardwareData` y su uso seguro en pleno dibujo; cómo `FMaterial` guarda su textura por `FGameTexture` (para no pasar con un puntero que ya no existe); `FTexture::bTranslucent`/`bMasked` para el borde. El seguimiento entre cuadros (`mapNear`) no se necesita en el primer parche.

### 15.2 Primer parche del fork (rama `rs-gore`, 20 dic 2026)

Entregado: `rs_gore_0001_heridas.patch` (9 archivos, +188 líneas) y `rs_prueba_heridas.pk3`. **Comprobado solo con `g++ -fsyntax-only` (Linux, con atajos para stricmp y __forceinline) en los 5 .cpp tocados; NO compilado con MSVC ni ejecutado.**
Qué hace: `AActor` lleva hasta 10 heridas empaquetadas (u, v, radio) serializadas en partidas; `HWSprite::Process` (`hw_sprites.cpp`, tras `texture = tex;`) sustituye la textura por una copia con agujeros y borde oscuro (`hw_wounds.cpp`, caché de 192 por (textura base, heridas), expulsión tras 500 ms sin uso); ZScript: `Actor.AddWound(u, v, radio)` y `ClearWounds()`.
Limitaciones conocidas del primer parche: la herida está en coordenadas del dibujo (0..1), no sigue la pose entre cuadros (falta `mapNear`); no se refleja si el sprite está espejado; cada textura nueva pierde ~100 bytes en la arena de imágenes (`spi`); u/v del pk3 de prueba son aproximados.

### 15.3 Segundo parche: `rs_gore_0002_pose_impactos.patch` (20 dic 2026)

El 0001 compiló y funcionó en la PC del usuario (`netevent herida`). El 0002 va encima.

**Comprobado:** `git am` de 0001 y 0002 sobre 5.0.3 limpio; compilan con g++ (Linux) `hw_wounds.cpp`, `hw_sprites.cpp`, `p_mobj.cpp`, `p_map.cpp`, `vmthunks_actors.cpp`, `texturemanager.cpp`. **Sin enlazar, sin compilar con MSVC, sin probar en el motor.**

**Qué hace:**
- Cada herida guarda texel (cuartos de texel), dibujo de origen, ángulo de vista y si estaba espejado.
- En otro cuadro de la misma vista se busca por parches 5×5 (port de `doom_wounds::map`, con color real en vez de índice de paleta). En otra vista se conserva la altura y se acorta la distancia al centro; de la cara opuesta no se ve.
- `rs_gore_hitscan` (activada por defecto): todo disparo hitscan deja herida, antes de aplicar el daño.
- ZScript: `bool AddHitWound(vector3 hitpos, vector3 dir, int damage, Actor shooter = null)`, para `RealBullet`.
- Pintado: hueco irregular, borde oscuro, mancha y un goteo corto. Es una versión simplificada; el pintado de DERP (capas, hueso, tripas) no está portado.
- Impactos cercanos se unen en un hueco mayor (máx. 4,5 texels). Máximo 10 por actor.

**Limitaciones:** no se corrige el ajuste vertical `gl_spriteclip` (la herida puede quedar unos píxeles corrida en monstruos cuyo sprite baja del suelo); `mapNear` no se usa (necesita esqueletos); los cuadros de muerte se emparejan con la misma heurística y pueden fallar.

**Pendiente:** llamar `AddHitWound` desde `RealBullet.BulletHitActor` (hace falta el pk3 vigente). Ojo: un pk3 que la llame **no cargará en UZDoom sin parchear**.

### 15.4 Prueba del 0002 y parche 0003 (20 dic 2026)

**[DEL USUARIO]** El 0002 compiló con MSVC. En el juego: el agujero sale donde se apunta, se queda en la misma parte del cuerpo, sin tirones. **Fallo:** en el cadáver los agujeros desaparecían al rodearlo.

**Causa:** el 0002 ocultaba las heridas según el ángulo también en cuadros sin rotaciones.

**`rs_gore_0003_cadaveres.patch`:** en cuadros de un solo dibujo, las heridas no dependen de la vista. Las de frente se buscan por parches; las de costado o espalda se colocan en proporción a la silueta. `hw_wounds.cpp` compila con g++; **sin probar en el motor.** La posición en el cadáver es aproximada. Disparar a un cadáver todavía no crea heridas.

### 15.5 Parche 0004: dibujo de los agujeros (20 dic 2026)

**[DEL USUARIO]** 0003 compilado; los agujeros se ven en el cadáver. Pide portar en orden: dibujo, esqueleto (`mapNear`), cambio de vista, cuerpo 3D, ragdoll, disparos al cadáver. RS Completo usa los sprites de Doom.

**`rs_gore_0004_dibujo.patch`:** porta `woundMark` y `addWound` de DERP para dibujos sin esqueleto (marcas, rampa de sangre, unión de perdigones, desgarro con 4 o más, radio máx. 3, 10 heridas). Aplica sobre 0001–0003; `g++ -fsyntax-only` sin errores; **sin enlazar, sin MSVC, sin probar en el motor.**

**Falta del dibujo:** interior bajo la piel (huesos, costillas, cerebro, tripas; va con esqueletos), grasa del mancubus, carne del cacodemon, hueso y metal del revenant, quemaduras.

### 15.6 Parche 0005: esqueletos y huesos (20 dic 2026)

**[DEL USUARIO]** El 0004 compiló y se ve. Los agujeros sin esqueleto atraviesan (igual que DERP); pidió los huesos.

**`rs_gore_0005_huesos.patch`:** `hw_skeleton.cpp/.h` y `hw_skeletons_stock.h` (tabla a mano de DERP sin cambios), dueños de texel, radios, mapa de huesos, tripas, `boneOf`/`bonePoint`/`mapNear`, capas por herida (`WoundDepth`, guardado en partidas) y el interior de `woundHoles`. cvars: `rs_gore_bones` (1), `rs_gore_debug` (0, escribe qué dibujos tienen esqueleto).

**Comprobado:** `git am` sobre 0001–0004 y `g++ -fsyntax-only` en los .cpp tocados. **Sin enlazar, sin MSVC, sin probar en el motor. La coincidencia del hash de la tabla con doom2.wad no se ha comprobado.**

**Diferencias con DERP:** no se porta el ajustador automático (solo la tabla a mano); los radios se miden con las articulaciones a mano del cuadro de dolor de frente, no con el rig del ragdoll; todos los huesos se dan por presentes. Falta: grasa (mancubus), cacodemon, material del revenant, quemaduras, cadáveres.

### 15.7 Parche 0006: sin trozos flotantes (20 dic 2026)

**[DEL USUARIO]** 0005 en el juego: se ven huesos, pero un Hell Knight quedó con el antebrazo suelto.

**`rs_gore_0006_puente.patch`** (`hw_bridge.h`): si los agujeros separan un trozo, se devuelve un puente de 2 texels (hueso y carne) por el camino más corto del dibujo original; las migas de menos de 6 texels se borran; lo que ya venía separado en el dibujo no se toca. **No es algo de DERP**: es una protección hasta portar el desmembramiento. La función se probó con casos sintéticos; en el motor, sin probar.

### 15.8 Parche 0007: puntas y hueso (20 dic 2026)

**[DEL USUARIO]** 0006 compilado. Prefiere que las puntas sueltas (dedos) desaparezcan y que lo grande quede unido por hueso, no por un hilo de carne.

**`rs_gore_0007_puntas.patch`:** un trozo suelto se borra si todo él está en el último 30 % de un antebrazo o espinilla y pesa menos del 15 % de la pieza (sin esqueleto: menos del 4 %). El resto se une con 2 texels de hueso manchado. Umbrales elegidos a ojo. Función probada con casos sintéticos y sintaxis con g++; sin MSVC ni motor. No es de DERP.

### 15.9 Parche 0008: tiros a cadáveres y vista trasera (20 dic 2026)

**`rs_gore_0008_cadaveres_tiros.patch`:** los hitscans marcan el primer cadáver cuyo dibujo cruzan (con sangre; la bala sigue); hay que apuntar abajo. Sin esqueleto, la herida se oculta solo de costado (`|facing|<0,4`, como DERP). Sintaxis con g++; sin MSVC ni motor. **El resultado de 0007 en el juego no se ha visto todavía.**

**Pendiente:** mutilación de cadáveres (`goreCorpseHit`) y al morir (`gore.cpp`), cuerpo 3D y ragdoll.

### 15.10 Parche 0009: el cuerpo revienta (20 dic 2026)

**[DEL USUARIO]** 0007 y 0008 compilados. Orden aceptado: primero el reventón, después cabeza y brazos.

Port de `body_burst.cpp` y `burstCut`: el dibujo de dolor se corta en 6–28 trozos; actor `RSGoreChunk` (ZScript en `debris.zs`). También revientan cadáveres por explosión o por disparos hitscan (10 por disparo, umbral vida limitada a 30–80). cvar `rs_gore_burst` (0 no, 1 golpe ≥ max(vida/2, 80), 2 toda muerte). Sin rebote ni pegado a paredes; sonido de gib de Doom; los trozos se pierden al cargar partida.

### 15.11 Parches 0010 y 0011: corte por la mitad (20 dic 2026)

Port de `cutMask`: las piernas usan los cuadros de muerte propios, con la cara del corte; el torso vuela en una pieza (no es ragdoll). Altura fija 55 %. cvar `rs_gore_cut` (0, 1 regla: vida 300–1999, ≥4 perdigones en la cintura y daño ≥200; 2 toda muerte). El 0011 quita las manos, garras y ametralladora que cuelgan con la tabla `gore_cuts_stock.h` (por nombre y tamaño; el hash no se comprueba).

### 15.12 Parche 0012: cabezas (20 dic 2026)

El usuario subió `DOOM2.WAD`. Cabezas marcadas a mano (`hw_goreheads.h`) en POSSH–J, SPOSH–J y TROOI–M; en POSS/SPOS K y L no hay cabeza visible. cvar `rs_gore_head` (0; 1: ≥4 perdigones al cuello = cortada entera, ≥2 a la cabeza = reventada, con los mínimos de daño de DERP; 2 toda muerte). Sin chorro del cuello.

### 15.13 Compilación (20 dic 2026)

**[DEL USUARIO]** 0009–0012 aplicados en `rs-gore` y compilados (`uzdoom.exe` sin errores). Falta abrir el juego: el ZScript de `RSGoreChunk` no se ha comprobado y nada de 0009–0012 se ha visto.

---

## 16. Estado y pendientes (manda sobre lo anterior)

### Hecho
| Qué | Parches | Visto en el juego |
|---|---|---|
| Agujeros que siguen la pose, huesos, cadáveres | 0001–0006 | Sí (**[DEL USUARIO]**) |
| Puntas sueltas; tiros a cadáveres y vista trasera | 0007–0008 | No confirmado |
| Reventón, corte por la mitad, cabezas | 0009–0012 | No |

### Falta, en orden sugerido
1. **Probar 0007–0012** y corregir: `rs_gore_head 2`, `rs_gore_cut 2`, `rs_gore_burst 2`, luego todos en 1.
2. **Brazos arrancados** (marcar a mano en los cuadros de muerte; arma que cae). Después **piernas**.
3. **Conectar RS Completo** (necesita el pk3 vigente): `AddHitWound` desde `RealBullet`; que sus balas cuenten para cabeza, cintura y cadáveres; súper escopeta (`gibD = 0.0`); convivencia con `rs_desmembrar`. Un pk3 que llame `AddHitWound` no carga en UZDoom sin parchear.
4. **Sangre:** chorro y pulso del muñón y del cuello (14.3.C).
5. **Piezas como en DERP:** rebote, pegado a paredes, giro, tope (14.3.D).
6. **Sonidos de DERP** (27 WAV generados, 14.3.F).
7. **Reglas que faltan:** miembros por explosión, mutilación de cadáveres (cabeza, brazo, mordiscos al torso), autoapuntado en el corte.
8. **Más monstruos:** cabezas de chaingunner, SS, Baron, Hell Knight y otros; grasa del mancubus, carne del cacodemon, revenant, quemaduras.
9. **Cuerpo 3D y ragdoll:** lo más grande. Antes se había dejado fuera (14.4); el usuario lo incluyó en su lista. Sin empezar ni estudiar a fondo.
10. **Cierre:** opciones en menú, guardado de partidas, DERP en `CREDITOS.txt` con el texto de 14.3.G, publicar el código fuente del fork (GPL) si se distribuye.

### Para retomar en otra sesión
Adjuntar este archivo y `git format-patch 7910df7..HEAD --stdout > rs_gore_todo.patch`. Para tocar dibujos, también `DOOM2.WAD`; para conectar el mod, su pk3.

