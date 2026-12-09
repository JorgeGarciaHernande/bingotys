-- Bingo de los GOTY: una sola tabla para todo el estado compartido.
-- Pégalo completo en Supabase → SQL Editor → Run.

create table if not exists public.estado (
  sala       text        not null,
  col        text        not null,
  id         text        not null,
  data       jsonb       not null,
  updated_at timestamptz not null default now(),
  primary key (sala, col, id)
);

alter table public.estado enable row level security;

-- Cualquiera con el link puede leer y escribir (es un juego entre amigos, sin login).
-- Los límites evitan que alguien meta basura enorme o colecciones inventadas.
drop policy if exists "goty leer" on public.estado;
create policy "goty leer" on public.estado
  for select to anon using (true);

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

-- Tiempo real: que los cambios lleguen al instante a todos.
do $$
begin
  alter publication supabase_realtime add table public.estado;
exception when duplicate_object then null;
end $$;
