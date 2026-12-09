-- Maratón GOTY: permitir guardar las partidas. Pégalo en Supabase → SQL Editor → Run.
drop policy if exists "goty insertar" on public.estado;
create policy "goty insertar" on public.estado
  for insert to anon
  with check (
    char_length(sala) between 1 and 40
    and char_length(id) <= 64
    and (
      (col in ('eventos', 'jugadores', 'ganadores', 'omres') and pg_column_size(data) < 4000)
      or (col = 'fotos' and pg_column_size(data) < 24000)
      or (col = 'maraton' and pg_column_size(data) < 16000)
    )
  );

drop policy if exists "goty actualizar" on public.estado;
create policy "goty actualizar" on public.estado
  for update to anon
  using (true)
  with check (
    char_length(sala) between 1 and 40
    and char_length(id) <= 64
    and (
      (col in ('eventos', 'jugadores', 'ganadores', 'omres') and pg_column_size(data) < 4000)
      or (col = 'fotos' and pg_column_size(data) < 24000)
      or (col = 'maraton' and pg_column_size(data) < 16000)
    )
  );
