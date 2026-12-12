
import sqlite3
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

from twin_backend.storage.storage import DB_PATH


def _fetch_records(conn, table, device_id, start_utc, end_utc):
    """Fetch records within a reporting day."""

    query = f"""
        SELECT *
        FROM {table}
        WHERE device_id = ?
          AND timestamp_utc >= ?
          AND timestamp_utc < ?
        ORDER BY timestamp_utc ASC, id ASC
    """

    rows = conn.execute(
        query,
        (device_id, start_utc, end_utc)
    ).fetchall()

    return [dict(row) for row in rows]


def generate_daily_summary(
    report_date,
    device_id="hive-01",
    timezone_name="UTC"
):
    """
    Generate a daily summary from stored beehive data.

    report_date: date object or YYYY-MM-DD string.
    timezone_name: reporting timezone, e.g. UTC or Africa/Cairo.
    """

    if isinstance(report_date, str):
        report_date = date.fromisoformat(report_date)

    if not isinstance(report_date, date):
        raise ValueError("report_date must be a date or YYYY-MM-DD string")

    tz = ZoneInfo(timezone_name)

    local_start = datetime.combine(
        report_date, time.min, tzinfo=tz
    )
    local_end = datetime.combine(
        report_date + timedelta(days=1), time.min, tzinfo=tz
    )

    start_utc = local_start.astimezone(timezone.utc)
    end_utc = local_end.astimezone(timezone.utc)

    start_text = start_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    end_text = end_utc.strftime("%Y-%m-%dT%H:%M:%SZ")

    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row

        telemetry = _fetch_records(
            conn, "telemetry_readings",
            device_id, start_text, end_text
        )

        assessments = _fetch_records(
            conn, "health_assessments",
            device_id, start_text, end_text
        )

        alerts = _fetch_records(
            conn, "alerts",
            device_id, start_text, end_text
        )

        actuator_events = _fetch_records(
            conn, "actuator_states",
            device_id, start_text, end_text
        )

    temperatures = [r["temperature_c"] for r in telemetry]
    humidities = [r["humidity_pct"] for r in telemetry]
    weights = [r["weight_kg"] for r in telemetry]

    def calculate_stats(values):
        if not values:
            return {
                "average": None,
                "minimum": None,
                "maximum": None
            }

        return {
            "average": round(sum(values) / len(values), 2),
            "minimum": min(values),
            "maximum": max(values)
        }

    weight_summary = {
        "start": weights[0] if weights else None,
        "end": weights[-1] if weights else None,
        "change": (
            round(weights[-1] - weights[0], 2)
            if len(weights) >= 2 else None
        )
    }

    latest_assessment = (
        assessments[-1] if assessments else None
    )

    return {
        "report_date": report_date.isoformat(),
        "timezone": timezone_name,
        "device_id": device_id,
        "generated_at_utc": datetime.now(
            timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ"),

        "data_status": "SIMULATED / DEMONSTRATION DATA",
        "assessment_note": (
            "Health index and swarming risk are experimental "
            "heuristics, not scientifically validated standards."
        ),

        "telemetry": {
            "readings_count": len(telemetry),
            "temperature_c": calculate_stats(temperatures),
            "humidity_pct": calculate_stats(humidities),
            "weight_kg": weight_summary
        },

        "latest_assessment": latest_assessment,
        "alerts": alerts,
        "actuator_events": actuator_events
    }

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether
)


