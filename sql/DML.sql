INSERT INTO members (full_name, email, gender, phone) VALUES
('Alex Rivera', 'alex.rivera@fakemail.com', 'Male', '613-613-6666'),
('Jacob Deevy', 'tacomanbrawlstars@fakemail.com', 'Male', '343-575-6407'),
('Cash Ear', 'cashier@fakemail.com', 'Male', '613-000-0000'),
('Stacy Meatball', 'stallb@fakemail.com', 'Female', '613-000-0001')
ON CONFLICT (email) DO UPDATE
SET full_name = EXCLUDED.full_name,
    gender = EXCLUDED.gender,
    phone = EXCLUDED.phone;

INSERT INTO health (metric_id, member_id, weight_kg, height_cm, body_fat_pct) VALUES
(1, 1, 67.50, 168.00, 24.50),
(2, 2, 84.00, 178.00, 18.40),
(3, 3, 61.20, 164.00, 22.00),
(4, 4, 80.50, 182.00, 17.80)
ON CONFLICT (metric_id) DO UPDATE
SET member_id = EXCLUDED.member_id,
    weight_kg = EXCLUDED.weight_kg,
    height_cm = EXCLUDED.height_cm,
    body_fat_pct = EXCLUDED.body_fat_pct;

SELECT setval(
    pg_get_serial_sequence('health', 'metric_id'),
    COALESCE(MAX(metric_id), 1),
    MAX(metric_id) IS NOT NULL
)
FROM health;

INSERT INTO fitness_goals (goal_id, member_id, goal_type, status) VALUES
(1, 1, 'Lose 5 kg', 'ACTIVE'),
(2, 2, 'Reduce Body Fat to 15%', 'ACTIVE'),
(3, 3, 'Improve Cardio Endurance', 'ACTIVE'),
(4, 4, 'Reach 78 kg', 'COMPLETED')
ON CONFLICT (goal_id) DO UPDATE
SET member_id = EXCLUDED.member_id,
    goal_type = EXCLUDED.goal_type,
    status = EXCLUDED.status;

SELECT setval(
    pg_get_serial_sequence('fitness_goals', 'goal_id'),
    COALESCE(MAX(goal_id), 1),
    MAX(goal_id) IS NOT NULL
)
FROM fitness_goals;

INSERT INTO trainers (full_name, email, specialization) VALUES
('Tran Air', 'test@club.local', 'Strength'),
('Gimmothe Brooks', 'brooks@club.local', 'Mobility'),
('Yoe Gah', 'yoyo@club.local', 'Yoga')
ON CONFLICT (email) DO UPDATE
SET full_name = EXCLUDED.full_name,
    specialization = EXCLUDED.specialization;

INSERT INTO rooms (room_name, capacity, room_type) VALUES
('Studio A', 20, 'Group Studio'),
('Studio B', 12, 'Mind & Body'),
('PT Room', 4, 'Personal Training'),
('THE ZONE', 15, 'Functional')
ON CONFLICT (room_name) DO UPDATE
SET capacity = EXCLUDED.capacity,
    room_type = EXCLUDED.room_type;

INSERT INTO classes (class_name, trainer_id, room_id, start_time, end_time, capacity, status) VALUES
('Afternoon Power', 2, 1, '2026-12-09 15:00:00', '2026-12-09 16:00:00', 2, 'SCHEDULED'),
('Morning Flow', 3, 2, '2026-12-10 11:00:00', '2026-12-10 12:00:00', 12, 'SCHEDULED'),
('Core', 1, 4, '2026-12-10 09:30:00', '2026-12-10 10:30:00', 15, 'SCHEDULED'),
('Evening Mobility', 2, 2, '2026-12-09 16:30:00', '2026-12-09 17:30:00', 10, 'SCHEDULED')
ON CONFLICT (class_name, start_time) DO UPDATE
SET trainer_id = EXCLUDED.trainer_id,
    room_id = EXCLUDED.room_id,
    end_time = EXCLUDED.end_time,
    capacity = EXCLUDED.capacity,
    status = EXCLUDED.status;

INSERT INTO class_registrations (class_id, member_id, status) VALUES
(1, 1, 'REGISTERED'),
(1, 2, 'REGISTERED'),
(2, 3, 'REGISTERED'),
(3, 4, 'ATTENDED')
ON CONFLICT (class_id, member_id) DO UPDATE
SET status = EXCLUDED.status;

