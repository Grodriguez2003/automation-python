from pathlib import Path

def main():
    input_file = Path("data.txt")
    output_file = Path("report.txt")

    if not input_file.exists():
        print("No existe data.txt")
        return

    lines = input_file.read_text().splitlines()
    total_lines = len(lines)
    total_chars = sum(len(line) for line in lines)

    report = (
        f"Reporte automático\n"
        f"-------------------\n"
        f"Líneas: {total_lines}\n"
        f"Caracteres: {total_chars}\n"
    )

    output_file.write_text(report)
    print("Reporte generado")

if __name__ == "__main__":
    main()
