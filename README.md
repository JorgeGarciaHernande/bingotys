# Bingo de los GOTY

Bingo en vivo, quiniela y apuestas de "más o menos" para ver The Game Awards 2026 con amigos. Página estática (GitHub Pages) con Supabase para guardar y sincronizar en tiempo real.

## Puesta en marcha

1. **Supabase**: crea un proyecto gratis en supabase.com, abre *SQL Editor*, pega `supabase.sql` y dale *Run*.
2. **Llaves**: en *Project Settings → API* copia la *Project URL* y la *anon public key* y pégalas en `config.js`.
3. **GitHub Pages**: en el repo, *Settings → Pages → Deploy from a branch → main / (root)*. En un minuto queda en `https://<usuario>.github.io/<repo>/`.

## Salas

Cada grupo juega en su propia sala agregando `?sala=nombre` al link, por ejemplo `.../?sala=primos`. El botón "Copiar link de la sala" copia el link de la sala actual.

## Notas

- No hay email: cada quien entra con apodo + PIN de 4 dígitos por sala. Con el mismo apodo y PIN se recupera el cartón, la dorada y las apuestas en cualquier navegador o celular. El navegador recuerda la sesión, así que el PIN solo se pide al cambiar de dispositivo.
- El PIN se guarda cifrado (SHA-256), pero con 4 dígitos no es seguridad real: es para que nadie use tu apodo por accidente.
- Cualquiera con el link puede marcar casillas del bingo.
- Modo anfitrión: el primero que lo prende en una sala elige el PIN de anfitrión de esa sala. Solo quien sepa ese PIN puede anunciar ganadores, marcar resultados de más o menos y cerrar o reabrir las apuestas. Cada sala tiene el suyo.
- ¿Olvidaste el PIN de anfitrión? En Supabase → Table Editor → estado, borra la fila con col = ganadores e id = _admin de tu sala, y el siguiente que prenda el modo elige uno nuevo.
- La anon key es pública por diseño; nunca subas la `service_role` key.

## Maratón de videojuegos

`maraton.html` es una trivia por turnos para 2 a 7 jugadores en la misma sala (mismo apodo y PIN que el bingo). Necesita correr una vez `maraton-migracion.sql` en Supabase. Las preguntas viven en `preguntas.json`; para editarlas, cambia `tools/build_preguntas.py` y córrelo con `python3 tools/build_preguntas.py`.

La partida la conduce el dispositivo del anfitrión: si lo cierra, el juego se pausa hasta que vuelva o que otro anfitrión use "Tomar el control".
