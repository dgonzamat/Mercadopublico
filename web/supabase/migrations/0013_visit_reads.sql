-- Lecturas: visitas que se quedaron 10 segundos o más (proyecto `uap-codex`).
--
-- Por qué existe (24 dic 2026, decisión del dueño): `increment_visit` cuenta a
-- quien pasa 2,5 s o interactúa, así que no distingue a quien lee. Google
-- Analytics sí mide el tiempo, pero solo de quien acepta las cookies: en 28 días
-- vio 14 sesiones desde DuckDuckGo y Bing, y este contador unas 82 visitas.
--
-- Una lectura es siempre una visita ya contada: solo suma si esta IP hasheada
-- tiene hoy una fila con visita en `visit_dedup`, y una sola vez. Hereda así
-- todo el gate de la visita (bots, dueño exento, una por IP y día) sin tocar
-- `_tracking_allowed`. Quien vuelve otro día (UTC) sin visita nueva no suma.
-- No se guarda el tiempo, la página ni la IP: solo día, país y dominio de origen.

alter table public.visit_dedup add column if not exists read_done boolean not null default false;

create table if not exists public.visits_reads_daily (
  day     date   not null default current_date,
  country text   not null,
  domain  text   not null,
  count   bigint not null default 0,
  primary key (day, country, domain)
);

-- Sin policy de lectura: el cruce país × origen no se publica fila a fila; el
-- total, los países y los orígenes salen por separado en `visits_reads_agg`.
alter table public.visits_reads_daily enable row level security;
revoke all on table public.visits_reads_daily from anon, authenticated;

create or replace function public.increment_read(ref text default null)
returns void
language plpgsql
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
    return;
  end;

  -- Misma IP y mismo hash que `_tracking_allowed`: si allí cambia, cambia aquí.
  ip := trim(split_part(coalesce(hdrs->>'x-forwarded-for', hdrs->>'x-real-ip', ''), ',', 1));
  if ip = '' then
    return;
  end if;
  select salt into s from tracking_salt where id = 1;

  update visit_dedup
    set read_done = true
    where day = current_date
      and ip_hash = encode(extensions.digest(ip || '|' || s || '|' || current_date::text, 'sha256'), 'hex')
      and visits > 0
      and not read_done;
  if not found then
    return;
  end if;

  insert into visits_reads_daily as r (day, country, domain, count)
  values (current_date, coalesce(public._request_country(), 'XX'), public._referrer_domain(ref), 1)
  on conflict (day, country, domain) do update
    set count = r.count + 1;
end;
$$;

revoke all on function public.increment_read(text) from public;
grant execute on function public.increment_read(text) to anon, authenticated;

-- kind: 'day' | 'country' | 'domain'; la suma de cada uno es el total.
create or replace function public.visits_reads_agg(p_since date default null)
returns table(kind text, key text, count bigint)
language sql
stable
security definer
set search_path = public
as $$
  with r as (
    select * from public.visits_reads_daily where p_since is null or day >= p_since
  )
  select 'day', day::text, sum(count)::bigint from r group by day
  union all
  select 'country', country, sum(count)::bigint from r group by country
  union all
  select 'domain', domain, sum(count)::bigint from r group by domain
$$;

revoke all on function public.visits_reads_agg(date) from public;
grant execute on function public.visits_reads_agg(date) to anon, authenticated;

notify pgrst, 'reload schema';
