# Películas: prueba completa y año entre corchetes (29 dic 2026)

**Resultado:** las películas llegan a su carpeta, comprobado con un Transmission real de usar
y tirar (detalle en [`docs/pruebas.md`](../pruebas.md)). No se probó en el servidor: descartado por decisión del usuario.

**Fallo:** `Dune [2021] [1080p]` se quedaba con lo demás. **Causa:** `name_parser` descarta lo
que va entre corchetes, también el año. **Arreglo:** en `movie_fields`, un único año entre
corchetes se lee como `(2021)`, salvo que ya haya uno entre paréntesis.

**Trampa:** hacerlo solo cuando no se encontraba año fallaba con `Blade Runner 2049 [2017]`,
que tomaba 2049 como año.

**Visto y sin tocar:** si el gestor no puede escribir en la carpeta de películas, el bot dice
«Añadido» y el torrent queda después en error («Permission denied»): Transmission no lo
rechaza al añadirlo.
