
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.models.ticket import Ticket

from backend.app.schemas.ticket import (
    TicketCreate,
    TicketUpdate,
    TicketResponse
)


from fastapi import Depends

from backend.app.core.dependencies import require_roles
router = APIRouter(
    prefix="/api/tickets",
    tags=["Ticket Management"],
    dependencies=[
        Depends(require_roles("support", "admin"))
    ]
)


# 1. CREATE A TICKET
@router.post("/", response_model=TicketResponse)
def create_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db)
):

    new_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status="Open"
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket


# 2. VIEW ALL TICKETS
@router.get("/", response_model=list[TicketResponse])
def get_all_tickets(
    db: Session = Depends(get_db)
):

    return db.query(Ticket).order_by(
        Ticket.id.desc()
    ).all()


# 3. VIEW ONE TICKET
@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if ticket is None:

        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket


# 4. UPDATE A TICKET
@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: int,
    updated_data: TicketUpdate,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if ticket is None:

        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    changes = updated_data.model_dump(
        exclude_unset=True
    )

    for key, value in changes.items():

        if value is not None:
            setattr(ticket, key, value)

    db.commit()
    db.refresh(ticket)

    return ticket


# 5. DELETE A TICKET
@router.delete("/{ticket_id}")
def delete_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if ticket is None:

        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    db.delete(ticket)
    db.commit()

    return {
        "message": "Ticket deleted successfully",
        "ticket_id": ticket_id
    }
