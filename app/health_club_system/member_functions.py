from health_club_system.menus import choice_menu, gather_values
from health_club_system.fmt import fmt_column_name, TODO
import health_club_system.db as db
import sqlalchemy as sa
import psycopg


def create_user():
    print("Create a new member user:")
    user_info = gather_values(
        {
            "Full_Name": str,
            "Email": str,
            "Gender": str,
            "Phone_Number": str,
        }
    )
    with db.engine.begin() as conn:
        conn.execute(
            sa.text(
                "INSERT INTO members (full_name, email, gender, phone) VALUES (:Full_Name, :Email, :Gender, :Phone_Number)"
            ),
            user_info,
        )


def view_dashboard():
    info = gather_values({"Member_ID": int})
    with db.engine.begin() as conn:
        row = (
            conn.execute(
                sa.text("SELECT * FROM v_member_dashboard WHERE member_id = :Member_ID"),
                info,
            )
            .mappings()
            .first()
        )

    if not row:
        print("Member not found.")
        return

    print("\nMember Dashboard:")
    for k, v in row.items():
        print(f"{fmt_column_name(k)}: {v}")


def view_profile():
    while True:
        info = gather_values({"Member_ID": int})
        with db.engine.begin() as conn:
            row = (
                conn.execute(
                    sa.text("SELECT * FROM v_member_dashboard WHERE member_id = :Member_ID"),
                    info,
                )
                .mappings()
                .first()
            )

        if not row:
            print("Member not found.")
            continue
        break

    member_id: int = info["Member_ID"]
    profile_options = {
        "Create fitness goal": lambda: create_fitness_goal(member_id),
        "Update fitness goals": lambda: update_fitness_goal(member_id),
        "Update health metrics": lambda: update_health_metrics(member_id),
    }
    choice = choice_menu(list(profile_options.keys()))
    profile_options[choice]()


def create_fitness_goal(member_id: int):
    print("create_fitness_goal")
    info = gather_values({"goal_type": str, "status": str})
    info.update({"member_id": member_id})
    with db.engine.begin() as conn:
        try:
            conn.execute(
                sa.text(
                    "INSERT INTO fitness_goals (member_id, goal_type, status) VALUES (:member_id, :goal_type, :status)"
                ),
                info,
            )
        except psycopg.errors.CheckViolation as e:
            print(f"A value did not pass the check:\n{e}")


def get_health_metrics(member_id: int) -> sa.RowMapping | None:
    print("get_health_metrics")
    with db.engine.begin() as conn:
        row = (
            conn.execute(sa.text("SELECT * FROM health WHERE member_id = :MID"), {"MID": member_id})
            .mappings()
            .first()
        )
        return row


def update_health_metrics(member_id: int):
    print("update_health_metrics")
    current_metrics = get_health_metrics(member_id)
    if current_metrics is None:
        print("No health metrics currently in system.")
        create_health_metrics(member_id)
        return
    metric_options = ["weight_kg", "height_cm", "body_fat_pct"]
    chosen_metric = choice_menu(list(metric_options), "Choose a metric to update:")
    info = gather_values({chosen_metric: float})
    with db.engine.begin() as conn:
        sql_text = f"UPDATE health SET {chosen_metric} = {info[chosen_metric]} WHERE member_id = {member_id}"
        conn.execute(sa.text(sql_text))


def create_health_metrics(member_id: int):
    print("create_health_metrics")
    metrics = {"weight_kg": float, "height_cm": float, "body_fat_pct": float}
    entered_metrics = gather_values(metrics)
    entered_metrics.update({"member_id": member_id})
    with db.engine.begin() as conn:
        conn.execute(
            sa.text(
                "INSERT INTO health (member_id, weight_kg, height_cm, body_fat_pct) VALUES (:member_id, :weight_kg, :height_cm, :body_fat_pct)"
            ),
            entered_metrics,
        )


def update_fitness_goal(member_id: int):
    print("update_fitness_goal")
    TODO()
