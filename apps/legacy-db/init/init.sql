CREATE TABLE mytable (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE othertable (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO mytable (name) VALUES ('Primer dato de mytable');
INSERT INTO mytable (name) VALUES ('Segundo dato de mytable');

INSERT INTO othertable (name) VALUES ('Dato inicial de othertable');
