# Mi diccionario automotor

Página estática para autos.nallib.ar. **Todo el texto está en `diccionario.md`**: lo editás
a mano y la página lo lee al abrirse (no hay que compilar nada).

## Cómo se escribe

```
#Hatchback                ← tipo de auto
Texto de la definición.   ← línea en blanco = párrafo nuevo

img[gol-trend.jpg]        ← imagen guardada en imagenes/
>Volkswagen Gol Trend     ← pie de la imagen (línea siguiente)

##HotHatch                ← subtipo (queda debajo del último #)
```

También funciona la imagen en formato markdown estándar: `![texto](gol-trend.jpg)`.
`**negrita**` y `*cursiva*` andan dentro del texto. Lo que esté entre `<!--` y `-->` no se muestra.

## Fotos nuevas

Poné la foto (jpg, png, avif, lo que sea) en `originales/` y corré `./fotos.sh`: deja en `imagenes/`
una versión `.webp` liviana con el mismo nombre en minúsculas. Después la usás con `img[nombre.webp]`.
`originales/` no se sube a GitHub.

## Ver los cambios en la compu

```bash
./serve.sh        # y abrí http://localhost:8010
```

(Abrir `index.html` con doble click no anda: el navegador no deja leer el `.md` así.)

## Publicar (como cumple.nallib.ar)

`CNAME` ya dice `autos.nallib.ar`. Falta: repo en GitHub con esta carpeta y Pages activado
desde `main` / raíz, y en Cloudflare un registro CNAME `autos` → `vanafa.github.io` sin proxy.
