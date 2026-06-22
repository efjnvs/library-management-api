from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models.book import Book
from app.models.author import Author
from app.schemas.book import BookCreate, BookUpdate, Book as BookSchema
from app.auth import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/", response_model=List[BookSchema])
def get_books(
    skip: int = 0,
    limit: int = 100,
    title: Optional[str] = None,
    genre: Optional[str] = None,
    author_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all books with optional filters.
    
    - **skip**: Pagination offset
    - **limit**: Max results
    - **title**: Filter by title (partial match)
    - **genre**: Filter by genre
    - **author_id**: Filter by author
    """
    query = db.query(Book)
    
    # Apply filters if provided
    if title:
        query = query.filter(Book.title.ilike(f"%{title}%"))
    if genre:
        query = query.filter(Book.genre.ilike(f"%{genre}%"))
    if author_id:
        query = query.filter(Book.author_id == author_id)
    
    books = query.offset(skip).limit(limit).all()
    return books

@router.get("/{book_id}", response_model=BookSchema)
def get_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific book by ID."""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("/", response_model=BookSchema, status_code=status.HTTP_201_CREATED)
def create_book(
    book: BookCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new book. Requires authentication."""
    # Verify author exists
    author = db.query(Author).filter(Author.id == book.author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    
    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@router.put("/{book_id}", response_model=BookSchema)
def update_book(
    book_id: int,
    book_update: BookUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update a book. Requires authentication."""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # If updating author, verify new author exists
    if book_update.author_id:
        author = db.query(Author).filter(Author.id == book_update.author_id).first()
        if not author:
            raise HTTPException(status_code=404, detail="Author not found")
    
    # Update only fields that were provided
    update_data = book_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(book, key, value)
    
    db.commit()
    db.refresh(book)
    return book

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a book. Requires authentication."""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    db.delete(book)
    db.commit()
    return None

# 🚀 ASYNC EXAMPLE - Demonstrates async/await for I/O-bound tasks
@router.get("/search/async")
async def search_books_async(
    query: str = Query(..., min_length=1, description="Search term for books"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    🔄 ASYNC ENDPOINT - Demonstrates async/await for I/O-bound tasks.
    
    Simulates a time-consuming operation (like calling an external API).
    This shows how async programming improves performance.
    """
    import asyncio
    
    # Simulate I/O-bound operation (e.g., external API call, processing)
    # This is the async requirement for the project
    await asyncio.sleep(0.5)  # Simulates network/database delay
    
    # Perform search
    books = db.query(Book).filter(
        (Book.title.ilike(f"%{query}%")) | 
        (Book.description.ilike(f"%{query}%"))
    ).all()
    
    return {
        "query": query,
        "results": books,
        "count": len(books),
        "message": "This is an async endpoint demonstrating I/O-bound operations"
    }