-- init_db.sql
CREATE TABLE IF NOT EXISTS users (
id SERIAL PRIMARY KEY,
telegram_id BIGINT UNIQUE NOT NULL,
username VARCHAR(255) UNIQUE,
full_name VARCHAR(255) NOT NULL,
is_teamlead BOOLEAN DEFAULT FALSE,
earnings INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS tasks (
id SERIAL PRIMARY KEY,
title VARCHAR(255) NOT NULL,
description TEXT,
deadline DATE,
is_urgent BOOLEAN DEFAULT FALSE,
complexity INT CHECK (complexity >= 1 AND complexity <= 3),
assignee_id BIGINT,
status VARCHAR(50) DEFAULT 'pending' CHECK (status IN ('pending', 'completed', 'on_review')),
rating INT CHECK (rating IS NULL OR (rating >= 3 AND rating <= 5)),
created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
FOREIGN KEY (assignee_id) REFERENCES users(telegram_id) ON DELETE SET NULL
);

-- Индексы для оптимизации
CREATE INDEX IF NOT EXISTS idx_tasks_assignee ON tasks(assignee_id);
CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status);