CREATE TABLE IF NOT EXISTS forms (
    form_uuid        UUID    PRIMARY KEY,
    file_name        TEXT    NOT NULL,
    ingestion_status TEXT    NOT NULL DEFAULT 'uploaded'
        CHECK (ingestion_status IN ('uploaded', 'fields_set', 'anchor_added', 'done'))
);

CREATE TABLE IF NOT EXISTS pages (
    page_id     TEXT    PRIMARY KEY,
    form_uuid   UUID    NOT NULL REFERENCES forms (form_uuid) ON DELETE CASCADE,
    page_number INTEGER NOT NULL,
    UNIQUE (form_uuid, page_number)
);

CREATE TABLE IF NOT EXISTS fields (
    id      SERIAL  PRIMARY KEY,
    page_id TEXT    NOT NULL REFERENCES pages (page_id) ON DELETE CASCADE,
    name    TEXT    NOT NULL,
    x0      REAL    NOT NULL,
    y0      REAL    NOT NULL,
    x1      REAL    NOT NULL,
    y1      REAL    NOT NULL,
    UNIQUE (page_id, name)
);
