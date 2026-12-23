# Construir el Projeto Claude Bem Montado

Configura la CLI y los modelos de forma local para convertir una entrevista en instrucciones, documentos y pruebas que puedas repetir.

```text
Entrevista y modelo → instrucciones y documentos → verificador → prueba en el proyecto
```

El flujo local requiere Git para obtener el repositorio y Python 3.9 o posterior. La verificación se hizo con Python 3.12 en Linux el 22/12/2026. El generador usa la biblioteca estándar y funciona sin servicio ni suscripción. La evaluación de respuestas es un paso manual que usa una cuenta de Claude.

```text
projeto.py       CLI, entrevista, selección del modelo, generación y verificación
modelos/         tres modelos editables, cada uno con tres versiones ficticias de una política
tests/           pruebas locales, incluida la del punto de entrada principal de la CLI
bancada/         solicitud, instrucciones, respuestas observadas y rúbrica
```

## 1. Prepara los componentes

🧠 En una carpeta vacía, obtén el repositorio y abre el kit como se muestra a continuación.

```sh
git clone https://github.com/inematds/projeto-claude-bem-montado.git &&
cd projeto-claude-bem-montado &&
python3 projeto.py --ajuda
```

Deberías ver los comandos `gerar` y `conferir`. El archivo `projeto.py` contiene ambos comandos y el contrato del modelo. Cada `modelo.json` contiene los cuatro campos de la entrevista, los documentos, un ejemplo y cinco casos de prueba.

Para crear una variante con Claude Code o Codex, abre la raíz del repositorio y pide lo siguiente.

> Lee `modelos/professor/modelo.json` y los archivos de política asociados. Propón una variante ficticia que mantenga el contrato JSON y la distinción entre la versión archivada, la aprobada y el borrador. Ejecuta nuestras pruebas con la biblioteca estándar, muestra el resultado y explícalo en español latinoamericano.

## 2. Genera el primer kit

⚙️ Ejecuta la CLI sin entrevista para reproducir un caso.

```sh
python3 projeto.py gerar --modelo professor --sem-entrevista \
  --profissao 'Professor de ciências' --tarefa 'Preparar revisão de aula' \
  --tom 'Didático e breve' --nunca-fazer 'Inventar notas' --saida saidas/professor
```

El kit genera los archivos en portugués.

Revisa los once archivos generados. Abre `01-instrucoes.md`, `02-conhecimento.md` y `05-testes.md` para verificar las reglas, el inventario y los cinco casos.

## 3. Verifica las instrucciones y los casos de prueba

⚙️ Verifica las instrucciones y ejecuta las pruebas.

```sh
python3 projeto.py conferir saidas/professor/01-instrucoes.md
python3 -m unittest discover -s tests -v
```

La instrucción de ejemplo pasa la verificación sin alertas de estructura y las pruebas terminan en `OK`. El verificador identifica patrones simples. Revisa también el resultado manualmente y verifica que la prohibición y el ejemplo se apliquen a la tarea.

## 4. Usa y adapta el resultado

🧠 En Claude, agrega la instrucción y los archivos aprobados a un proyecto de prueba. Haz cada pregunta de `05-testes.md` y registra la evidencia en `06-regua.md`. Consulta los resultados de la evaluación para ver cómo documentar una comparación. La comparación se hizo con Claude Code mediante la suscripción. [Resultados de la evaluación](bancada/RESULTADO.md)

Puedes configurar la versión clásica o la beta. En la beta, la CLI también genera `07-pedido-coordenador.md`, un ejercicio con dos entregas y revisión humana. La interfaz de la beta quedó sin probar. [Guía de uso en Claude](PROJETOS-CLAUDE.es.md)

El kit solo se ejecuta cuando llamas a la CLI. Los archivos generados se guardan en la carpeta que elijas. Si la carpeta ya existe, usa otra. Si el verificador tiene problemas para identificar un ejemplo escrito en prosa, etiqueta la entrada y la respuesta para que pueda localizar ambos elementos.