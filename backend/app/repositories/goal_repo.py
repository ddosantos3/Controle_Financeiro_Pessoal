from sqlalchemy.orm import Session

from app.models.goal import Goal


def list_goals(db: Session, user_id: str):
    return db.query(Goal).filter(Goal.user_id == user_id).order_by(Goal.created_at.desc()).all()


def get_goal(db: Session, user_id: str, goal_id: str) -> Goal | None:
    return db.query(Goal).filter(Goal.user_id == user_id, Goal.id == goal_id).first()


def create_goal(db: Session, user_id: str, payload: dict):
    goal = Goal(user_id=user_id, **payload)
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal


def update_goal(db: Session, goal: Goal, payload: dict):
    for key, value in payload.items():
        setattr(goal, key, value)
    db.commit()
    db.refresh(goal)
    return goal


def delete_goal(db: Session, goal: Goal) -> None:
    db.delete(goal)
    db.commit()
