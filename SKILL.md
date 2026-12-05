---
name: feriados-bancarios-venezuela-2027
description: >-
  Instala los 21 días feriados bancarios de Venezuela 2027 en Google Calendar como
  eventos de día completo sin duplicados, o entrega el archivo .ics listo para
  importación manual. Úsala cuando el usuario pida agregar, instalar o importar
  los feriados bancarios de Venezuela 2027 en su calendario.
---

# Feriados Bancarios de Venezuela 2027 para Google Calendar

Esta skill carga de forma segura los **21 feriados bancarios oficiales de Venezuela 2027** (incluyendo los trasladados a lunes bancario) en el calendario de Google del usuario.

Fuente de datos incluida en la skill:
- Lista estructurada: [feriados-2027.json](./resources/feriados-2027.json)
- Archivo iCalendar para importación manual: [feriados-bancarios-venezuela-2027.ics](./resources/feriados-bancarios-venezuela-2027.ics)

---

## Requisitos previos

1. Tener habilitada la skill/plugin **`gcalendar`** con una cuenta de Google conectada.
2. Si el usuario no usa `gcalendar` o prefiere importar manualmente desde la web de Google Calendar, entrégale la ruta de [feriados-bancarios-venezuela-2027.ics](./resources/feriados-bancarios-venezuela-2027.ics) e indícale ir a **Google Calendar > Configuración > Importar y exportar**.

> [!IMPORTANT]
> **No uses `gcalendar mutate import-ics` para cargar este calendario.** Ese comando solo lee un evento por archivo, descarta descripciones y rechaza eventos de día completo sin hora. Crea cada evento con `gcalendar mutate create --all-day` leyendo [feriados-2027.json](./resources/feriados-2027.json).

---

## Procedimiento paso a paso

### 1. Verificar CLI y elegir calendario destino

1. Comprueba que `gcalendar --version` funciona (si requiere autenticación o permisos, sigue el flujo estándar de la skill `gcalendar`).
2. Lista los calendarios disponibles:
   ```bash
   gcalendar readonly calendars --json
   ```
3. Pregunta al usuario en cuál calendario quiere instalar los feriados:
   - Su calendario principal (`primary`), o
   - Un calendario específico de la lista devuelta (por su `id`).
   No escribas eventos antes de confirmar el calendario destino y si desea mostrar los feriados como **Disponible** (`--transparency transparent`, recomendado para feriados) u **Ocupado** (`opaque`).

### 2. Revisar eventos existentes para evitar duplicados

Antes de crear nada, consulta los eventos del año 2027 en el calendario elegido:

```bash
gcalendar readonly events --cal <CALENDAR_ID> --start 2027-01-01T00:00:00-04:00 --end 2028-01-01T00:00:00-04:00 --max 250 --json
```

Compara los resultados contra los 21 registros de [feriados-2027.json](./resources/feriados-2027.json):
- Si ya existe un evento en esa misma `fecha` cuyo título incluya el `nombre` del feriado (por ejemplo, `"Año Nuevo"` o `"Feriado Bancario: Año Nuevo"`), **omítelo** para no duplicar.

### 3. Crear cada feriado faltante

Por cada feriado pendiente en [feriados-2027.json](./resources/feriados-2027.json), ejecuta `gcalendar mutate create`:

- `--cal <CALENDAR_ID>`
- `--all-day`
- `--start <fecha>` (formato `YYYY-MM-DD`)
- `--end <fecha_fin_exclusiva>` (formato `YYYY-MM-DD`; en Google Calendar la fecha fin de eventos `--all-day` es **exclusiva**, ya viene precalculada en el JSON)
- `--summary "Feriado Bancario: <nombre>"`
- `--description "<tipo> en Venezuela (2027). [Trasladado del <trasladado_de>.]"`
- `--transparency transparent` (salvo que el usuario pida `opaque`)
- `--send-updates none`

Ejemplo para el 11 de enero de 2027:

```bash
gcalendar mutate create \
  --cal primary \
  --all-day \
  --start 2027-01-11 \
  --end 2027-01-12 \
  --summary "Feriado Bancario: Día de Reyes" \
  --description "Feriado bancario en Venezuela (2027). Trasladado del 6 de enero." \
  --transparency transparent \
  --send-updates none
```

### 4. Validar el resultado

1. Al terminar, vuelve a consultar los eventos de 2027:
   ```bash
   gcalendar readonly events --cal <CALENDAR_ID> --start 2027-01-01T00:00:00-04:00 --end 2028-01-01T00:00:00-04:00 --max 250 --json
   ```
2. Informa al usuario:
   - Cuántos feriados se crearon y cuántos se omitieron porque ya existían.
   - Algunos enlaces (`Link:`) de verificación devueltos por `gcalendar`.

---

## Lista de referencia rápida (21 feriados 2027)

| Fecha | Día | Feriado | Nota |
| :--- | :--- | :--- | :--- |
| 2027-01-01 | Viernes | Año Nuevo | Fijo |
| 2027-01-11 | Lunes | Día de Reyes | Trasladado del 6 de enero |
| 2027-01-18 | Lunes | Divina Pastora | Trasladado del 14 de enero |
| 2027-02-08 | Lunes | Carnaval | Feriado nacional |
| 2027-02-09 | Martes | Carnaval | Feriado nacional |
| 2027-03-19 | Viernes | Día de San José | Fijo |
| 2027-03-25 | Jueves | Semana Santa (Jueves Santo) | Feriado nacional |
| 2027-03-26 | Viernes | Semana Santa (Viernes Santo) | Feriado nacional |
| 2027-04-19 | Lunes | Movimiento Precursor de la Independencia | Feriado nacional |
| 2027-05-10 | Lunes | Ascensión del Señor | Trasladado del 6 de mayo |
| 2027-05-31 | Lunes | Corpus Christi | Trasladado del 27 de mayo |
| 2027-06-24 | Jueves | Batalla de Carabobo | Feriado nacional |
| 2027-06-28 | Lunes | San Pedro y San Pablo | Trasladado del 29 de junio |
| 2027-07-05 | Lunes | Día de la Independencia | Feriado nacional |
| 2027-10-12 | Martes | Día de la Resistencia Indígena | Feriado nacional |
| 2027-10-25 | Lunes | Día del Dr. José Gregorio Hernández | Trasladado del 26 de octubre |
| 2027-11-01 | Lunes | Día de Todos los Santos | Fijo |
| 2027-11-22 | Lunes | Virgen de Chiquinquirá | Trasladado del 18 de noviembre |
| 2027-12-13 | Lunes | Inmaculada Concepción | Trasladado del 8 de diciembre |
| 2027-12-24 | Viernes | Nochebuena | Fijo |
| 2027-12-31 | Viernes | Fin de Año | Fijo |
