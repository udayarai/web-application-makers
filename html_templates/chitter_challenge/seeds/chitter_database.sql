-- The job of this file is to reset all of our important database tables.
-- And add any data that is needed for the tests to run.
-- This is so that our tests, and application, are always operating from a fresh
-- database state, and that tests don't interfere with each other.

-- First, we must delete (drop) all our tables
DROP TABLE IF EXISTS users CASCADE;
DROP SEQUENCE IF EXISTS users_id_seq CASCADE;
DROP TABLE IF EXISTS peeps CASCADE;
DROP SEQUENCE IF EXISTS peeps_id_seq CASCADE;

-- Then, we recreate them
CREATE SEQUENCE IF NOT EXISTS users_id_seq;
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(50) UNIQUE,
    password VARCHAR(50) UNIQUE,
    name VARCHAR(50),
    username VARCHAR(50)
);

-- Finally, we add any users that are needed for the tests to run
INSERT INTO users (email, password, name, username) VALUES ('udayarai@hotmail.co.uk', 'Icecream1!', 'udaya', 'ud87');
INSERT INTO users (email, password, name, username) VALUES ('sarah.jones@example.com', 'Passw0rd!', 'Sarah Jones', 'sarahj');
INSERT INTO users (email, password, name, username) VALUES ('mike.taylor@gmail.com', 'Coffee123$', 'Mike Taylor', 'miket');
INSERT INTO users (email, password, name, username) VALUES ('emma.lee@outlook.com', 'Sunshine@2', 'Emma Lee', 'emma_lee');
INSERT INTO users (email, password, name, username) VALUES ('daniel.kim@yahoo.com', 'StrongPwd9*', 'Daniel Kim', 'dan_k');
INSERT INTO users (email, password, name, username) VALUES ('lucy.wang@mail.com', 'OceanBreeze7!', 'Lucy Wang', 'lucyw');



-- Then the table with the foreign key second.
CREATE SEQUENCE IF NOT EXISTS peeps_id_seq;
CREATE TABLE peeps (
    id SERIAL PRIMARY KEY,
    peep text,
    date_time timestamp,
    user_id int,
    constraint fk_user foreign key(user_id)
        references users(id)
        on delete cascade
);

-- Finally, we add peeps that are needed for the tests to run
INSERT INTO peeps (peep, user_id, date_time) VALUES
('This is my first peep. I am happy.', 1, '2025-11-09 17:02:00'),
('Just had my morning coffee ☕ Feeling great!', 2, '2025-11-10 08:15:00'),
('Working on my new project — excited to share soon!', 3, '2025-11-10 11:45:00'),
('It’s raining outside, perfect day for coding 🌧️', 4, '2025-11-10 14:30:00'),
('Weekend getaway to the coast was amazing 🌊', 5, '2025-11-10 18:00:00'),
('Learning Flask today — pretty fun so far!', 6, '2025-11-10 21:10:00'),
('Can’t believe how fast this week went by!', 1, '2025-11-11 09:05:00'),
('Just deployed my first web app 🎉', 3, '2025-11-11 13:20:00'),
('Reading a great book on Python best practices.', 5, '2025-11-11 17:45:00'),
('Late-night debugging session… wish me luck 😅', 2, '2025-11-11 23:10:00');
