"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

mcp = FastMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


# Module 3a: add the get_my_expense_claims tool below this line.


class GetMyExpenseClaimsInput(BaseModel):
    """The checked input of get_my_expense_claims. Accepts no fields."""
    pass


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """Get the expense claims of the employee who is asking.

    This tool takes no input. The employee is identified by the system automatically.
    
    Returns: A JSON array of expense claim objects, sorted newest first by submission date.
    Each claim has these fields:
    - claim_id: The unique claim identifier (e.g., "EXP-0033")
    - employee_id: The employee who submitted the claim (e.g., "E017")
    - expense_date: The date of the expense in YYYY-MM-DD format (e.g., "2026-12-07")
    - vendor: The vendor or merchant name (e.g., "The Bay Leaf")
    - category: The expense category (e.g., "meal", "local_conveyance", "client_entertainment")
    - amount: The amount in rupees as a numeric string (e.g., "4200")
    - status: The claim status (e.g., "pending", "approved")
    - decided_by: Who approved or rejected the claim, or empty string if pending (e.g., "AUTO-001" or "")
    - submitted_on: The date the claim was submitted in YYYY-MM-DD format (e.g., "2026-12-08")
    
    Returns an empty array [] if the employee has no claims.
    """
    # Read who is asking from the request metadata (set by the desk, never by the model)
    asker_id = asker_id_from(ctx)
    
    # Security: refuse calls without proper identification
    if asker_id is None:
        raise ValueError("No asker identification provided")
    
    logger.info("get_my_expense_claims called by %s", asker_id)
    
    # Construct path to the CSV file (server runs in finnacle_mcp_server/ folder)
    project_root = Path(__file__).parent.parent
    csv_path = project_root / "data" / "expense_claims.csv"
    
    # Read and parse the CSV file
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        all_claims = list(reader)
    
    # Filter to only the asker's claims
    my_claims = [claim for claim in all_claims if claim["employee_id"] == asker_id]
    
    # Sort newest first by submission date
    my_claims.sort(key=lambda c: c["submitted_on"], reverse=True)
    
    # Return as JSON
    return json.dumps(my_claims, ensure_ascii=False)
