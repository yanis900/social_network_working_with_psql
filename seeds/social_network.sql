-- As a social network user,
-- So I can have my information registered,
-- I'd like to have a user account with my email address.

-- As a social network user,
-- So I can have my information registered,
-- I'd like to have a user account with my username.

-- As a social network user,
-- So I can write on my timeline,
-- I'd like to create posts associated with my user account.

-- As a social network user,
-- So I can write on my timeline,
-- I'd like each of my posts to have a title and a content.

-- As a social network user,
-- So I can know who reads my posts,
-- I'd like each of my posts to have a number of views.

-- First, we must delete (drop) all our tables
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS posts;
DROP SEQUENCE IF EXISTS users_id_seq;
DROP SEQUENCE IF EXISTS posts_id_seq;

CREATE SEQUENCE IF NOT EXISTS posts_id_seq;
CREATE TABLE posts (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    content VARCHAR(255),
    views INT
);

CREATE SEQUENCE IF NOT EXISTS users_id_seq;
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255),
    username VARCHAR(255),
    post_id INT,
    constraint fk_post foreign key(post_id)
        references posts(id)
        on delete cascade
);

INSERT INTO posts (title, content, views) VALUES 
('Welcome to Our Blog', 'This is the first post of the blog.', 150),
('Tech Trends 2025', 'An overview of technology trends to watch in 2025.', 340),
('Healthy Living Tips', 'Some useful tips for a healthy lifestyle.', 220);

INSERT INTO users (email, username, post_id) VALUES
('bob@example.com', 'tech_guru42', 2),
('carol@example.com', 'health_fan99', 3),
('dave@example.com', 'night_owl88', NULL);




