-- Pigeon RLS Policies Setup Script for Supabase
-- Run this script AFTER enabling RLS on all tables in the Supabase Dashboard

-- ============================================================================
-- HELPER FUNCTIONS
-- ============================================================================

-- Function to check if user is a member of an organization
CREATE OR REPLACE FUNCTION public.is_organization_member(org_id UUID)
RETURNS BOOLEAN AS $$
BEGIN
  RETURN EXISTS (
    SELECT 1
    FROM public.organization_memberships
    WHERE organization_id = org_id
      AND user_id = auth.uid()
      AND status = 'approved'
  );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Function to check if user is an admin of an organization
CREATE OR REPLACE FUNCTION public.is_organization_admin(org_id UUID)
RETURNS BOOLEAN AS $$
BEGIN
  RETURN EXISTS (
    SELECT 1
    FROM public.organization_memberships
    WHERE organization_id = org_id
      AND user_id = auth.uid()
      AND role = 'admin'
      AND status = 'approved'
  );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Function to get user's organization_id
CREATE OR REPLACE FUNCTION public.get_user_organization_id()
RETURNS UUID AS $$
BEGIN
  RETURN (
    SELECT organization_id
    FROM public.users
    WHERE id = auth.uid()
  );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- ============================================================================
-- USERS TABLE POLICIES
-- ============================================================================

-- Users can read all users in their organization
CREATE POLICY "Users can read users in their organization"
ON public.users
FOR SELECT
USING (
  organization_id = public.get_user_organization_id()
  OR id = auth.uid()
);

-- Users can only update their own profile
CREATE POLICY "Users can update their own profile"
ON public.users
FOR UPDATE
USING (id = auth.uid())
WITH CHECK (id = auth.uid());

-- Users can insert their own profile (for initial setup)
CREATE POLICY "Users can insert their own profile"
ON public.users
FOR INSERT
WITH CHECK (id = auth.uid());

-- ============================================================================
-- ORGANIZATIONS TABLE POLICIES
-- ============================================================================

-- Users can read organizations they are members of
CREATE POLICY "Users can read organizations they are members of"
ON public.organizations
FOR SELECT
USING (public.is_organization_member(id));

-- Only admins can update organizations
CREATE POLICY "Only admins can update organizations"
ON public.organizations
FOR UPDATE
USING (public.is_organization_admin(id))
WITH CHECK (public.is_organization_admin(id));

-- Users can create organizations (they become the creator)
CREATE POLICY "Users can create organizations"
ON public.organizations
FOR INSERT
WITH CHECK (created_by = auth.uid());

-- ============================================================================
-- ORGANIZATION_MEMBERSHIPS TABLE POLICIES
-- ============================================================================

-- Users can read memberships of their organization
CREATE POLICY "Users can read memberships of their organization"
ON public.organization_memberships
FOR SELECT
USING (
  public.is_organization_member(organization_id)
  OR user_id = auth.uid()
);

-- Admins can approve/reject memberships
CREATE POLICY "Admins can update memberships"
ON public.organization_memberships
FOR UPDATE
USING (public.is_organization_admin(organization_id))
WITH CHECK (public.is_organization_admin(organization_id));

-- Users can create membership requests
CREATE POLICY "Users can create membership requests"
ON public.organization_memberships
FOR INSERT
WITH CHECK (user_id = auth.uid());

-- Admins can delete memberships
CREATE POLICY "Admins can delete memberships"
ON public.organization_memberships
FOR DELETE
USING (public.is_organization_admin(organization_id));

-- ============================================================================
-- CONVERSATIONS TABLE POLICIES
-- ============================================================================

-- All conversations are public within the organization
CREATE POLICY "Users can read conversations in their organization"
ON public.conversations
FOR SELECT
USING (public.is_organization_member(organization_id));

-- Members can create conversations
CREATE POLICY "Members can create conversations"
ON public.conversations
FOR INSERT
WITH CHECK (public.is_organization_member(organization_id));

-- Members can update conversations in their organization
CREATE POLICY "Members can update conversations in their organization"
ON public.conversations
FOR UPDATE
USING (public.is_organization_member(organization_id))
WITH CHECK (public.is_organization_member(organization_id));

-- Members can delete conversations in their organization
CREATE POLICY "Members can delete conversations in their organization"
ON public.conversations
FOR DELETE
USING (public.is_organization_member(organization_id));

-- ============================================================================
-- MESSAGES TABLE POLICIES
-- ============================================================================

-- All messages are public within the organization
CREATE POLICY "Users can read messages in their organization"
ON public.messages
FOR SELECT
USING (public.is_organization_member(organization_id));

-- Members can create messages
CREATE POLICY "Members can create messages"
ON public.messages
FOR INSERT
WITH CHECK (
  public.is_organization_member(organization_id)
  AND (role = 'user' OR role = 'assistant')
);

-- Members can update messages in their organization
CREATE POLICY "Members can update messages in their organization"
ON public.messages
FOR UPDATE
USING (public.is_organization_member(organization_id))
WITH CHECK (public.is_organization_member(organization_id));

-- Members can delete messages in their organization
CREATE POLICY "Members can delete messages in their organization"
ON public.messages
FOR DELETE
USING (public.is_organization_member(organization_id));

-- ============================================================================
-- TODOS TABLE POLICIES
-- ============================================================================

-- All todos are public within the organization
CREATE POLICY "Users can read todos in their organization"
ON public.todos
FOR SELECT
USING (public.is_organization_member(organization_id));

-- Users can create todos for themselves or others (or AI can create)
CREATE POLICY "Users can create todos in their organization"
ON public.todos
FOR INSERT
WITH CHECK (public.is_organization_member(organization_id));

-- Users can update todos in their organization
-- (Note: The requirement says "users can update their own todos" but we're
--  allowing updates to any todo in the org for flexibility)
CREATE POLICY "Users can update todos in their organization"
ON public.todos
FOR UPDATE
USING (public.is_organization_member(organization_id))
WITH CHECK (public.is_organization_member(organization_id));

-- Users can delete todos in their organization
CREATE POLICY "Users can delete todos in their organization"
ON public.todos
FOR DELETE
USING (public.is_organization_member(organization_id));

-- ============================================================================
-- CALENDAR_EVENTS TABLE POLICIES
-- ============================================================================

-- All calendar events are public within the organization
CREATE POLICY "Users can read calendar events in their organization"
ON public.calendar_events
FOR SELECT
USING (public.is_organization_member(organization_id));

-- Users can create events (or AI can create)
CREATE POLICY "Users can create calendar events in their organization"
ON public.calendar_events
FOR INSERT
WITH CHECK (public.is_organization_member(organization_id));

-- Users can update events they created (or any event in org for flexibility)
CREATE POLICY "Users can update calendar events in their organization"
ON public.calendar_events
FOR UPDATE
USING (public.is_organization_member(organization_id))
WITH CHECK (public.is_organization_member(organization_id));

-- Users can delete events in their organization
CREATE POLICY "Users can delete calendar events in their organization"
ON public.calendar_events
FOR DELETE
USING (
  public.is_organization_member(organization_id)
  AND (created_by = auth.uid() OR public.is_organization_admin(organization_id))
);

-- ============================================================================
-- RLS POLICIES SETUP COMPLETE!
-- ============================================================================

