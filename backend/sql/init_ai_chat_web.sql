-- 灵感织机 MySQL 初始化脚本（MVP）
-- 用途：先准备数据库结构，待 MySQL 重装完成后直接执行

CREATE DATABASE IF NOT EXISTS ai_chat_web
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE ai_chat_web;

-- 会话表
CREATE TABLE IF NOT EXISTS chat_sessions (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  session_key VARCHAR(64) NOT NULL UNIQUE,
  state VARCHAR(32) NOT NULL DEFAULT 'init',
  intent_type VARCHAR(32) NULL,
  sub_agent VARCHAR(32) NULL,
  round_count INT NOT NULL DEFAULT 0,
  summary_markdown MEDIUMTEXT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 消息表
CREATE TABLE IF NOT EXISTS chat_messages (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  session_id BIGINT NOT NULL,
  role VARCHAR(16) NOT NULL,
  content TEXT NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_messages_session
    FOREIGN KEY (session_id) REFERENCES chat_sessions(id)
    ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE INDEX idx_messages_session_id ON chat_messages(session_id);
CREATE INDEX idx_messages_created_at ON chat_messages(created_at);

-- 示例数据（可删）
INSERT INTO chat_sessions (
  session_key, state, intent_type, sub_agent, round_count, summary_markdown
) VALUES (
  'demo_session_001',
  'summary_shown',
  'visual',
  'art_director',
  4,
  '# 视觉创意方案草稿\n\n- 方向：视频/视觉创作\n- 核心情绪：清冷唯美\n- 关键画面：雨中古筝特写'
)
ON DUPLICATE KEY UPDATE session_key = session_key;

INSERT INTO chat_messages (session_id, role, content)
SELECT id, 'assistant', '你好，我是「灵感织机」导航员。请告诉我，你的想法是什么？'
FROM chat_sessions
WHERE session_key = 'demo_session_001'
LIMIT 1;

INSERT INTO chat_messages (session_id, role, content)
SELECT id, 'user', '我想做一个AI短视频，古风美女在雨中弹古筝'
FROM chat_sessions
WHERE session_key = 'demo_session_001'
LIMIT 1;

INSERT INTO chat_messages (session_id, role, content)
SELECT id, 'assistant', '我已生成方案草稿。你可以继续补充，或导出 Markdown。'
FROM chat_sessions
WHERE session_key = 'demo_session_001'
LIMIT 1;
