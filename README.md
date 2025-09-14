# Instagram Follow Checker

Este proyecto es un script en Python que permite analizar los archivos JSON de **seguidores** y **seguidos** exportados desde Instagram. El objetivo es identificar las diferencias entre ambas listas y generar estadísticas básicas, además de un archivo de salida con los resultados.

## Funcionalidad

El script realiza las siguientes operaciones:

- Calcula el número total de seguidores y el número total de cuentas a las que sigues.
- Identifica las cuentas que **no te siguen de vuelta** (personas a las que sigues, pero que no te siguen).
- Identifica las cuentas que **no sigues de vuelta** (personas que te siguen, pero que tú no sigues).
- Genera un archivo de salida en formato **JSON** con todas las estadísticas y listas.

## Requisitos

- Python 3.7 o superior.
- Archivos JSON exportados desde Instagram:
  - `followers_1.json`: contiene la lista de seguidores.
  - `following.json`: contiene la lista de cuentas seguidas.

Estos archivos se pueden obtener desde la opción **"Descargar tu información"** en la configuración de privacidad de Instagram. Una vez generados, deben colocarse en la carpeta `data/` del proyecto.

## Uso

1. Clona o descarga este repositorio.
2. Coloca los archivos `followers_1.json` y `following.json` en la carpeta `data/`.
3. Ejecuta el script desde la terminal:

   ```bash
   python main.py
   ```

5. Una vez finalizado, se mostrará en consola un resumen con las estadísticas principales y dos listados:
   - Usuarios que sigues y no te siguen de vuelta.
   - Usuarios que te siguen y que no sigues de vuelta.

6. Además, se generará un archivo `output.json` en la carpeta principal con toda la información procesada.

## Ejemplo de salida en consola

```
Estadísticas:
- Seguidores: 120
- Siguiendo: 150
- No te siguen de vuelta: 45
- Te siguen y no sigues: 15

Gente que sigues y no te sigue:
- usuario1
- usuario2

Gente que te sigue y no sigues:
- usuarioX
- usuarioY
```

## Ejemplo de archivo `output.json`

```json
{
    "stats": {
        "total_followers": 120,
        "total_following": 150,
        "not_following_back_count": 45,
        "followers_not_followed_count": 15
    },
    "not_following_back": [
        "usuario1",
        "usuario2"
    ],
    "followers_not_followed": [
        "usuarioX",
        "usuarioY"
    ]
}
```

## Estructura del proyecto

```
.
├── data/
│   ├── followers_1.json
│   └── following.json
├── main.py
├── output.json
└── README.md
```
