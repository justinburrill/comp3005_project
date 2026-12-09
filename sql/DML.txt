INSERT INTO members (full_name, email, gender, phone) VALUES
('Alex Rivera', 'alex.rivera@fakemail.com', 'Male', '613-613-6666'),
('Jacob Deevy', 'tacomanbrawlstars@fakemail.com', 'Male', '343-575-6407'),
('Cash Ear', 'cashier@fakemail.com', 'Male', '613-000-0000'),
('Stacy Meatball', 'stallb@fakemail.com', 'Female', '613-000-0001');

INSERT INTO health (member_id, weight_kg, height_cm, body_fat_pct) VALUES
(1, 67.50, 168.00, 24.50),
(1, 65.80, 168.00, 23.10),
(2, 84.00, 178.00, 18.40),
(3, 61.20, 164.00, 22.00),
(4, 80.50, 182.00, 17.80);

INSERT INTO fitness_goals (member_id, goal_type, status) VALUES
(1, 'Lose 5 kg', 'ACTIVE'),
(2, 'Reduce Body Fat to 15%', 'ACTIVE'),
(3, 'Improve Cardio Endurance', 'ACTIVE'),
(4, 'Reach 78 kg', 'COMPLETED');

INSERT INTO trainers (full_name, email, specialization) VALUES
('Tran Air', 'test@club.local', 'Strength'),
('Gimmothe Brooks', 'brooks@club.local', 'Mobility'),
('Yoe Gah', 'yoyo@club.local', 'Yoga');

INSERT INTO trainer_availability (trainer_id, start_time, end_time, is_recurring) VALUES
(1, '2026-12-09 09:00:00', '2026-12-09 13:00:00', FALSE),
(1, '2026-12-10 09:00:00', '2026-12-10 13:00:00', FALSE),
(2, '2026-12-09 14:00:00', '2026-12-09 18:00:00', FALSE),
(3, '2026-12-10 10:00:00', '2026-12-10 14:00:00', FALSE);

INSERT INTO rooms (room_name, capacity, room_type) VALUES
('Studio A', 20, 'Group Studio'),
('Studio B', 12, 'Mind & Body'),
('PT Room', 4, 'Personal Training'),
('THE ZONE', 15, 'Functional');

INSERT INTO classes (class_name, trainer_id, room_id, start_time, end_time, capacity, status) VALUES
('Afternoon Power', 2, 1, '2026-12-09 15:00:00', '2026-12-09 16:00:00', 2, 'SCHEDULED'),
('Morning Flow', 3, 2, '2026-12-10 11:00:00', '2026-12-10 12:00:00', 12, 'SCHEDULED'),
('Core', 1, 4, '2026-12-10 09:30:00', '2026-12-10 10:30:00', 15, 'SCHEDULED'),
('Evening Mobility', 2, 2, '2026-12-09 16:30:00', '2026-12-09 17:30:00', 10, 'SCHEDULED');

INSERT INTO class_registrations (class_id, member_id, status) VALUES
(1, 1, 'REGISTERED'),
(1, 2, 'REGISTERED'),
(2, 3, 'REGISTERED'),
(3, 4, 'ATTENDED');