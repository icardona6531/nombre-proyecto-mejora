import csv
from collections import defaultdict
from pathlib import Path


def calcular_promedio_por_estacion(archivo: Path) -> dict[str, float]:
    tiempos_por_estacion: dict[str, list[float]] = defaultdict(list)

    with archivo.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for fila in reader:
            fila = {clave.strip(): valor.strip() for clave, valor in fila.items()}
            estacion = fila["estacion"]
            tiempo = float(fila["tiempo_seg"])
            tiempos_por_estacion[estacion].append(tiempo)

    return {
        estacion: sum(tiempos) / len(tiempos)
        for estacion, tiempos in tiempos_por_estacion.items()
    }


def main() -> None:
    archivo = Path("datos/tiempos.csv")
    promedios = calcular_promedio_por_estacion(archivo)

    print("Tiempo promedio por estación (segundos):")
    for estacion in sorted(promedios, key=int):
        print(f"  Estación {estacion}: {promedios[estacion]:.2f} s")


if __name__ == "__main__":
    main()
