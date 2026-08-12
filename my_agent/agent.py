from google.adk.agents.llm_agent import Agent
import os
from typing import Any, Dict, List, Optional
from pymongo import MongoClient
from pymongo.database import Database


# ============================================================
# Common MongoDB Connection
# ============================================================

_mongo_client: Optional[MongoClient] = None


def get_database() -> Database:
    """
    Returns the EasyJob MongoDB database.

    Uses a singleton MongoClient so that the connection pool
    can be reused across multiple tool calls.
    """
    global _mongo_client

    mongo_uri = os.getenv("MONGO_URI")

    if not mongo_uri:
        raise ValueError(
            "MONGO_URI environment variable is not set."
        )

    if _mongo_client is None:
        _mongo_client = MongoClient(mongo_uri)

    return _mongo_client["easyjob_db"]


# ============================================================
# Tool 1: Get Current Time
# ============================================================

def get_current_time(city: str) -> dict:
    """
    Returns the current local time in a specified city.
    """
    # Mock return value
    return {
        "status": "success",
        "city": city,
        "time": "10:30 AM"
    }


# ============================================================
# Tool 2: Fetch Users
# ============================================================

def fetch_users(
    query_filter: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """
    Fetches user details from the MongoDB Atlas 'users'
    collection.

    Excludes sensitive fields like 'password'.

    Args:
        query_filter:
            Optional MongoDB filter.

            Example:
            {"email": "john@example.com"}

            If omitted, all users are returned.
    """

    try:
        # Get common database connection
        db = get_database()

        # Get users collection
        users_collection = db["users"]

        # Exclude password
        projection = {
            "password": 0
        }

        # Use provided filter or fetch all
        search_filter = (
            query_filter
            if query_filter is not None
            else {}
        )

        cursor = users_collection.find(
            search_filter,
            projection
        )

        results = []

        for user in cursor:

            # Convert ObjectId to string
            if "_id" in user:
                user["_id"] = str(user["_id"])

            results.append(user)

        return results

    except Exception as e:
        return [
            {
                "error": str(e)
            }
        ]


# ============================================================
# Tool 3: Fetch Jobs
# ============================================================

def fetch_jobs(
    status: Optional[str] = None
) -> List[Dict[str, Any]]:
    """
    Fetches jobs from the MongoDB 'jobs' collection.

    Args:
        status:
            Optional job status such as 'active',
            'closed', etc.
    """

    try:
        # Reuse the same database connection
        db = get_database()

        jobs_collection = db["jobs"]

        # Build filter
        search_filter = {}

        if status:
            search_filter["status"] = status

        cursor = jobs_collection.find(search_filter)

        results = []

        for job in cursor:

            if "_id" in job:
                job["_id"] = str(job["_id"])

            results.append(job)

        return results

    except Exception as e:
        return [
            {
                "error": str(e)
            }
        ]


# ============================================================
# Root Agent
# ============================================================

root_agent = Agent(
    model="gemini-3.5-flash",
    name="root_agent",
    description=(
        "An assistant that can check the time and "
        "retrieve EasyJob users and job postings."
    ),
    instruction="""
    You are a helpful EasyJob assistant.

    Use get_current_time when the user asks for the
    current time.

    Use fetch_users when the user asks about users,
    candidates, or user details.

    Use fetch_jobs when the user asks about job
    postings or available jobs.

    Never expose sensitive information such as
    passwords.
    """,
    tools=[
        get_current_time,
        fetch_users,
        fetch_jobs
    ],
)