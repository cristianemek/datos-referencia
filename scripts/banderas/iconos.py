from build_csv import validate
from comun import BUILD, HERE, PAISES, fail_if, read_csv, write_csv

SOURCE = HERE / "node_modules" / "country-flag-icons" / "3x2"
OUTPUT = BUILD / "paises_iconos.csv"
HEADER = ["code", "flag_icon_svg"]
SAME_FLAG_AS = {"BQ": "NL", "XI": "GB"}


def icon_for(code: str) -> tuple[str, list[str]]:
    path = SOURCE / f"{SAME_FLAG_AS.get(code, code)}.svg"
    if not path.exists():
        return "", [f"{code}: no está en country-flag-icons"]
    svg = path.read_text(encoding="utf-8")
    return svg, [f"{code}: {issue}" for issue in validate(svg)]


def main() -> None:
    if not SOURCE.is_dir():
        raise SystemExit("Falta country-flag-icons: ejecuta `npm ci` en scripts/banderas")
    icons = {country["code"]: icon_for(country["code"]) for country in read_csv(PAISES)}
    fail_if([problem for _, problems in icons.values() for problem in problems], "Iconos de bandera que no pasan la validación")
    write_csv(OUTPUT, HEADER, [{"code": code, "flag_icon_svg": svg} for code, (svg, _) in icons.items()])


if __name__ == "__main__":
    main()
