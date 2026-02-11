from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from .schema import schema
from .database import engine
from .models import Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GraphQL Todo API",
    description="A simple Todo API built with FastAPI and Strawberry GraphQL",
    version="1.0.0",
)

# Mount GraphQL endpoint
graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")


@app.get("/")
def root():
    """Root endpoint with API information."""
    return {
        "message": "GraphQL Todo API",
        "graphql_endpoint": "/graphql",
        "docs": "/graphql",
    }


@app.get("/health")
def health_check():
    """Health check endpoint for container orchestration."""
    return {"status": "healthy"}
