-- Incremental migration for an existing Prohaoion Supabase project.
create table if not exists public.jlpt_attempts (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  jlpt_level text not null check (jlpt_level in ('N5','N4','N3','N2','N1')),
  section text not null check (section in ('all','vocab','grammar','reading','listening')),
  attempt_mode text not null check (attempt_mode in ('practice','mock','mistakes')),
  correct_count integer not null default 0 check (correct_count >= 0),
  total_count integer not null default 0 check (total_count >= 0),
  answer_details jsonb not null default '[]'::jsonb,
  created_at timestamptz not null default now(),
  check (correct_count <= total_count)
);
alter table public.jlpt_attempts enable row level security;
drop policy if exists "own JLPT attempts" on public.jlpt_attempts;
create policy "own JLPT attempts" on public.jlpt_attempts for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);
