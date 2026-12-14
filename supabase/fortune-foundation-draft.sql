-- MANEEKO loyalty foundation. Review before applying. No existing order tables modified.
begin;
create table public.fortune_members (
 id uuid primary key default gen_random_uuid(), user_id uuid not null references auth.users(id),
 programme text not null check(programme in ('retail','business')),
 created_at timestamptz not null default now(), unique(user_id,programme)
);
create table public.fortune_rules (
 programme text primary key check(programme in ('retail','business')),
 min_packs integer not null check(min_packs>0), min_subtotal numeric not null check(min_subtotal>=0),
 units_per_stamp integer not null check(units_per_stamp>0), stamps_per_reward integer not null check(stamps_per_reward>0),
 voucher_value numeric not null check(voucher_value>=0), free_packs integer not null check(free_packs>=0), redemption_min_subtotal numeric not null check(redemption_min_subtotal>=0)
);
insert into public.fortune_rules values ('retail',2,350,1,10,75,0,500),('business',10,0,10,10,0,2,0);
create table public.fortune_credits (
 id uuid primary key default gen_random_uuid(), member_id uuid not null references public.fortune_members(id),
 order_ref text not null unique, paid_packs integer not null check(paid_packs>0),
 eligible_subtotal numeric not null check(eligible_subtotal>=0), units integer not null check(units>0),
 created_at timestamptz not null default now(), reversed_at timestamptz
);
create table public.fortune_redemptions (
 id uuid primary key default gen_random_uuid(), member_id uuid not null references public.fortune_members(id),
 order_ref text not null unique, voucher_value numeric not null check(voucher_value>=0), free_packs integer not null check(free_packs>=0),
 created_at timestamptz not null default now(), reversed_at timestamptz
);
create index on public.fortune_credits(member_id);
create index on public.fortune_redemptions(member_id);
alter table public.fortune_members enable row level security;
alter table public.fortune_rules enable row level security;
alter table public.fortune_credits enable row level security;
alter table public.fortune_redemptions enable row level security;
revoke all on public.fortune_members,public.fortune_rules,public.fortune_credits,public.fortune_redemptions from public,anon,authenticated;
grant select on public.fortune_members,public.fortune_rules,public.fortune_credits,public.fortune_redemptions to authenticated;
grant select,insert,update on public.fortune_members,public.fortune_rules,public.fortune_credits,public.fortune_redemptions to service_role;
create policy fortune_member_read on public.fortune_members for select to authenticated using(user_id=(select auth.uid()));
create policy fortune_rules_read on public.fortune_rules for select to authenticated using(true);
create policy fortune_credit_read on public.fortune_credits for select to authenticated using(exists(select 1 from public.fortune_members m where m.id=member_id and m.user_id=(select auth.uid())));
create policy fortune_redemption_read on public.fortune_redemptions for select to authenticated using(exists(select 1 from public.fortune_members m where m.id=member_id and m.user_id=(select auth.uid())));
commit;
-- Deliberately no public write RPCs or order triggers. Add verified order adapter and transactional redemption before enabling production.
