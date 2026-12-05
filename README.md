# Feriados Bancarios Venezuela 2027 — Skill para Google Calendar

Skill para **Google Antigravity** (y agentes compatibles con el estándar `SKILL.md`) que instala los **21 feriados bancarios de Venezuela 2027** directamente en tu Google Calendar, evitando duplicados y respetando los traslados a lunes bancario.

También incluye un archivo **`.ics`** listo para importar en un clic en Google Calendar, Apple Calendar u Outlook sin necesidad de usar un agente.

---

## Instalación rápida de la skill (Antigravity)

### Opción 1: Instalación global (disponible en todos tus proyectos)

```bash
git clone https://github.com/lopeznomar/feriados-bancarios-venezuela-2027.git ~/.gemini/config/skills/feriados-bancarios-venezuela-2027
```

En Windows (PowerShell):

```powershell
git clone https://github.com/lopeznomar/feriados-bancarios-venezuela-2027.git "$HOME\.gemini\config\skills\feriados-bancarios-venezuela-2027"
```

### Opción 2: Instalación en un proyecto específico

```bash
git clone https://github.com/lopeznomar/feriados-bancarios-venezuela-2027.git .agents/skills/feriados-bancarios-venezuela-2027
```

### Cómo usarla

1. Asegúrate de tener activo y conectado el plugin **`gcalendar`** en Antigravity.
2. Pídele a tu agente en el chat:
   > *"Usa la skill feriados-bancarios-venezuela-2027 para instalar los feriados bancarios de 2027 en mi calendario de Google."*

---

## Importación manual sin agente (archivo `.ics`)

Si solo quieres cargar los feriados directamente en tu calendario:

1. Descarga [`resources/feriados-bancarios-venezuela-2027.ics`](./resources/feriados-bancarios-venezuela-2027.ics).
2. Abre [Google Calendar](https://calendar.google.com) en tu computadora.
3. Ve a **Configuración (ícono de engranaje) → Importar y exportar → Importar**.
4. Selecciona el archivo `.ics`, elige el calendario destino y haz clic en **Importar**.

---

## Contenido del repositorio

- `SKILL.md`: Instrucciones paso a paso para el agente (verificación de duplicados, eventos de día completo, zona horaria y reporte final).
- `resources/feriados-2027.json`: Datos estructurados con los 21 feriados bancarios de Venezuela 2027.
- `resources/feriados-bancarios-venezuela-2027.ics`: Calendario iCalendar listo para importar.
- `scripts/generar_ics.py`: Script en Python (sin dependencias externas) para validar fechas y regenerar el archivo `.ics`.

---

## Feriados incluidos (2027)

| Fecha | Día | Feriado | Observación |
| :--- | :--- | :--- | :--- |
| 01 ene 2027 | Viernes | Año Nuevo | Feriado nacional y bancario |
| 11 ene 2027 | Lunes | Día de Reyes | Trasladado del 6 de enero |
| 18 ene 2027 | Lunes | Divina Pastora | Trasladado del 14 de enero |
| 08 feb 2027 | Lunes | Carnaval | Feriado nacional y bancario |
| 09 feb 2027 | Martes | Carnaval | Feriado nacional y bancario |
| 19 mar 2027 | Viernes | Día de San José | Feriado bancario |
| 25 mar 2027 | Jueves | Semana Santa (Jueves Santo) | Feriado nacional y bancario |
| 26 mar 2027 | Viernes | Semana Santa (Viernes Santo) | Feriado nacional y bancario |
| 19 abr 2027 | Lunes | Movimiento Precursor de la Independencia | Feriado nacional y bancario |
| 10 may 2027 | Lunes | Ascensión del Señor | Trasladado del 6 de mayo |
| 31 may 2027 | Lunes | Corpus Christi | Trasladado del 27 de mayo |
| 24 jun 2027 | Jueves | Batalla de Carabobo | Feriado nacional y bancario |
| 28 jun 2027 | Lunes | San Pedro y San Pablo | Trasladado del 29 de junio |
| 05 jul 2027 | Lunes | Día de la Independencia | Feriado nacional y bancario |
| 12 oct 2027 | Martes | Día de la Resistencia Indígena | Feriado nacional y bancario |
| 25 oct 2027 | Lunes | Día del Dr. José Gregorio Hernández | Trasladado del 26 de octubre |
| 01 nov 2027 | Lunes | Día de Todos los Santos | Feriado bancario |
| 22 nov 2027 | Lunes | Virgen de Chiquinquirá | Trasladado del 18 de noviembre |
| 13 dic 2027 | Lunes | Inmaculada Concepción | Trasladado del 8 de diciembre |
| 24 dic 2027 | Viernes | Nochebuena | Feriado bancario |
| 31 dic 2027 | Viernes | Fin de Año | Feriado bancario |

---

## Licencia

Distribuido bajo licencia [MIT](./LICENSE).
