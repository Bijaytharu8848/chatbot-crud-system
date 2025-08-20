from .. import dbconnect, models
from .. import schemas
from fastapi  import APIRouter
from  sqlalchemy.orm import Session
from fastapi import  Depends, HTTPException, status
from fastapi import APIRouter



router = APIRouter(
    tags=['Blog']
)

get_db= dbconnect.get_db


@router.post('/blog')
def createdata(request: schemas.Blog, db: Session = Depends(get_db)):
    newblogs = models.Blog(title=request.title, body=request.body)
    db.add(newblogs)
    db.commit()
    db.refresh(newblogs)
    return {'message': 'data created'}


@router.get("/blog", response_model=list[schemas.Showblog])
def showalldata(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs


@router.get('/blog/{id}', response_model=schemas.Showblog, status_code=status.HTTP_200_OK)
def showdata(id: int, db: Session = Depends(get_db)):
    newdb = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not newdb:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"the data of this id {id} is not available")
    return newdb


@router.put('/blog/{id}', status_code=status.HTTP_200_OK)
def update(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=404, detail=f"the data of this {id} is not available")
    blog.update(request.dict())
    db.commit()
    return {'message': 'data updated'}


@router.delete('/blog/{id}')
def destroy(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=404, detail=f"the data of this {id} is not available")
    db.delete(blog)
    db.commit()
    return {'message': 'data deleted'}

