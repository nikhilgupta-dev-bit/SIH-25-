"""
FarmVerse - Agriculture Chatbot API
Main FastAPI application with multilingual support, voice integration, and image processing
"""

from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import os
from dotenv import load_dotenv
import logging
from typing import Optional, Dict, Any, List

from app.services.chat_service import ChatService
from app.services.voice_service import VoiceService
from app.services.image_service import ImageService
from app.services.language_service import LanguageService
from app.models.chat_models import (
    ChatRequest, 
    ChatResponse, 
    VoiceChatRequest, 
    VoiceChatResponse,
    ImageChatRequest,
    ImageChatResponse,
    HealthResponse
)
from app.core.config import settings
from app.core.exceptions import ChatbotException
from app.api.agriculture_routes import router as agriculture_router

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Multilingual Agriculture Chatbot with Voice and Image Integration",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
chat_service = ChatService()
voice_service = VoiceService()
image_service = ImageService()
language_service = LanguageService()

# Include additional routes
app.include_router(agriculture_router, prefix="/api/v1", tags=["agriculture"])

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    logger.info("Starting FarmVerse Agriculture Chatbot API")
    await chat_service.initialize()
    await voice_service.initialize()
    await image_service.initialize()
    logger.info("All services initialized successfully")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("Shutting down FarmVerse Agriculture Chatbot API")


@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to FarmVerse Agriculture Chatbot API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        message="FarmVerse API is running",
        version=settings.APP_VERSION
    )


@app.post("/chat/text", response_model=ChatResponse)
async def text_chat(request: ChatRequest):
    """
    Text-based chat endpoint
    Supports both Hindi and English queries
    """
    try:
        # Detect language of the input
        detected_language = language_service.detect_language(request.message)
        logger.info(f"Detected language: {detected_language}")
        
        # Process the chat request
        response = await chat_service.process_text_chat(
            message=request.message,
            language=detected_language,
            user_id=request.user_id,
            context=request.context
        )
        
        return response
        
    except ChatbotException as e:
        logger.error(f"Chatbot error in text chat: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in text chat: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/chat/voice", response_model=VoiceChatResponse)
async def voice_chat(
    audio_file: UploadFile = File(...),
    user_id: Optional[str] = Form(None),
    context: Optional[str] = Form(None)
):
    """
    Voice-based chat endpoint
    Accepts audio file and returns both text and audio response
    """
    try:
        # Validate audio file
        if not audio_file.content_type.startswith('audio/'):
            raise HTTPException(status_code=400, detail="Invalid audio file format")
        
        # Process voice input
        voice_request = VoiceChatRequest(
            audio_file=audio_file,
            user_id=user_id,
            context=context
        )
        
        response = await voice_service.process_voice_chat(voice_request)
        return response
        
    except ChatbotException as e:
        logger.error(f"Chatbot error in voice chat: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in voice chat: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/chat/image", response_model=ImageChatResponse)
async def image_chat(
    image_file: UploadFile = File(...),
    message: Optional[str] = Form("Analyze this agricultural image"),
    user_id: Optional[str] = Form(None),
    context: Optional[str] = Form(None)
):
    """
    Image-based chat endpoint
    Accepts image file with optional text query
    """
    try:
        # Validate image file
        if not image_file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="Invalid image file format")
        
        # Detect language of the message if provided
        detected_language = language_service.detect_language(message) if message else "en"
        
        # Process image chat request
        image_request = ImageChatRequest(
            image_file=image_file,
            message=message,
            user_id=user_id,
            context=context,
            language=detected_language
        )
        
        response = await image_service.process_image_chat(image_request)
        return response
        
    except ChatbotException as e:
        logger.error(f"Chatbot error in image chat: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in image chat: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/languages", response_model=Dict[str, List[str]])
async def get_supported_languages():
    """Get list of supported languages"""
    return {
        "supported_languages": settings.SUPPORTED_LANGUAGES,
        "default_language": settings.DEFAULT_LANGUAGE
    }


@app.get("/chat/history/{user_id}")
async def get_chat_history(user_id: str, limit: int = 10):
    """Get chat history for a user"""
    try:
        history = await chat_service.get_chat_history(user_id, limit)
        return {"history": history}
    except Exception as e:
        logger.error(f"Error retrieving chat history: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to retrieve chat history")


@app.delete("/chat/history/{user_id}")
async def clear_chat_history(user_id: str):
    """Clear chat history for a user"""
    try:
        await chat_service.clear_chat_history(user_id)
        return {"message": "Chat history cleared successfully"}
    except Exception as e:
        logger.error(f"Error clearing chat history: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to clear chat history")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
