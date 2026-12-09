from health_club_system.menus import gather_values
import health_club_system.db as db
import sqlalchemy as sa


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
        row = conn.execute(
            sa.text("SELECT * FROM v_member_dashboard WHERE member_id = :Member_ID"),
            info,
        ).mappings().first()

    if not row:
        print("Member not found.")
        return

    print("\n   Member Dashboard   ")
    for k, v in row.items():
        print(f"{k}: {v}")


def view_profile():
    # TODO:
    pass
