-- Pandao : à coller dans Supabase > SQL Editor, puis « Run ».
-- Une ligne de progression par utilisateur, visible seulement par lui.
create table if not exists public.progress (
  user_id uuid primary key references auth.users(id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.progress enable row level security;
drop policy if exists "progression perso" on public.progress;
create policy "progression perso" on public.progress
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- Suppression du compte depuis l'app (exigée par Apple et Google).
create or replace function public.delete_user() returns void
language sql security definer set search_path = public as $$
  delete from auth.users where id = auth.uid();
$$;
revoke all on function public.delete_user() from public, anon;
grant execute on function public.delete_user() to authenticated;
