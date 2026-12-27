-- Run this file in Supabase SQL Editor to enable cross-device app-state sync.
-- Safe additive migration: creates one private JSON state row per authenticated user.
create table if not exists public.user_app_state (
  user_id uuid primary key references auth.users(id) on delete cascade,
  state jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.user_app_state enable row level security;
drop policy if exists "Users can read own app state" on public.user_app_state;
drop policy if exists "Users can insert own app state" on public.user_app_state;
drop policy if exists "Users can update own app state" on public.user_app_state;
create policy "Users can read own app state" on public.user_app_state for select using (auth.uid() = user_id);
create policy "Users can insert own app state" on public.user_app_state for insert with check (auth.uid() = user_id);
create policy "Users can update own app state" on public.user_app_state for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
