-- Prohaoion Supabase starter schema
-- Run in Supabase SQL Editor. Review policies before production use.
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  display_name text not null,
  jlpt_level text not null default 'N5' check (jlpt_level in ('N5','N4','N3','N2','N1')),
  daily_new_goal integer not null default 15 check (daily_new_goal between 1 and 300),
  daily_review_goal integer not null default 30 check (daily_review_goal between 1 and 500),
  daily_minutes integer not null default 25,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create table if not exists public.vocabulary_progress (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  japanese text not null,
  meaning text not null,
  interval_days integer not null default 0,
  ease numeric not null default 2.3,
  repetitions integer not null default 0,
  due_date date not null default current_date,
  status text not null default 'new',
  correct_count integer not null default 0,
  wrong_count integer not null default 0,
  updated_at timestamptz not null default now(),
  unique(user_id, japanese)
);
create table if not exists public.daily_records (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  study_date date not null,
  new_words integer not null default 0,
  review_words integer not null default 0,
  answers integer not null default 0,
  correct_answers integer not null default 0,
  study_seconds integer not null default 0,
  points integer not null default 0,
  goal_completed boolean not null default false,
  unique(user_id, study_date)
);
alter table public.profiles enable row level security;
alter table public.vocabulary_progress enable row level security;
alter table public.daily_records enable row level security;
create policy "own profile select" on public.profiles for select using (auth.uid() = id);
create policy "own profile insert" on public.profiles for insert with check (auth.uid() = id);
create policy "own profile update" on public.profiles for update using (auth.uid() = id) with check (auth.uid() = id);
create policy "own vocabulary all" on public.vocabulary_progress for all using (auth.uid() = user_id) with check (auth.uid() = user_id);
create policy "own daily records all" on public.daily_records for all using (auth.uid() = user_id) with check (auth.uid() = user_id);


-- JLPT practice history. Frontend cloud sync is a later integration step.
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
create policy "own JLPT attempts" on public.jlpt_attempts for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);
