-- Contador de páginas: solo se guardan rutas con forma de ruta del sitio
-- (revisión de seguridad, 19 dic 2026).
--
-- `increment_page` aceptaba cualquier texto de hasta 200 caracteres, y el panel
-- público de /visitantes lo muestra en «páginas más vistas». Con la clave
-- pública cualquiera podía meter ahí frases arbitrarias (el filtro de bots mira
-- el user-agent, que elige quien llama). Se vio en los datos: 3 de 1.687 rutas
-- eran restos de texto pegado a una URL («/cases/[nuremberg-1561»,
-- «…-2026/);», «… | Fits the 'foreign aircraft' angle»).
--
-- Ahora la ruta, ya normalizada, debe ser segmentos de minúsculas, dígitos y
-- `_ . -` separados por una sola `/`, con 120 caracteres como máximo (la más
-- larga registrada tenía 75). Las 1.684 rutas legítimas cumplen la forma; las
-- 404 con forma de ruta se siguen
-- contando. Una ruta rechazada se descarta antes del gate, así que no gasta el
-- tope diario de páginas de esa IP. No impide inventar una ruta con forma de
-- slug: solo quita espacios, comillas, signos y longitud.

create or replace function public.increment_page(p text)
returns void
language plpgsql
security definer
set search_path = public
as $$
declare
  norm text := split_part(split_part(coalesce(p, '/'), '?', 1), '#', 1);
begin
  if norm = '' then norm := '/'; end if;
  if left(norm, 1) <> '/' then norm := '/' || norm; end if;
  if length(norm) > 1 then
    norm := regexp_replace(norm, '/+$', '');
    if norm = '' then norm := '/'; end if;
  end if;

  if length(norm) > 120 or not (norm = '/' or norm ~ '^(/[a-z0-9_.-]+)+$') then
    return;
  end if;

  if not public._tracking_allowed('page') then
    return;
  end if;

  insert into public.visits_by_path as v (path, count, updated_at)
  values (norm, 1, now())
  on conflict (path) do update
    set count = v.count + 1,
        updated_at = now();

  insert into public.visits_pages_daily as d (day, path, count)
  values (current_date, norm, 1)
  on conflict (day, path) do update
    set count = d.count + 1;
end;
$$;

revoke all on function public.increment_page(text) from public;
grant execute on function public.increment_page(text) to anon, authenticated;
