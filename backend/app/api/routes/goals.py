from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.errors import not_found
from app.db.session import get_db
from app.repositories.goal_repo import create_goal, delete_goal, get_goal, list_goals, update_goal
from app.schemas.goal import GoalCreate, GoalOut, GoalUpdate

router = APIRouter()


@router.get("/", response_model=list[GoalOut])
def list_all(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return list_goals(db, user_id=user.id)


@router.post("/", response_model=GoalOut)
def create(payload: GoalCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return create_goal(db, user_id=user.id, payload=payload.model_dump())


@router.put("/{goal_id}", response_model=GoalOut)
def update(
    goal_id: str,
    payload: GoalUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    goal = get_goal(db, user_id=user.id, goal_id=goal_id)
    if not goal:
        raise not_found("Goal")
    return update_goal(db, goal, payload.model_dump(exclude_unset=True))


@router.delete("/{goal_id}")
def remove(goal_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    goal = get_goal(db, user_id=user.id, goal_id=goal_id)
    if not goal:
        raise not_found("Goal")
    delete_goal(db, goal)
    return {"status": "deleted"}
