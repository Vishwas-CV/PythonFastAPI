# from fastapi import APIRouter, Depends
# from .. import database, models, database
# from sqlalchemy.orm import Session

# router = APIRouter()

# @router.get('/blog', tags =['blogs'])
# def getAll(db: Session = Depends(database.get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs