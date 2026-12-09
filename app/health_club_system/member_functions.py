from health_club_system.menus import gather_values
import health_club_system.db as db
import sqlalchemy as sa


def create_user():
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
    # TODO:
    pass


def view_profile():
    # TODO:
    pass
