CREATE TABLE IF NOT EXISTS members (
	member_id	SERIAL PRIMARY KEY,
	full_name	VARCHAR(160) NOT NULL,
	email		VARCHAR(160) NOT NULL UNIQUE,
	gender		VARCHAR(30),
	phone		VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS health (
	metric_id	SERIAL PRIMARY KEY,
	member_id	INT NOT NULL REFERENCES members(member_id) ON DELETE CASCADE,
	weight_kg	NUMERIC(6,2),
	height_cm	NUMERIC(6,2),
	body_fat_pct NUMERIC(5,2) CHECK (body_fat_pct IS NULL OR (body_fat_pct >= 0 AND body_fat_pct <=100))
);

CREATE TABLE IF NOT EXISTS fitness_goals (
	goal_id		SERIAL PRIMARY KEY,
	member_id	INT NOT NULL REFERENCES members(member_id) ON DELETE CASCADE,
	goal_type 	VARCHAR(80) NOT NULL,
	status		VARCHAR(20) NOT NULL DEFAULT 'ACTIVE'  CHECK (status IN ('ACTIVE', 'COMPLETED', 'CANCELLED'))
);
	
CREATE TABLE IF NOT EXISTS trainers (
	trainer_id	SERIAL PRIMARY KEY,
	full_name	VARCHAR(160) NOT NULL,
	email		VARCHAR(160) NOT NULL UNIQUE,
	specialization VARCHAR(100) NOT NULL

);

CREATE TABLE IF NOT EXISTS trainer_availability (
	availability_id SERIAL PRIMARY KEY,
	trainer_id 	INT NOT NULL REFERENCES trainers(trainer_id) ON DELETE CASCADE,
	start_time	TIMESTAMP NOT NULL,
	end_time	TIMESTAMP NOT NULL,
	is_recurring BOOLEAN NOT NULL DEFAULT FALSE,
	CHECK (end_time > start_time)
);

CREATE TABLE IF NOT EXISTS rooms (
	room_id 	SERIAL PRIMARY KEY,
	room_name	VARCHAR(160) NOT NULL UNIQUE,
	capacity	INT NOT NULL CHECK (capacity > 0),
	room_type	VARCHAR(50) NOT NULL

);

CREATE TABLE IF NOT EXISTS classes (
	class_id	SERIAL PRIMARY KEY,
	class_name	VARCHAR (160) NOT NULL,
	trainer_id 	INT NOT NULL REFERENCES trainers(trainer_id),
	room_id 	INT NOT NULL REFERENCES rooms(room_id),
	start_time	TIMESTAMP NOT NULL,
	end_time	TIMESTAMP NOT NULL,
	capacity	INT NOT NULL CHECK (capacity > 0),
	status		VARCHAR(20) NOT NULL DEFAULT 'SCHEDULED' CHECK (status IN ('SCHEDULED', 'CANCELLED', 'COMPLETED')),
	CHECK		(end_time > start_time),
	UNIQUE		(class_name, start_time)
);

CREATE TABLE IF NOT EXISTS class_registrations ( 
	registration_id SERIAL PRIMARY KEY,
	class_id 	INT NOT NULL REFERENCES classes(class_id) ON DELETE CASCADE,
	member_id 	INT NOT NULL REFERENCES members(member_id) ON DELETE CASCADE,
	registered_at	TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
	status		VARCHAR(20) NOT NULL DEFAULT 'REGISTERED' CHECK (status IN ('REGISTERED', 'CANCELLED', 'ATTENDED')),
	UNIQUE (class_id, member_id)
);


CREATE INDEX IF NOT EXISTS idx_members_name_lower
ON members (LOWER(full_name));


CREATE OR REPLACE VIEW v_member_dashboard AS
SELECT
	m.member_id,
	m.full_name,
	m.email,
	
	(SELECT h.weight_kg FROM health h WHERE h.member_id = m.member_id ORDER BY h.metric_id DESC LIMIT 1) AS latest_weight_kg,
	(SELECT h.height_cm FROM health h WHERE h.member_id = m.member_id ORDER BY h.metric_id DESC LIMIT 1) AS latest_height_cm,
	(SELECT h.body_fat_pct FROM health h WHERE h.member_id = m.member_id ORDER BY h.metric_id DESC LIMIT 1) AS latest_body_fat_pct,
	(SELECT fg.goal_type FROM fitness_goals fg WHERE fg.member_id = m.member_id AND fg.status = 'ACTIVE' ORDER BY fg.goal_id DESC LIMIT 1)  AS active_goal,
	
	COUNT (cr.registration_id) FILTER (WHERE cr.status IN ('REGISTERED', 'ATTENDED')) AS class_count
	FROM members m 
	LEFT JOIN class_registrations cr ON cr.member_id = m.member_id GROUP BY m.member_id, m.full_name, m.email;
	

CREATE OR REPLACE FUNCTION trg_fn_prevent_availability_overlap() --name pending
RETURNS TRIGGER AS $$
BEGIN 
	IF EXISTS (SELECT 1 FROM trainer_availability ta WHERE ta.trainer_id = NEW.trainer_id AND ta.availability_id <> COALESCE (NEW.availability_id, -1)
	AND NEW.start_time < ta.end_time AND NEW.end_time > ta.start_time)
	THEN RAISE EXCEPTION 'Overlapping availability for trainer %', NEW.trainer_id;
	END IF;
	
	RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE TRIGGER trg_prevent_availability_overlap
BEFORE INSERT OR UPDATE ON trainer_availability
FOR EACH ROW 
EXECUTE FUNCTION trg_fn_prevent_availability_overlap();
	
	

	
