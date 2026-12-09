from sqlalchemy.exc import DBAPIError
import sqlalchemy as sa
from health_club_system.menus import gather_values
import health_club_system.db as db

def view_schedule():
    query = gather_values({"Trainer_ID": int})
    with db.engine.begin() as conn:
        rows = conn.execute(
            sa.text("""SELECT availability_id, start_time, end_time FROM trainer_availability WHERE trainer_id = :Trainer_ID ORDER BY start_time"""),
            {"Trainer_ID": query["Trainer_ID"]},
        ).mappings().all()

    if not rows:
        print("No schedule/availability entries found for that trainer.")
        return
    for r in rows:
        print(f"[{r['availability_id']}] {r['start_time']} -> {r['end_time']}")


def set_availability():
    data = gather_values({
        "Trainer_ID": int,
        "Start_Time": str,
        "End_Time": str,
    })
    try:
        with db.engine.begin() as conn:
            conn.execute( 
                sa.text("""INSERT INTO trainer_availability (trainer_id, start_time, end_time) VALUES (:Trainer_ID, :Start_Time, :End_Time) """), 
                data,
            )
        print("Availability added.")
    except DBAPIError as e:
        print(f"Could not save availbility: {e.orig}")


def member_lookup():
    query = gather_values({"Name_Contains": str})
    pattern = f"%{query['Name_Contains'].lower()}%"
    with db.engine.begin() as conn:
        rows = conn.execute(
            sa.text("""SELECT member_id, full_name, email FROM members WHERE LOWER (full_name) LIKE :pattern ORDER BY member_id"""),
            {"pattern":pattern},
        ).mappings().all()

    if not rows:
        print ("No matching members found.")
        return

    for r in rows:  
        print(f"[{r['member_id']}] {r['full_name']} ({r['email']})")
