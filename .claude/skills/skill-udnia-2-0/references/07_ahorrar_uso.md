# Módulo 7 — Ahorrar uso semanal de Claude

El plan de Claude tiene límites por sesión y por semana. Con cinco hábitos simples puedes producir el triple de videos sin quedarte trabado a mitad de entrega.

## 1. Mira tu porcentaje semanal antes de empezar
Revisa tu consumo acumulado (`/usage` o el panel de uso de tu cuenta) al inicio del día y antes de abrir tareas pesadas como un video largo o una escena en Blender.
- Si superas el **70% semanal** antes del fin de semana, reserva Claude Code únicamente para escribir código, corregir renders y pasar controles técnicos.
- Evita pedir reescrituras completas de archivos largos cuando solo hace falta editar 5 líneas.

## 2. Delega investigación y borradores en otra IA
Claude Code consume más contexto cuando lee muchas páginas web o prueba ideas sueltas.
- Haz la búsqueda inicial de fuentes, la lluvia de temas y el borrador crudo del guion en otra IA o en el navegador.
- Trae a Claude Code un resumen limpio con los 4 o 5 datos verificados y sus enlaces. Así entra directo a pulir el guion y producir el código.

## 3. Trabaja por lotes (batch)
Cambiar de tarea cada diez minutos obliga a recargar archivos de referencia una y otra vez. Agrupa el trabajo por bloques:
- **Lote 1 (ideas):** investiga y aprueba 4 temas seguidos.
- **Lote 2 (guiones):** escribe y pasa por el evaluador esos 4 guiones antes de abrir ElevenLabs.
- **Lote 3 (producción):** renderiza escenas y corre el control de calidad de varios videos en fila.

## 4. Un agente a la vez
Lanzar varios subagentes en paralelo multiplica el gasto de tokens porque cada agente vuelve a leer instrucciones y archivos del proyecto.
- Usa un solo agente por paso (primero guionista, luego evaluador, luego productor).
- Deja los agentes múltiples únicamente para tareas donde realmente ahorren horas de trabajo independiente.

## 5. Sesiones nuevas para tareas largas
Una conversación con 60 mensajes arrastra todo ese historial en cada respuesta nueva, encareciendo cada comando.
- Abre una **sesión nueva** (`/clear` o cerrar y reabrir) cada vez que termines un video o cambies de etapa grande (por ejemplo, al pasar de guion a animación en Blender).
- Guarda siempre el estado en archivos cortos del proyecto (`SCRIPT.md`, `oficina/TABLERO.md`, `oficina/APRENDIZAJES.md`). Al iniciar la sesión nueva, Claude lee solo el archivo necesario y arranca liviano.

## Resumen rápido de ahorro
| Mala práctica | Hábito recomendado |
|---|---|
| Investigar 1 hora en el mismo chat del render | Investigar afuera y traer resumen limpio |
| Lanzar 4 agentes a la vez para un short | Correr 1 agente por etapa |
| Seguir en el mismo chat durante 3 videos | Sesión nueva por video o etapa grande |
| Rehacer todo el script por un ajuste | Pedir edición puntual en las líneas exactas |
