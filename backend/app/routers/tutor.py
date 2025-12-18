"""AI Tutor chat endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.deps import get_current_user, get_student_only
from app.models import TutorMessage
from app.schemas import TutorChatSession, TutorMessageRequest, TutorMessageResponse
from app.services.rag_engine import get_rag_engine

router = APIRouter(prefix="/tutor", tags=["tutor"])


@router.post("/chat", response_model=TutorMessageResponse)
async def chat_with_tutor(
    request: TutorMessageRequest,
    current_user: dict = Depends(get_student_only),
    db: AsyncSession = Depends(get_db),
) -> TutorMessageResponse:
    """Send a message to AI tutor and get response."""
    rag_engine = await get_rag_engine()

    # Generate tutor response using RAG
    response_text, rag_context = await rag_engine.generate_tutor_response(
        request.message,
        request.language,
        request.subject_id,
        include_rag=True,
    )

    # Store user message
    user_msg = TutorMessage(
        student_id=current_user["user_id"],
        subject_id=request.subject_id,
        role="user",
        content=request.message,
        language=request.language,
    )
    db.add(user_msg)

    # Store tutor response
    tutor_msg = TutorMessage(
        student_id=current_user["user_id"],
        subject_id=request.subject_id,
        role="assistant",
        content=response_text,
        language=request.language,
        rag_context=rag_context,
    )
    db.add(tutor_msg)

    await db.commit()
    await db.refresh(tutor_msg)

    return TutorMessageResponse.model_validate(tutor_msg)


@router.get("/chat-history", response_model=TutorChatSession)
async def get_chat_history(
    subject_id: int | None = None,
    limit: int = 20,
    current_user: dict = Depends(get_student_only),
    db: AsyncSession = Depends(get_db),
) -> TutorChatSession:
    """Get chat history with tutor."""
    stmt = select(TutorMessage).where(TutorMessage.student_id == current_user["user_id"])

    if subject_id:
        stmt = stmt.where(TutorMessage.subject_id == subject_id)

    stmt = stmt.order_by(TutorMessage.created_at.desc()).limit(limit)

    result = await db.execute(stmt)
    messages = result.scalars().all()

    # Reverse to get chronological order
    messages = list(reversed(messages))

    return TutorChatSession(
        messages=[TutorMessageResponse.model_validate(msg) for msg in messages],
        context="Chat history loaded",
    )


@router.post("/clear-history")
async def clear_chat_history(
    current_user: dict = Depends(get_student_only),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Clear chat history for student."""
    stmt = select(TutorMessage).where(TutorMessage.student_id == current_user["user_id"])
    result = await db.execute(stmt)
    messages = result.scalars().all()

    count = len(messages)
    for msg in messages:
        await db.delete(msg)

    await db.commit()

    return {"cleared": count}
