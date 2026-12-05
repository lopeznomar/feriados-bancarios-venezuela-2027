"""Genera el archivo .ics de los feriados bancarios de Venezuela 2027 desde feriados-2027.json."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

WEEKDAYS_ES = {
    0: "Lunes",
    1: "Martes",
    2: "Miércoles",
    3: "Jueves",
    4: "Viernes",
    5: "Sábado",
    6: "Domingo",
}


def escape_ics_text(value: str) -> str:
    """Escapa caracteres especiales según RFC 5545."""
    return (
        value.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def fold_ics_line(line: str) -> str:
    """Divide líneas largas en bloques de máximo 75 octetos UTF-8 (RFC 5545)."""
    encoded = line.encode("utf-8")
    if len(encoded) <= 75:
        return line

    chunks: list[str] = []
    current = ""
    current_bytes = 0
    limit = 75

    for char in line:
        char_bytes = len(char.encode("utf-8"))
        if current_bytes + char_bytes > limit:
            chunks.append(current)
            current = " " + char
            current_bytes = 1 + char_bytes
        else:
            current += char
            current_bytes += char_bytes

    if current:
        chunks.append(current)

    return "\r\n".join(chunks)


def validate_holidays(holidays: list[dict]) -> None:
    """Valida fechas, días de la semana y secuencia de fin exclusivo."""
    for idx, item in enumerate(holidays, start=1):
        start_dt = datetime.strptime(item["fecha"], "%Y-%m-%d").date()
        end_dt = datetime.strptime(item["fecha_fin_exclusiva"], "%Y-%m-%d").date()

        if (end_dt - start_dt).days != 1:
            raise ValueError(
                f"Feriado #{idx} ({item['nombre']}): fecha_fin_exclusiva debe ser exactamente 1 día después."
            )

        expected_day = WEEKDAYS_ES[start_dt.weekday()]
        if item["dia_semana"] != expected_day:
            raise ValueError(
                f"Feriado #{idx} ({item['nombre']}): esperaba '{expected_day}', encontró '{item['dia_semana']}'."
            )


def build_ics(holidays: list[dict]) -> str:
    """Construye el contenido completo del archivo iCalendar (.ics)."""
    dtstamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Feriados Bancarios Venezuela 2027//Antigravity Skill//ES",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:Feriados Bancarios Venezuela 2027",
        "X-WR-TIMEZONE:America/Caracas",
    ]

    for idx, item in enumerate(holidays, start=1):
        dtstart = item["fecha"].replace("-", "")
        dtend = item["fecha_fin_exclusiva"].replace("-", "")
        summary = f"Feriado Bancario: {item['nombre']}"

        desc_parts = [f"{item['tipo']} en Venezuela (Calendario Bancario 2027)."]
        if item.get("trasladado_de"):
            desc_parts.append(f"Trasladado del {item['trasladado_de']}.")
        description = " ".join(desc_parts)

        uid = f"ve-feriado-bancario-2027-{idx:02d}-{dtstart}@feriados-ve"
        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:{uid}",
                f"DTSTAMP:{dtstamp}",
                f"DTSTART;VALUE=DATE:{dtstart}",
                f"DTEND;VALUE=DATE:{dtend}",
                fold_ics_line(f"SUMMARY:{escape_ics_text(summary)}"),
                fold_ics_line(f"DESCRIPTION:{escape_ics_text(description)}"),
                "CATEGORIES:Feriados Bancarios,Venezuela",
                "TRANSP:TRANSPARENT",
                "STATUS:CONFIRMED",
                "END:VEVENT",
            ]
        )

    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    default_ics = base_dir / "resources" / "feriados-bancarios-venezuela-2027.ics"

    parser = argparse.ArgumentParser(description="Genera el archivo .ics de feriados bancarios 2027.")
    parser.add_argument("--output", type=Path, default=default_ics, help="Ruta de salida del archivo .ics")
    args = parser.parse_args()

    json_path = base_dir / "resources" / "feriados-2027.json"
    ics_path: Path = args.output

    holidays = json.loads(json_path.read_text(encoding="utf-8"))
    validate_holidays(holidays)
    ics_content = build_ics(holidays)
    ics_path.parent.mkdir(parents=True, exist_ok=True)
    ics_path.write_bytes(ics_content.encode("utf-8"))
    print(f"OK: {len(holidays)} feriados validados y escritos en {ics_path}")


if __name__ == "__main__":
    main()
