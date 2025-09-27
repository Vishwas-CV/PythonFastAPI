from fastapi import FastAPI, Depends, Response, status, HTTPException
import schemas, models
from database import SessionLocal, engine
from sqlalchemy.orm import Session
from passlib.context import CryptContext

app = FastAPI()

models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/blog', status_code=201, tags =['blogs'])
def create(request: schemas.Blog, db: Session = Depends(get_db)):
    new_blog = models.Blog(title = request.title, body = request.body, user_id = 1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@app.get('/blog', tags =['blogs'])
def getAll(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs

@app.get('/blog/{id}', status_code=200, response_model=schemas.ShowBlog, tags =['blogs'])
def getById(id: int, response: Response, db: Session = Depends(get_db)):
    byId = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not byId:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with the id {id} is not available')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'details': f'Blog with the id {id} is not available'}
    return byId

@app.delete('/blog/{id}', status_code=status.HTTP_204_NO_CONTENT, tags =['blogs'])
def deleteById(id: int, response: Response, db: Session = Depends(get_db)):
    db.query(models.Blog).filter(models.Blog.id==id).delete(synchronize_session=False)
    db.commit()
    return 'Deleted Successfully'

@app.put('/blog/{id}', status_code=status.HTTP_202_ACCEPTED, tags =['blogs'])
def updateById(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)

    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Blog with id {id} not found")

    blog.update({
        "title": request.title,
        "body": request.body
    })
    db.commit()
    return {"status": "success", "message": f"Blog {id} updated"}

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@app.post('/user', response_model=schemas.ShowUser, tags =['users'])
def createUser(request: schemas.User, db: Session = Depends(get_db)):
    # Hash password before saving
    hashed_password = pwd_context.hash(request.password)
    newUser = models.User(name=request.name, email=request.email, password=hashed_password)
    db.add(newUser)
    db.commit()
    db.refresh(newUser)
    return newUser

@app.get('/user/{id}', response_model=schemas.ShowUser, tags =['users'])
def getUserById(id: int, db: Session = Depends(get_db)):
    getUserById = db.query(models.User).filter(models.User.id==id).first()
    if not getUserById:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'User with the id {id} is not available')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'details': f'Blog with the id {id} is not available'}
    return getUserById