def export_daily_report_pdf(summary, output_dir=None):
    """Export a daily summary as a formatted PDF report."""

    if output_dir is None:
        output_dir = Path(__file__).resolve().parent / "generated"

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    report_date = summary["report_date"]
    device_id = summary["device_id"]

    filename = f"daily_report_{device_id}_{report_date}.pdf"
    output_path = output_dir / filename

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=1.7 * cm,
        leftMargin=1.7 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        fontSize=20,
        spaceAfter=8
    )

    section_style = ParagraphStyle(
        "SectionTitle",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#17365D"),
        spaceBefore=12,
        spaceAfter=6
    )

    normal_style = styles["BodyText"]

    story = []

    def add_section(title):
        story.append(Paragraph(escape(title), section_style))

    def add_table(rows, widths=None):
        table = Table(
            rows,
            colWidths=widths,
            repeatRows=1
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#17365D")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 1), (-1, -1),
             colors.HexColor("#F3F6FA")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("PADDING", (0, 0), (-1, -1), 7),
        ]))

        story.append(table)
        story.append(Spacer(1, 8))

    def display(value):
        return "N/A" if value is None else str(value)

    # Header
    story.append(Paragraph("SMART BEEHIVE DAILY REPORT", title_style))
    story.append(Paragraph(
        f"Date: {escape(report_date)} | "
        f"Device: {escape(device_id)}",
        ParagraphStyle(
            "Subtitle",
            parent=normal_style,
            alignment=TA_CENTER
        )
    ))
    story.append(Spacer(1, 12))

    # Data notice
    story.append(Paragraph(
        f"<b>Data Status:</b> {escape(summary['data_status'])}",
        normal_style
    ))
    story.append(Paragraph(
        escape(summary["assessment_note"]),
        normal_style
    ))

    # Telemetry
    telemetry = summary["telemetry"]

    add_section("1. Environmental Readings")

    add_table([
        ["Metric", "Average", "Minimum", "Maximum"],
        [
            "Temperature (C)",
            display(telemetry["temperature_c"]["average"]),
            display(telemetry["temperature_c"]["minimum"]),
            display(telemetry["temperature_c"]["maximum"])
        ],
        [
            "Humidity (%)",
            display(telemetry["humidity_pct"]["average"]),
            display(telemetry["humidity_pct"]["minimum"]),
            display(telemetry["humidity_pct"]["maximum"])
        ]
    ])

    story.append(Paragraph(
        f"Total telemetry readings: "
        f"{telemetry['readings_count']}",
        normal_style
    ))

    # Weight
    add_section("2. Hive Weight")

    weight = telemetry["weight_kg"]

    add_table([
        ["Starting Weight (kg)", "Ending Weight (kg)", "Change (kg)"],
        [
            display(weight["start"]),
            display(weight["end"]),
            display(weight["change"])
        ]
    ])

    # Health assessment
    add_section("3. Latest Health Assessment")

    assessment = summary["latest_assessment"]

    if assessment:
        add_table([
            ["Health Index", "Colony Status", "Swarming Risk"],
            [
                display(assessment["health_index"]),
                display(assessment["colony_status"]),
                display(assessment["swarming_risk"])
            ]
        ])

        story.append(Paragraph(
            f"<b>Summary:</b> "
            f"{escape(display(assessment['summary']))}",
            normal_style
        ))
    else:
        story.append(Paragraph(
            "No health assessment recorded for this day.",
            normal_style
        ))

    # Alerts
    add_section("4. Alerts")

    alerts = summary["alerts"]

    if alerts:
        alert_rows = [
            ["Time (UTC)", "Severity", "Type", "Message", "Acknowledged"]
        ]

        for alert in alerts:
            alert_rows.append([
                display(alert["timestamp_utc"]),
                display(alert["severity"]),
                display(alert["alert_type"]),
                Paragraph(escape(display(alert["message"])), normal_style),
                "Yes" if alert["acknowledged"] else "No"
            ])

        add_table(alert_rows, widths=[
            3.2 * cm, 2 * cm, 2.7 * cm, 5.2 * cm, 2.2 * cm
        ])
    else:
        story.append(Paragraph(
            "No alerts recorded for this day.",
            normal_style
        ))

    # Actuator events
    add_section("5. Actuator Events")

    events = summary["actuator_events"]

    if events:
        event_rows = [
            ["Time (UTC)", "Fan", "LED", "Command ID"]
        ]

        for event in events:
            event_rows.append([
                display(event["timestamp_utc"]),
                display(event["fan_state"]),
                display(event["led_state"]),
                display(event["command_id"])
            ])

        add_table(event_rows)
    else:
        story.append(Paragraph(
            "No actuator events recorded for this day.",
            normal_style
        ))

    # Footer information
    story.append(Spacer(1, 15))
    story.append(Paragraph(
        f"Generated at UTC: {escape(summary['generated_at_utc'])}",
        normal_style
    ))
    story.append(Paragraph(
        "This report contains demonstration data. "
        "Health and swarming indicators are experimental "
        "and must not be treated as scientifically validated diagnoses.",
        normal_style
    ))

    doc.build(story)

    return str(output_path)
