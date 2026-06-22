from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import auth, books, authors, reviews

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Limkokwing Library Management API",
    description="Library Management System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers - MAKE SURE auth is included!
app.include_router(auth.router)
app.include_router(authors.router)
app.include_router(books.router)
app.include_router(reviews.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Library Management API", "docs": "/docs"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}