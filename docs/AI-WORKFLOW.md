# Cómo configuramos el trabajo con IA en AmigoSmart

Acompaña al primer episodio de [Frontend IA con Tere](https://youtube.com/@FrontendIAconTere). Cuenta qué montamos, en qué orden, por qué, y qué salió mal. La referencia técnica está
en [SWARM.md](SWARM.md), en inglés.

**La idea en una frase:** en vez de pedirle código a un chat, montamos un equipo de agentes con roles, reglas
escritas y puntos donde decide una persona.

**Dónde estamos:** todavía no hay app. Todo esto es la preparación, antes de la primera línea de código. No
podemos decir que "funciona" para construir hasta que lo usemos en la primera función.

## Las piezas

| Pieza | Qué hace | Dónde vive |
| --- | --- | --- |
| **Producto** | Para quién es, qué hace, qué falta decidir | [PRODUCT.md](PRODUCT.md) |
| **Arquitectura y seguridad** | Cómo se arma y qué no se puede romper | [ARCHITECTURE.md](../ARCHITECTURE.md), [SECURITY.md](SECURITY.md) |
| **ADRs** | Una decisión técnica por archivo, con su porqué. Hay 17: 16 de la preparación y la 0009, que se decide en el video | [docs/adr/](adr/README.md) y `apps/*/docs/adr/` |
| **Agentes** | Siete roles, cada uno con su modelo y sus límites | `.claude/agents/` |
| **Skills** | Cómo hacemos cada tipo de trabajo. Hay 13 | `.claude/skills/` |
| **Comandos** | `/orchestrate` para el proyecto, `/swarm` para una tarea. Para cerrar una rama se usa un skill, `/wrap-up-branch` | `.claude/commands/` |
| **Guardia** | Un hook que bloquea lo que un rol no debe hacer | `.claude/hooks/agent-guard.py` |
| **Diseño** | Colores, letras y componentes | [ux/DESIGN.md](ux/DESIGN.md) |

La diferencia que más ayuda a explicarlo: **el ADR dice qué decidimos, el skill dice cómo se hace y el agente
es quien lo hace.**

## El equipo

| Agente | Se encarga de | Modelo |
| --- | --- | --- |
| Orchestrator | Las fases, el roadmap y a quién le toca | Opus |
| Product manager | Qué es la función y cuándo está terminada | Opus |
| Product designer | Pantallas, estados y textos | Opus |
| Architect | El plan técnico y los ADRs | Opus |
| Developer | El código y sus pruebas | Opus 5.6 |
| QA engineer | Comprobar que funciona. No arregla nada | Sonnet |
| DevOps engineer | CI, entregas y dependencias | Sonnet |

El criterio: Opus donde un error sale caro, Sonnet donde hay una lista que seguir.

Diagramas para mostrar en pantalla, se abren en excalidraw.com:

- [Responsabilidades](swarm-responsibilities.excalidraw): qué hace cada agente, su modelo y todos sus skills. El
  asterisco marca los que siempre están cargados.
- [Flujo](swarm-flow.excalidraw): una función de principio a fin, con los skills de cada paso. Producto sale dos veces,
  con skills distintos: uno la define y otro la valida.

## Paso a paso

### 1. El equipo de agentes

Partimos de un swarm que ya existía y le quitamos todo lo que era de otro proyecto. Después cambiamos dos
cosas: Producto es quien define la función, y se sumó un orquestador para llevar el proyecto completo.

**Por qué:** quien construye no debería ser quien aprueba. QA y Producto revisan sin haber escrito el código.

### 2. Modelos de varios proveedores

Una segunda revisión de código corre en un modelo de OpenAI, y la validación de producto está asignada a Gemini.
Solo revisan, no construyen.

**Por qué:** dos modelos distintos tienen menos probabilidad de fallar en lo mismo. Es una prueba: cada
reporte dirá quién encontró qué, para ver si vale lo que cuesta.

### 3. Arquitectura, seguridad y ADRs

Antes de escribir los ADRs definimos el stack: dos apps en Angular, una API en Python con FastAPI, y Supabase
detrás de la API. Luego, los ADRs: cinco para todo el proyecto y once repartidos entre las tres apps.

**Por qué:** si la decisión no está escrita, cada agente inventa la suya. Los nuestros tienen orden de parar y
preguntar cuando falta una.

### 4. Los skills

Diez son propios: Angular, FastAPI, Supabase, casos de reservas, textos, documento de función, ADRs, seguridad,
entregas y cierre de rama, que lleva el trabajo hasta el PR. Dos vienen de fuera, para diseño: `frontend-design`, de Anthropic, e `impeccable`.

El número trece es el **árbitro**. Los dos de diseño se contradicen en algunas cosas, como tipografías, movimiento
y cuántas opciones mostrar. El árbitro dice cuál manda en cada momento, y nuestras reglas van por encima de ambos.

### 5. El producto, desde Obsidian

Las notas del producto estaban en Obsidian: reglas, recorridos y escenarios. Con el método de `impeccable`
las convertimos en un `PRODUCT.md` que separa lo **decidido** de lo **propuesto**.

**Por qué:** un agente no distingue una idea de una decisión si nadie se lo marca. También se anotó qué
no podemos prometer, como un ahorro de gasolina que nadie ha medido.

### 6. La identidad visual (solo un adelanto)

Con los skills de diseño ya listos, el equipo propuso tres estilos y elegimos uno. Cómo se eligió, y por qué, va en
**otro video**. Aquí basta con decir que la decisión quedó escrita en un archivo que todos los agentes siguen.

### 7. Gastar menos contexto

Los agentes cargaban guías completas que quizá no iban a usar. Ahora solo cargan lo que siempre necesitan, y
abren lo demás cuando la tarea lo pide.

| Skills cargados al empezar | Antes | Ahora |
| --- | --- | --- |
| Diseñador | 6,150 | 1,920 |
| Architect | 3,970 | 0 |
| Developer | 3,520 | 0 |
| Product manager | 1,850 | 0 |
| QA | 1,380 | 630 |
| DevOps | 660 | 660 |

Son tokens aproximados, a unos cuatro caracteres por token. En total, cerca de 80% menos al empezar. Cuando un
agente abre una guía, ese costo vuelve, pero solo el de esa guía.

**La lección:** tener muchos skills casi no cuesta. Los 13 ocupan unos 590 tokens en la lista. Lo caro es
cargarlos enteros sin necesitarlos.

### 8. Cerrar la rama

`wrap-up-branch` lleva el trabajo terminado hasta el PR: revisa la rama, corre las comprobaciones, corrige con un máximo
de tres intentos, hace el commit y el push, y prepara el PR. Nunca hace el merge.

Lo adaptamos de otro proyecto. Quitamos lo que aquí no existe, como los números de versión, y dejamos lo que
importa: parar cuando algo falla, y una sección obligatoria en el PR con lo que **no** se comprobó.

**Por qué:** en la primera prueba, sin tocar nada, encontró un error nuestro. El producto permite cancelar una cita, pero
el ejemplo de base de datos no tenía ese estado.

## Cómo se usa

```text
/orchestrate            dónde está el proyecto y qué sigue
/orchestrate next       hace el siguiente paso, hasta la próxima decisión tuya
/swarm <tarea>          construye una tarea y la revisan otros agentes
/swarm <tarea> full     para una pantalla nueva: define, diseña y planea antes
/wrap-up-branch         comprueba la rama, la sube y prepara el PR
```

Una función nueva pasa por aquí. **En negrita, donde decide la persona:**

1. Producto escribe qué es y cuándo está terminada. **Apruebas el documento.**
2. Diseño y arquitectura trabajan a la vez. **Apruebas el diseño y el plan.**
3. Se construye, con sus pruebas.
4. QA, un segundo revisor y Producto la comprueban por separado.
5. **Decides qué se arregla.**
6. **Apruebas el push y el PR.** `wrap-up-branch` hace el resto, y el merge es tuyo.

## Lo que salió mal

Probablemente la parte más útil.

- **La guardia no funcionaba y nadie avisaba.** Claude Code ignora los hooks de los agentes si no has aceptado
  confiar en la carpeta. Solución: abrir `claude` una vez en el repo y aceptar.
- **Los skills no se cargaban en el orquestador.** La lista `skills` de un agente se carga cuando arranca como
  sub-agente, no cuando es la sesión principal. Lo descubrimos preguntándole qué tenía cargado.
- **Un skill de fuera puede traer un programa.** El lanzador de `impeccable` descarga y ejecuta uno. Instalamos solo
  sus textos, y perdimos su detector automático y su modo en vivo. Lee un skill antes de instalarlo.
- **Gemini no arrancó.** Google pide verificar la cuenta. Ese revisor sigue pendiente.
- **Una nota vieja contradecía una decisión nueva.** En Obsidian, una solicitud no apartaba el horario. Ya
  habíamos decidido que lo aparta 24 horas. Por eso hay una regla: si no coinciden, manda el repo.
- **El último paso del PR fue a mano.** El skill dejó la rama subida y el texto listo, pero no podía abrir el PR: faltaba
  instalar `gh`, la herramienta de GitHub. Conviene probar el flujo completo antes de confiar en él.

## Qué está comprobado y qué no

| Comprobado | Sin comprobar |
| --- | --- |
| La guardia: 103 casos de prueba, y bloqueó en vivo | Una función completa de principio a fin |
| Los ejemplos de los skills de Angular, FastAPI y SQL se ejecutaron | Si la segunda revisión vale lo que cuesta |
| El developer, el diseñador y QA abren los skills correctos | Lo mismo en architect y product manager |
| El revisor de OpenAI arranca | El de Gemini |
| `wrap-up-branch` comprobó y subió esta configuración | Que abra el PR por su cuenta, y que repare código |

## Para hacerlo en tu proyecto

1. Escribe para quién es y qué hace, y marca lo que aún no está decidido.
2. Anota las decisiones técnicas, una por archivo.
3. Empieza con tres roles: quien define, quien construye y quien revisa.
4. Pon límites de verdad con un hook, no solo con instrucciones.
5. Crea un skill cuando repitas una explicación por segunda vez.
6. Carga siempre solo lo que siempre se usa.
7. Pregúntale al agente qué tiene cargado. No lo des por hecho.
8. Pide que cada entrega diga qué no se comprobó.
