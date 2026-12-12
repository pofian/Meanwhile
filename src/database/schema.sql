CREATE TABLE communities (
    id UUID PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE memberships (
    id UUID PRIMARY KEY,
    community_id UUID NOT NULL
        REFERENCES communities(id) ON DELETE CASCADE,
    user_id VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL,
    joined_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT uq_community_user
        UNIQUE (community_id, user_id),

    CONSTRAINT chk_membership_role
        CHECK (role IN ('OWNER', 'MODERATOR', 'MEMBER', 'READER'))
);

CREATE TABLE posts (
    id UUID PRIMARY KEY,
    community_id UUID NOT NULL,
    author_id VARCHAR(255) NOT NULL,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_posts_community_created
ON posts (community_id, created_at DESC);