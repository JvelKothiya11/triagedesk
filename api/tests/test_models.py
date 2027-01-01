import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Comment, Ticket, TicketStatus, User, UserRole


def test_user_defaults_and_unique_email(db_session: Session) -> None:
    user = User(email="alice@example.com", password_hash="hashed")
    db_session.add(user)
    db_session.commit()

    assert user.id is not None
    assert user.role == UserRole.USER
    assert user.created_at is not None

    duplicate = User(email="alice@example.com", password_hash="other")
    db_session.add(duplicate)
    with pytest.raises(IntegrityError):
        db_session.commit()


def test_ticket_defaults_and_relationships(db_session: Session) -> None:
    requester = User(email="bob@example.com", password_hash="hashed")
    db_session.add(requester)
    db_session.commit()

    ticket = Ticket(
        requester_id=requester.id,
        title="Printer offline",
        description="Cannot print from floor 2",
    )
    db_session.add(ticket)
    db_session.commit()

    assert ticket.status == TicketStatus.OPEN
    assert ticket.agent_id is None
    assert ticket.category is None
    assert ticket.priority is None
    assert ticket.requester.email == "bob@example.com"
    assert ticket in requester.requested_tickets


def test_deleting_ticket_cascades_comments(db_session: Session) -> None:
    user = User(email="carol@example.com", password_hash="hashed")
    ticket = Ticket(requester=user, title="VPN down", description="Error 42")
    comment = Comment(ticket=ticket, author=user, body="Restarted router")
    db_session.add_all([user, ticket, comment])
    db_session.commit()

    comment_id = comment.id
    db_session.delete(ticket)
    db_session.commit()

    assert db_session.get(Comment, comment_id) is None
