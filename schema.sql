--CREATE TABLE
CREATE TABLE details(
  id SERIAL PRIMARY KEY,
  title TEXT,
  category TEXT,
  tags TEXT,
  description TEXT
);

CREATE TABLE detail_usage_rules(
  id SERIAL PRIMARY KEY,
  detail_id INT REFERENCES details(id),
  host_element TEXT,
  adjacent_element TEXT,
  exposure TEXT
);

--ADD SEED DATA
--details table
INSERT INTO details
(id, title, category, tags, description)
VALUES
(1,'External Wall-Slab Junction', 'Waterproofing', 'wall,slab,waterproofing,external', 'Water proof membrane continuity at external wall and slab junction'),
(2,'Window sill Detail with Drip', 'Window', 'window,sill,drip,external', 'External window sill detail with drip groove'),
(3,'Internal Wall-Floor Junction', 'Wall', 'wall,floor,internal', 'Junction detail between internal wall and finished floor');

--Usage rueles table
INSERT INTO detail_usage_rules
(id, detail_id, host_element, adjacent_element, exposure)
VALUES
(1,1,'External Wall', 'Slab', 'External'),
(2,2,'Window','External Wall', 'External'),
(3,3, 'Internal Wall', 'Floor', 'Internal');


--Create index
CREATE INDEX idx_details_search 
ON details
USING gin(to_tsvector('english', title ||'' ||tags|| ''|| description));

--Row Level security
ALTER TABLE details ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow public read details"
ON details
FOR select
TO public
USING(true);

ALTER TABLE detail_usage_rules ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow public read details"
ON detail_usage_rules
FOR select
TO public
USING(true);
