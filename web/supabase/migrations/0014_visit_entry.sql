-- Página de entrada, dispositivo y lectura de cada visita (proyecto `uap-codex`).
--
-- Por qué existe (27 dic 2026, decisión del dueño): el contador sabía cuántas
-- visitas terminan en lectura, pero no qué ficha se leyó ni desde dónde. Guarda
-- solo sumas por día: ni IP, ni navegador, ni identificador.
--
-- La página y el dispositivo quedan en `visit_dedup` (se borra a los 2 días) para
-- que la lectura se sume a la misma fila que abrió la visita. Los requisitos de
-- visita y de lectura no cambian (migraciones 0005 y 0013). Los dos parámetros
-- nuevos son opcionales: un cliente con la versión vieja en caché cuenta igual.

alter table public.visit_dedup add column if not exists entry_path text;
alter table public.visit_dedup add column if not exists device text;
alter table public.visit_dedup add column if not exists entry_domain text;

create table if not exists public.visits_entry_daily (
  day    date   not null default current_date,
  path   text   not null,
  device text   not null check (device in ('movil', 'pc', 'otro')),
  domain text   not null,
  visits bigint not null default 0,
  reads  bigint not null default 0,
  primary key (day, path, device, domain)
);
-- Sin policy de lectura: el cruce fila a fila no se publica, solo las sumas.
alter table public.visits_entry_daily enable row level security;
revoke all on table public.visits_entry_daily from anon, authenticated;

-- Hash de la IP de la petición, igual que en `_tracking_allowed` y `increment_read`.
create or replace function public._request_ip_hash()
returns text
language plpgsql
stable
security definer
set search_path = public
as $$
declare
  hdrs json;
  ip   text;
  s    text;
begin
  begin
    hdrs := current_setting('request.headers', true)::json;
  exception when others then
    return null;
  end;
  ip := trim(split_part(coalesce(hdrs->>'x-forwarded-for', hdrs->>'x-real-ip', ''), ',', 1));
  if ip = '' then
    return null;
  end if;
  select salt into s from tracking_salt where id = 1;
  return encode(extensions.digest(ip || '|' || s || '|' || current_date::text, 'sha256'), 'hex');
end;
$$;
revoke all on function public._request_ip_hash() from public;
revoke execute on function public._request_ip_hash() from anon, authenticated;

drop function if exists public.increment_visit(text, text);

create or replace function public.increment_visit(
  cc text, ref text default null, entry text default null, dev text default null
)
returns void
language plpgsql
security definer
set search_path = public
as $$
declare
  code text := upper(coalesce(cc, 'XX'));
  p    text;
  dv   text;
  dom  text;
begin
  if not public._tracking_allowed('visit') then
    return;
  end if;

  if code !~ '^[A-Z]{2}$' then
    code := 'XX';
  end if;
  code := coalesce(public._request_country(), code);

  insert into public.visits_by_country as v (country, count, updated_at)
  values (code, 1, now())
  on conflict (country) do update
    set count = v.count + 1,
        updated_at = now();

  insert into public.visits_daily as d (day, country, count)
  values (current_date, code, 1)
  on conflict (day, country) do update
    set count = d.count + 1;

  if ref is not null then
    insert into public.visits_referrer_daily as r (day, domain, count)
    values (current_date, public._referrer_domain(ref), 1)
    on conflict (day, domain) do update
      set count = r.count + 1;
  end if;

  -- Misma forma de ruta que la migración 0012.
  p := regexp_replace(split_part(split_part(coalesce(entry, ''), '?', 1), '#', 1), '(.)/+$', '\1');
  if length(p) <= 120 and (p = '/' or p ~ '^(/[a-z0-9_.-]+)+$') then
    dv  := case when dev in ('movil', 'pc') then dev else 'otro' end;
    dom := public._referrer_domain(ref);

    insert into public.visits_entry_daily as e (day, path, device, domain, visits)
    values (current_date, p, dv, dom, 1)
    on conflict (day, path, device, domain) do update
      set visits = e.visits + 1;

    update public.visit_dedup
      set entry_path = p, device = dv, entry_domain = dom
      where day = current_date and ip_hash = public._request_ip_hash();
  end if;
end;
$$;
revoke all on function public.increment_visit(text, text, text, text) from public;
grant execute on function public.increment_visit(text, text, text, text) to anon, authenticated;

create or replace function public.increment_read(ref text default null)
returns void
language plpgsql
security definer
set search_path = public
as $$
declare
  row_ visit_dedup%rowtype;
begin
  update visit_dedup
    set read_done = true
    where day = current_date
      and ip_hash = public._request_ip_hash()
      and visits > 0
      and not read_done
    returning * into row_;
  if not found then
    return;
  end if;

  insert into visits_reads_daily as r (day, country, domain, count)
  values (current_date, coalesce(public._request_country(), 'XX'), public._referrer_domain(ref), 1)
  on conflict (day, country, domain) do update
    set count = r.count + 1;

  update visits_entry_daily
    set reads = reads + 1
    where day = current_date and path = row_.entry_path
      and device = row_.device and domain = row_.entry_domain;
end;
$$;

-- kind: 'path' | 'device' | 'domain'; cada uno suma el total por su cuenta.
create or replace function public.visits_entry_agg(p_since date default null)
returns table(kind text, key text, visits bigint, reads bigint)
language sql
stable
security definer
set search_path = public
as $$
  with e as (
    select * from public.visits_entry_daily where p_since is null or day >= p_since
  )
  select 'path', path, sum(visits)::bigint, sum(reads)::bigint from e group by path
  union all
  select 'device', device, sum(visits)::bigint, sum(reads)::bigint from e group by device
  union all
  select 'domain', domain, sum(visits)::bigint, sum(reads)::bigint from e group by domain
$$;
revoke all on function public.visits_entry_agg(date) from public;
grant execute on function public.visits_entry_agg(date) to anon, authenticated;

notify pgrst, 'reload schema';
