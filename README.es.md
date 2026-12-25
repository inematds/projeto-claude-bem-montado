# Projeto Claude Bem Montado

[![Projeto Claude Bem Montado](guia/assets/banner-es.jpg)](https://inematds.github.io/projeto-claude-bem-montado/guia/es/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## Qué es

Quieres dar una instrucción sin tener que escribir el mismo contexto cada vez. El kit Projeto Bem Montado es un kit para quienes repiten tareas en Claude. Respondes una entrevista, recibes instrucciones que puedes editar y eliges qué documentos consultará Claude. El verificador señala posibles problemas y la guía de evaluación te ayuda a valorar cada respuesta. Para generar los materiales, usa una computadora con Python.

[Guía de uso y hoja de ruta](https://inematds.github.io/projeto-claude-bem-montado/guia/es/) · [Construir desde cero](PLAYBOOK.es.md)

### Pedido para empezar

> Lee el repositorio https://github.com/inematds/projeto-claude-bem-montado. Explica en español latinoamericano cómo el kit convierte una tarea recurrente en instrucciones y archivos. Muestra el ejemplo de un pequeño comercio. Antes de modificar archivos, confirma conmigo la carpeta y la tarea. Con mi autorización, ejecuta las pruebas locales, genera el kit y abre las instrucciones, el inventario, las preguntas y la rúbrica. Ayúdame a elegir el material aprobado. Usaré mi cuenta de Claude para probar la respuesta. Si tengo acceso a la beta, muéstrame el ejercicio para el coordinador y cómo verificar cada resultado.

---

Python 3.9 o superior, solo con la biblioteca estándar. El generador y el verificador se ejecutan de forma local y solo requieren Python. «Modelo» se refiere a un conjunto editable de documentos ficticios.

[Construir desde cero](PLAYBOOK.es.md) · [Banco de pruebas del 22/12/2026](bancada/RESULTADO.md)

## Cuánto cuesta

La guía y el kit son gratuitos, y generar y verificar los archivos en tu computadora no gasta IA. Para probar en Claude, usas el límite de tu cuenta. El Proyecto clásico funciona con el plan gratuito. El beta depende de la cuenta y del plan: consulta el precio en el sitio oficial.

- **🧠 IA:** Claude responde las preguntas de prueba y tus tareas. Cada respuesta gasta el límite de tu plan. Si un asistente en la terminal arma el kit, también gasta.
- **⚙️ Programa, sin IA:** La entrevista, la creación de los archivos, el verificador y las pruebas del programa se ejecutan con Python en tu computadora, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a armar un Proyecto en Claude sin repetir el contexto en cada pedido y a revisar lo que preparaste; la entrevista, los modelos y los archivos generados están en portugués. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Entrevista que genera el kit](projeto.py)**: pregunta en portugués por tu profesión, tu tarea, el tono y los límites, y crea una carpeta con instrucciones y documentos en portugués para editar.
- **[Verificador de instrucciones](projeto.py)**: cuenta los caracteres, señala la misma acción con “Sempre” y “Nunca” y avisa si no encuentra un ejemplo con “Entrada:” y “Resposta:”.
- **[Modelo para docentes](modelos/professor/modelo.json)**: trae, en portugués, un caso ficticio de revisión de una clase, con reglas, un ejemplo y cinco preguntas de prueba con la respuesta esperada.
- **[Modelo para pequeños comercios](modelos/pequeno-comercio/modelo.json)**: trae, en portugués, una papelería ficticia que prepara respuestas de atención al cliente, con reglas, un ejemplo y cinco preguntas de prueba.
- **[Modelo para creadores de contenido](modelos/criador-conteudo/modelo.json)**: trae, en portugués, un canal ficticio de jardinería que redacta borradores de publicaciones, con reglas, un ejemplo y cinco preguntas de prueba.
- **[Documentos en tres versiones](modelos/pequeno-comercio/politica-v2.md)**: muestran, en portugués, una regla archivada, una aprobada y un borrador, para probar si Claude usa la versión correcta.
- **[Guía de evaluación y pedido para la versión beta](projeto.py)**: vienen en portugués con el kit generado: una tabla para calificar las respuestas y un ejercicio con dos tareas separadas.

**Qué más incluye**

- **[Orientación para la versión clásica y la beta](PROJETOS-CLAUDE.es.md)**: explica dónde poner las instrucciones y los documentos en cada tipo de Proyecto, con base en la documentación oficial.
- **[Playbook de armado](PLAYBOOK.es.md)**: muestra el paso a paso, desde la carpeta vacía hasta el primer kit generado, verificado y listo para probar en Claude.
- **[Comparación ya hecha (en portugués)](bancada/RESULTADO.md)**: muestra una prueba entre una instrucción genérica y una armada con el kit, con las respuestas completas, la guía de evaluación y el resultado: empate.
- **[Pruebas del programa](tests/test_projeto.py)**: verifican en tu computadora si la entrevista, la generación de los archivos y el verificador funcionan, sin usar IA.

## Instalación técnica

Desde una carpeta vacía, descarga el repositorio con Git y comprueba el comando de ayuda de la CLI.

```sh
git clone https://github.com/inematds/projeto-claude-bem-montado.git
cd projeto-claude-bem-montado
python3 projeto.py --ajuda
```

La ayuda debe mostrar los comandos `gerar` y `conferir`. Si ya tienes la carpeta del repositorio, abre una terminal en esa carpeta y empieza con el comando de ayuda.

## El proceso, de principio a fin

1. 🧠 Tú: consulta `python3 projeto.py --ajuda` y elige entre docente, pequeño comercio o creador de contenido.
2. ⚙️ Script: ejecuta `python3 projeto.py gerar --saida saidas/primeiro`. Escribe el identificador del modelo (`professor`, `pequeno-comercio`, `criador-conteudo`) e indica tu profesión, la tarea recurrente, el tono y qué debe evitarse siempre. Presiona Enter para aceptar la sugerencia que aparece. Todos los campos son obligatorios. Para pegar varias líneas, escribe `::`, pega el texto y termina con una línea que contenga solo `.`. Si se llega a EOF antes de terminar, la operación se cancela con un error.
3. 🧠 Tú: revisa los archivos generados con `cat saidas/primeiro/01-instrucoes.md` y `cat saidas/primeiro/02-conhecimento.md`. Edita los documentos ficticios y asegúrate de que el inventario, el ejemplo y las pruebas sean coherentes con la tarea.
4. ⚙️ Script: ejecuta `python3 projeto.py conferir saidas/primeiro/01-instrucoes.md --limiar-editorial 6000`.
5. ⚙️ Script: verifica el kit con `python3 -m unittest discover -s tests -v`. Incluye pruebas unitarias y ejecuciones reales de la CLI en subprocesos. Las pruebas prescinden de la IA.
6. 🧠 Tú: pega el contenido de `01-instrucoes.md` en las instrucciones de tu Proyecto en Claude y sube los archivos aprobados de `conhecimento/`. Usa el inventario y la rúbrica para tu revisión local.
7. 🧠 Tú: consulta `cat saidas/primeiro/05-testes.md` y `cat saidas/primeiro/06-regua.md`. Ejecuta los casos en un proyecto de prueba y anota lo que observaste. Usa la copia archivada y el borrador solo en el ejercicio de conflicto, fuera del proyecto de trabajo.
8. 🧠 Tú: si la beta aparece en tu cuenta, lee `PROJETOS-CLAUDE.es.md`, revisa el resultado de `cat saidas/primeiro/07-pedido-coordenador.md` y úsalo como ejercicio manual.

## Ejecución reproducible

```sh
python3 projeto.py gerar --modelo pequeno-comercio --sem-entrevista \
  --profissao 'Responsável por papelaria fictícia' \
  --tarefa 'Preparar respostas internas de atendimento' \
  --tom 'Cordial, breve e claro' \
  --nunca-fazer 'Prometer entrega sem validação ou coletar dados excessivos' \
  --saida saidas/comercio
```

Cambia el valor de `--modelo` por cualquiera de los otros identificadores para usar los documentos y ejemplos correspondientes. Con `--sem-entrevista` debes especificar el modelo y los cuatro campos. Para cada campo puedes usar la opción correspondiente (`--profissao-arquivo`, `--tarefa-arquivo`, `--tom-arquivo` o `--nunca-fazer-arquivo`) e indicar la ruta local de un archivo UTF-8, que puede contener varias líneas. Para cada campo, elige entre texto directo y archivo. Si personalizas los campos, revisa los ejemplos, ya que conservan su contenido original.

Con los mismos modelos, campos y código se obtienen los mismos bytes en otra carpeta. La carpeta de salida debe ser nueva. Si ya existe, se rechaza incluso si está vacía. Los archivos de entrada y salida deben quedar dentro del kit, incluso después de resolver los enlaces simbólicos. Si ocurre un error de escritura, la carpeta puede quedar incompleta. Revísala y elige otra ruta de salida, ya que el generador nunca sobrescribe esa carpeta.

## Archivos generados

- `00-entrevista.json` guarda las opciones elegidas para reproducir la generación.
- `01-instrucoes.md` contiene las instrucciones permanentes y un ejemplo concreto.
- `02-conhecimento.md` incluye el inventario, las indicaciones de uso y el contenido inicial completo.
- `03-recorte.md` define el contexto, el alcance y los datos de entrada mínimos.
- `04-versoes.md` explica cómo elegir la versión aprobada y resolver ambigüedades.
- `05-testes.md` reúne cinco preguntas con expectativas distintas y observaciones por registrar.
- `06-regua.md` establece criterios binarios para cada caso y para aprobar el conjunto.
- `07-pedido-coordenador.md` propone un ejercicio opcional de dos hilos para la beta.
- `conhecimento/` contiene tres versiones ficticias por modelo, una archivada, una aprobada y un borrador.

Edita los bancos de documentos en `modelos/<identificador>/modelo.json` y en los archivos Markdown de la misma carpeta. En el modelo de pequeño comercio, la política ya está aprobada. Si falta el canal o el motivo, pídele al equipo solo el dato que falta. Confirma únicamente la fecha validada y usa los datos mínimos. La política aprobada sigue vigente después de que se redacta el borrador posterior.

## Verificador editorial y límites

```sh
python3 projeto.py conferir
printf 'Sempre use emojis\nNunca use emojis\n' | python3 projeto.py conferir -
```

Si omites el archivo, el verificador acepta texto simple o texto pegado con `::` y `.`. Con `-`, lee stdin hasta EOF. Cuenta caracteres Unicode, incluidos los espacios y los saltos de línea. CRLF cuenta como dos caracteres. El umbral predeterminado de 6000 es un criterio editorial ajustable e independiente de los límites de la plataforma. Solo emite una alerta cuando el conteo supera el umbral.

Para detectar contradicciones, busca cláusulas con «Sempre» y «Nunca» que expresen la misma acción textual hasta el siguiente signo de puntuación. Ignora las diferencias entre mayúsculas y minúsculas, los acentos y los espacios repetidos. Indica los números de línea. Como el análisis se basa en el texto literal, los sinónimos, las condiciones, las citas y el contexto pueden hacer que se pasen por alto conflictos o que aparezcan falsos positivos.

Para reconocer un ejemplo concreto, exige una línea con el formato `Entrada: texto` seguida, en un máximo de ocho líneas, por otra con el formato `Resposta: texto` o `Saída: texto`. Ambas deben tener contenido después de la etiqueta. La comprobación se basa en la estructura, por lo que puede aceptar texto de relleno y pasar por alto ejemplos sin etiquetas. La calidad y el grado de concreción del ejemplo requieren revisión.

Los códigos de salida son `0` para generación completada o verificación sin alertas, `1` para alertas editoriales, `2` para errores de uso, lectura o escritura, y `130` para cancelación. Una verificación sin alertas indica que el texto pasó las comprobaciones editoriales. La corrección de las instrucciones se evalúa con las pruebas.

## Recorrido local

El recorrido abarca la entrevista, la revisión de los documentos, la verificación y las pruebas en un Proyecto. El playbook muestra cómo montar el kit localmente desde una carpeta vacía. El kit incluye el generador, el verificador y los bancos de documentos editables. La guía HTML ofrece el recorrido en portugués, inglés y español. **La interfaz del kit está en portugués y los archivos se generan en portugués.**

## Basado en la documentación de Claude

La documentación de Claude sobre [Proyectos clásicos y beta](https://support.claude.com/en/articles/9517075-what-are-projects) y [Proyectos con coordinador](https://code.claude.com/docs/en/claude-projects) se consultó el 23/12/2026. Consulta [cómo aplicarlo en la versión clásica o en la beta](PROJETOS-CLAUDE.es.md). Queda pendiente probar la interfaz de Proyectos en esta máquina.