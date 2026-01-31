# Two Tables Design Recipe Template


## 1. Extract nouns from the user stories or specification

```
# USER STORY:# .

As a Maker
So that I can post messages on Chitter as me
I want to sign up for Chitter

As a Maker
So that only I can post messages on Chitter as me
I want to log in to Chitter

As a Maker
So that I can avoid others posting messages on Chitter as me
I want to log out of Chitter

```

```
Nouns:

chitter, sign up, post messages (peep), login, logout, 
```

## 2. Infer the Table Name and Columns

Put the different nouns in this table. Replace the example with your own nouns.

| Record                | Properties                          |
| --------------------- | ------------------------------------|
| users                 | id, email, password, name, username,
| peeps                 | id, peep, datetime, user_id

1. Name of the first table (always plural): `users` 

    Column names: `id`, `email`, `password`, `name`, `username`

2. Name of the second table (always plural): `peeps` 

    Column names: `id`, `peep`, `datetime`, `user_id`

## 3. Decide the column types

[Here's a full documentation of PostgreSQL data types](https://www.postgresql.org/docs/current/datatype.html).

Most of the time, you'll need either `text`, `int`, `bigint`, `numeric`, or `boolean`. If you're in doubt, do some research or ask your peers.

Remember to **always** have the primary key `id` as a first column. Its type will always be `SERIAL`.

```
# Data types:

Table: users
id: SERIAL
email: VARCHAR(50)
password: VARCHAR(50)
name: VARCHAR(50)
username: VARCHAR(50)

Table: peeps
id: SERIAL
peep: TEXT
datetime: TIMESTAMP
user_id: INT
```

## 4. Decide on The Tables Relationship

1. Can one user have many peeps? (Yes)
2. Can one peep have many users? (No)

We are able to say that:

1. user has many peeps**
2. And on the other side, peeps belongs to user**
3. In that case, the foreign key is in the table peeps


## 5. Write the SQL

```sql
-- file: chitter_table.sql

-- Replace the table name, columm names and types.

-- Create the table without the foreign key first.
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(50),
  password VARCHAR(50),
  name VARCHAR(50),
  username VARCHAR(50)
);

-- Then the table with the foreign key second.
CREATE TABLE peeps (
  id SERIAL PRIMARY KEY,
  peep text,
  datetime timestamp,
-- The foreign key name is always {other_table_singular}_id
  user_id int,
  constraint fk_user foreign key(user_id)
    references users(id)
    on delete cascade
);

```

## 6. Create the tables

```bash
psql -h 127.0.0.1 database_name < albums_table.sql
```