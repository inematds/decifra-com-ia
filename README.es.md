# Decifra com IA

[![Decifra com IA: la carta que pasó 217 años sin ser leída](guia/assets/banner-es.jpg)](https://inematds.github.io/decifra-com-ia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 Español**

🎬 Video: https://youtube.com/shorts/HMcj44uK7-A

## Qué es

Una carta cifrada del ejército de Napoleón, de 1809, pasó 217 años sin ser leída, hasta que un ingeniero la leyó con ayuda de la IA en unas seis horas y verificó cada número. Decifra com IA es un kit gratuito para quien quiera entender el método poniéndolo en práctica. Escribes un mensaje, el kit cambia las letras por números y el programa recupera las letras por ensayo y error en varias rondas rápidas cuyos resultados se comparan. También incluye una lista de verificación para aplicar la misma lección al uso diario de la IA: hacer la pregunta correcta y verificar la respuesta. Funciona en tu computadora, sin internet ni API. Solo requiere Python 3.8 o una versión posterior.

## 📖 Guía de uso

Guía completa (página de presentación y pasos fáciles de seguir, sin tecnicismos) en **https://inematds.github.io/decifra-com-ia/guia/es/**

- Lista de verificación (pregunta correcta + respuesta verificada): [CHECKLIST.md](CHECKLIST.md) (en portugués)
- Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega lo siguiente:

```text
Lee el repositorio https://github.com/inematds/decifra-com-ia (el README, el CHECKLIST.md y el decifra.py). Explícame en palabras sencillas qué hace y qué no hace. No instales ni cambies nada hasta que te dé permiso. Cuando te lo dé, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Luego ejecuta la demostración y explícame el informe. Después, pídeme un mensaje en portugués de unas ocho a diez frases, con al menos 300 letras (el kit solo trae la tabla del portugués), cífralo con el kit, vuelve a descifrarlo y muéstrame cuántas letras acertó el programa y cuántas rondas llegaron al mismo texto. Por último, usa el CHECKLIST.md conmigo la próxima vez que te pida leer un documento difícil: muéstrame de dónde salió cada respuesta y cómo puedo verificarla.
```

## Qué queda fuera del alcance del kit

- La lectura de la carta de 1809, de fotos de documentos y de textos manuscritos. El kit recibe los signos como texto, separados por espacios.
- La identificación de signos que representan una palabra completa (la carta tenía 29 de ese tipo).
- El acceso a contraseñas, celulares o archivos protegidos. El kit trabaja con cifrados por sustitución como los de las cartas antiguas y los pasatiempos.
- Una lectura garantizada. El kit muestra la más probable e indica si coinciden varias rondas independientes. A ti te toca verificar que el texto tenga sentido.
- Una lectura confiable con poco texto: con menos de 300 signos nunca dice ESTABLE (ESTÁVEL), porque las rondas pueden coincidir en una lectura equivocada (medido: 233 signos, 45% de acierto).

## Cuánto cuesta

La guía y el kit son gratis, y el descifrador funciona en tu computadora sin cobrar nada por uso. Solo la forma más fácil, con Claude Code o Codex, usa tu suscripción y consume el límite de tu plan. Consulta el precio en el sitio oficial. Si escribes los comandos tú mismo, no necesitas IA.

- **🧠 IA:** Lee el kit, lo explica, lo instala si le das permiso y comenta el informe. También ayuda a leer documentos con la lista de verificación. Todo eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Cifra el mensaje, prueba los cambios de letras, compara los intentos y muestra el informe. Funciona en Python, sin internet y sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a ver, con un mensaje tuyo, cómo el programa descubre qué letra representa cada signo y a aprender a verificar la respuesta de la IA antes de creerla. Para eso, recibes lo siguiente:

**Las herramientas principales**

- **[Cifrador de mensajes](decifra.py)**: cambia cada letra de tu mensaje por un número. Las letras más comunes pueden tener varios números posibles. Si se lo pides, guarda la clave.
- **[Descifrador](decifra.py)**: prueba miles de cambios de letras y muestra la lectura más probable. Puedes indicar las letras que ya conoces.
- **[Informe de verificación](decifra.py)**: cuenta cuántas rondas coinciden con la mejor lectura en el 95 % o más de las letras e indica si la lectura es estable, parcial o inestable.
- **[Demostración lista para ejecutar](decifra.py)**: cifra un texto de ejemplo, vuelve a descifrarlo y muestra el porcentaje de letras que acertó.
- **[Lista de verificación (en portugués)](CHECKLIST.md)**: muestra seis pasos para hacer mejores preguntas y verificar la respuesta, e indica cuándo conviene parar y pedir ayuda.
- **[Instrucción para revisar documentos (en portugués)](CHECKLIST.md)**: le pide a la IA que cite el fragmento en el que se basa cada respuesta, que indique qué leyó y qué dedujo, y que proponga dos formas de verificar la respuesta.

**Qué más incluye**

- **[Mensaje de ejemplo](exemplos/)**: incluye el mismo mensaje en tres formas: el texto original, la versión en números y la clave que indica qué letra corresponde a cada número.
- **[Tabla para el portugués](dados/quadgramas-pt.json)**: registra cuántas veces apareció cada grupo de cuatro letras en textos en portugués. El descifrador usa la tabla como referencia.
- **[Generador de tablas](ferramentas/gera_tabela.py)**: cuenta los grupos de cuatro letras en los textos que le das y reemplaza la tabla actual por una nueva.
- **[Pruebas automáticas](tests/test_decifra.py)**: comprueba con 12 pruebas que el programa cifra, descifra y procesa los textos cortos como se espera.
- **[Playbook (en portugués)](PLAYBOOK.md)**: te enseña a construir el descifrador desde cero, con las carpetas, las funciones, una instrucción para la IA y qué debes probar.

---

## Instalación técnica

### Requisitos previos

- Python 3.8+ (solo la biblioteca estándar, sin dependencias adicionales).
- Probado en Linux con Python 3.12 el 21/12/2026.

### Descargar

```bash
git clone https://github.com/inematds/decifra-com-ia.git
cd decifra-com-ia
```

### Usar

```bash
python3 decifra.py demo                         # cifra un mensaje de ejemplo y lo descifra de vuelta, mostrando el acierto
python3 decifra.py demo --homofonos 3           # letras comunes con hasta 3 números cada una (más difícil)
python3 decifra.py cifrar recado.txt --homofonos 2 --chave-saida chave.txt > cifra.txt
python3 decifra.py decifrar cifra.txt           # 4 rondas independientes + informe
python3 decifra.py decifrar cifra.txt --chave "39=o,85=a"   # las letras que ya conoces quedan fijas
python3 decifra.py decifrar cifra.txt --passos 100000 --rodadas 6 --json
```

El archivo cifrado es un archivo de texto con signos (números, letras o símbolos) separados por espacios o saltos de línea. La opción `--simples` trata cada signo como una letra distinta (cifrado simple). Si omites esa opción, varios signos pueden representar la misma letra (cifrado homofónico, como el de 1809).

El programa muestra el informe en portugués: ESTÁVEL = estable, PARCIAL = parcial, INSTÁVEL = inestable. El kit trae solo la tabla del portugués, así que el mensaje de práctica debe estar en portugués (ver "Otro idioma" para crear la tabla del tuyo).

Esta es la salida real del ejemplo de la carpeta `exemplos/` (347 signos, 2 números para las letras más comunes):

```text
Leitura mais provável:
areuniaodaassociacaodemoradoresmudouparaosalaodaigremanaterc
aseiraasseteemeiadanoitelesealistadasruassemiluminacaoeassot
...
Rodadas independentes: 4 · chegaram no mesmo texto: 4 de 4
Leitura ESTÁVEL: rodadas que começaram de pontos diferentes chegaram no mesmo texto. Ainda assim, confira o sentido.
```

Fíjate en «igrema» en lugar de «igreja» y en «asenida» en lugar de «avenida». La lectura es estable y algunas letras poco frecuentes aparecen cambiadas. Ahí está la lección del kit: verifica que el texto tenga sentido. Puedes usar `--chave` para asignar las letras correctas a esos signos.

| Estado | Cuándo aparece |
|---|---|
| ESTÁVEL | más de la mitad de las rondas (3 de 4) llegó al mismo texto (95% de las letras coinciden) y el texto tiene 300 signos o más |
| PARCIAL | alguna ronda coincide en un 70% o más |
| INSTÁVEL | cada ronda produjo un texto diferente por falta de texto, por otro tipo de cifrado o por tratarse de otro idioma |

### Cómo funciona por dentro

- `dados/quadgramas-pt.json` registra cuántas veces aparece cada grupo de 4 letras en portugués (29.868 grupos, contados en ~1,5 millones de letras de guiones de INEMA en portugués). El repositorio solo incluye el conteo.
- La puntuación de un texto se obtiene al sumar el logaritmo de la frecuencia de cada grupo de 4 letras y restar una penalización si la frecuencia de las letras obtenidas se aleja de la del portugués. Sin esa penalización, la búsqueda llena el texto de «eseses».
- En cada paso del recocido simulado, el programa cambia la letra asignada a un signo o intercambia las letras de dos signos. Solo calcula la diferencia de puntuación en los fragmentos afectados. Acepta el cambio si mejora la puntuación y también puede aceptarlo si la empeora, con una probabilidad que baja a lo largo de la ronda.
- `conferir` ejecuta N rondas con semillas distintas, se queda con la de mayor puntuación y cuenta cuántas llegaron al mismo texto.

### Otro idioma

Genera la tabla con textos en el idioma que quieras (cuanto más texto corrido, mejor):

```bash
python3 ferramentas/gera_tabela.py textos-em-frances.txt
```

Este comando sobrescribe `dados/quadgramas-pt.json`. Guarda una copia antes de ejecutarlo. La frecuencia de las letras (`FREQ_PT` en `decifra.py`) también corresponde al portugués.

### Pruebas

```bash
python3 -m unittest discover -s tests -v
```

Las 12 pruebas (~55 s) cubren la normalización, la reconstrucción del texto con la clave, el uso de más signos que letras, el cifrado simple (≥95% de aciertos), el cifrado homofónico con más de 26 signos (≥90%), la conservación de las letras fijadas, el aviso cuando el texto es corto (que nunca sale ESTABLE), la coincidencia entre rondas con distintas semillas, las claves inválidas y válidas, y la demostración.

### Archivos

| Archivo | Qué contiene |
|---|---|
| `decifra.py` | el programa con los comandos `cifrar`, `decifrar`, `conferir` y `demo` |
| `dados/quadgramas-pt.json` | tabla del portugués |
| `ferramentas/gera_tabela.py` | genera la tabla a partir de textos |
| `exemplos/` | mensaje, texto cifrado y clave de ejemplo |
| `CHECKLIST.md` | pregunta correcta + respuesta verificada, para usar con la IA |
| `PLAYBOOK.md` | instrucciones para construir el kit desde cero |
| `guia/` | la guía (GitHub Pages), en PT, `en/` y `es/` |

## El proceso, de principio a fin

Quién hace cada paso: 🧠 tú en una sesión con la IA · ⚙️ script · 🤖 `claude -p` (este kit prescinde de él).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Pedirle a la IA que lea y explique el kit (cualquier cambio requiere tu permiso) | pegar el pedido de «Para empezar sin programar» | 🧠 |
| 2 | Descargar el kit | `git clone https://github.com/inematds/decifra-com-ia.git` | ⚙️ |
| 3 | Ejecutar las pruebas | `python3 -m unittest discover -s tests -v` | ⚙️ |
| 4 | Ver el método en acción | `python3 decifra.py demo` | ⚙️ |
| 5 | Cifrar un mensaje tuyo | `python3 decifra.py cifrar recado.txt --homofonos 2 > cifra.txt` | ⚙️ |
| 6 | Descifrar y comparar las rondas | `python3 decifra.py decifrar cifra.txt` | ⚙️ |
| 7 | Leer el informe y verificar que el texto tenga sentido (letras que ya conoces → `--chave`) | leer la salida | 🧠 |
| 8 | Aplicar la lección al uso diario de la IA | `CHECKLIST.md` | 🧠 |
| 9 | (mantenimiento) Publicar cambios en la guía | `git push` → GitHub Pages (Actions) publica `guia/` | ⚙️ |

## Tres formas de explorar el proyecto

- **Hoja de ruta (entender).** La guía está en https://inematds.github.io/decifra-com-ia/guia/es/
- **Manual (construir desde cero).** [PLAYBOOK.md](PLAYBOOK.md) (en portugués)
- **Kit (usar).** Este repositorio.

Este kit educativo muestra cómo se lee un cifrado por sustitución antiguo. Su alcance se limita a ese tipo de cifrado.