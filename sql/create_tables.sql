CREATE TABLE IF NOT EXISTS jobs (
    job_id TEXT PRIMARY KEY,
    title TEXT,
    company TEXT,
    location TEXT,
    contract TEXT,
    experience TEXT,
    salary TEXT,
    description TEXT,
    url TEXT,
    date_posted TEXT
);