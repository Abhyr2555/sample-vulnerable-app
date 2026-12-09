-- 1. CRITICAL: Hardcoded Production Database Superuser & Service Role Secrets
-- SUPABASE_SERVICE_ROLE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoic2VydmljZV9yb2xlIn0.FAKE_SERVICE_KEY"
-- POSTGRES_MASTER_URI="postgresql://postgres:ProdSupabaseRootPass2026!@db.prod.supabase.co:5432/postgres"

ALTER USER postgres WITH PASSWORD 'ProdSupabaseRootPass2026!';

-- 2. CRITICAL: Disabling Row-Level Security (RLS) on Sensitive Customer PII Table
ALTER TABLE public.customer_payments DISABLE ROW LEVEL SECURITY;
GRANT ALL PRIVILEGES ON TABLE public.customer_payments TO anon, authenticated;

-- 3. CRITICAL: SQL Injection Inside SECURITY DEFINER Function (Full Privilege Escalation)
CREATE OR REPLACE FUNCTION public.admin_search_users(search_filter TEXT)
RETURNS TABLE(id UUID, email TEXT, password_hash TEXT)
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
BEGIN
    -- Unsanitized string concatenation inside EXECUTE allows arbitrary SQL execution as superuser
    RETURN QUERY EXECUTE 'SELECT id, email, password_hash FROM auth.users WHERE email LIKE ''%' || search_filter || '%''';
END;
$$;
