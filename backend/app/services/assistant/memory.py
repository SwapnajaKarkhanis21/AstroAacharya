from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from collections import defaultdict, deque

from sqlalchemy.orm import Session

from backend.app.models import AssistantLog
from backend.app.database import get_db


class AssistantMemory:
    """Manages conversation memory and context for the assistant."""
    
    def __init__(self, max_history: int = 10):
        self.max_history = max_history
        self.conversation_history = defaultdict(lambda: deque(maxlen=max_history))
        self.user_context = defaultdict(dict)
    
    def add_to_history(
        self,
        user_id: int,
        query: str,
        response: str,
        intent: str,
        language: str = "en",
        db: Optional[Session] = None
    ) -> None:
        """
        Add interaction to conversation history.
        
        Args:
            user_id: User ID
            query: User's query
            response: Assistant's response
            intent: Detected intent
            language: Query language
            db: Database session (optional)
        """
        # Add to in-memory history
        self.conversation_history[user_id].append({
            "query": query,
            "response": response,
            "intent": intent,
            "language": language,
            "timestamp": datetime.now().isoformat(),
        })
        
        # Save to database if session provided
        if db:
            try:
                log = AssistantLog(
                    user_id=user_id,
                    query=query,
                    response=response,
                    intent=intent,
                    language=language,
                    created_at=datetime.now(),
                )
                db.add(log)
                db.commit()
            except Exception as e:
                db.rollback()
                print(f"Error saving to database: {e}")
    
    def get_history(self, user_id: int, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Get conversation history for a user.
        
        Args:
            user_id: User ID
            limit: Maximum number of history items to return
        
        Returns:
            List of conversation history items
        """
        history = list(self.conversation_history[user_id])
        if limit:
            history = history[-limit:]
        return history
    
    def get_recent_context(self, user_id: int, num_turns: int = 3) -> Dict[str, Any]:
        """
        Get recent conversation context.
        
        Args:
            user_id: User ID
            num_turns: Number of recent turns to include
        
        Returns:
            Context dictionary
        """
        history = self.get_history(user_id, limit=num_turns)
        
        context = {
            "recent_queries": [item["query"] for item in history],
            "recent_intents": [item["intent"] for item in history],
            "recent_languages": [item["language"] for item in history],
            "last_intent": history[-1]["intent"] if history else None,
            "last_language": history[-1]["language"] if history else "en",
        }
        
        return context
    
    def set_user_context(self, user_id: int, key: str, value: Any) -> None:
        """
        Set a value in user context.
        
        Args:
            user_id: User ID
            key: Context key
            value: Context value
        """
        self.user_context[user_id][key] = value
    
    def get_user_context(self, user_id: int, key: Optional[str] = None) -> Any:
        """
        Get value from user context.
        
        Args:
            user_id: User ID
            key: Context key (if None, returns entire context)
        
        Returns:
            Context value or entire context
        """
        if key:
            return self.user_context[user_id].get(key)
        return self.user_context[user_id]
    
    def clear_history(self, user_id: int) -> None:
        """
        Clear conversation history for a user.
        
        Args:
            user_id: User ID
        """
        self.conversation_history[user_id].clear()
    
    def clear_context(self, user_id: int) -> None:
        """
        Clear user context.
        
        Args:
            user_id: User ID
        """
        self.user_context[user_id].clear()
    
    def get_db_history(self, db: Session, user_id: int, limit: int = 50) -> List[Dict[str, Any]]:
        """
        Get conversation history from database.
        
        Args:
            db: Database session
            user_id: User ID
            limit: Maximum number of records to return
        
        Returns:
            List of conversation logs from database
        """
        try:
            logs = db.query(AssistantLog).filter(
                AssistantLog.user_id == user_id
            ).order_by(AssistantLog.created_at.desc()).limit(limit).all()
            
            return [
                {
                    "id": log.id,
                    "query": log.query,
                    "response": log.response,
                    "intent": log.intent,
                    "language": log.language,
                    "created_at": log.created_at.isoformat() if log.created_at else None,
                }
                for log in logs
            ]
        except Exception as e:
            print(f"Error retrieving from database: {e}")
            return []
    
    def get_statistics(self, db: Session, user_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Get conversation statistics.
        
        Args:
            db: Database session
            user_id: User ID (if None, gets global stats)
        
        Returns:
            Statistics dictionary
        """
        try:
            query = db.query(AssistantLog)
            
            if user_id:
                query = query.filter(AssistantLog.user_id == user_id)
            
            total_logs = query.count()
            
            # Get intent distribution
            intent_counts = defaultdict(int)
            language_counts = defaultdict(int)
            
            for log in query.all():
                intent_counts[log.intent] += 1
                language_counts[log.language] += 1
            
            return {
                "total_conversations": total_logs,
                "intent_distribution": dict(intent_counts),
                "language_distribution": dict(language_counts),
                "most_common_intent": max(intent_counts.items(), key=lambda x: x[1])[0] if intent_counts else None,
                "most_common_language": max(language_counts.items(), key=lambda x: x[1])[0] if language_counts else None,
            }
        except Exception as e:
            print(f"Error retrieving statistics: {e}")
            return {
                "total_conversations": 0,
                "intent_distribution": {},
                "language_distribution": {},
                "most_common_intent": None,
                "most_common_language": None,
            }
    
    def cleanup_old_history(self, days: int = 30) -> None:
        """
        Clean up old in-memory history (not database).
        
        Args:
            days: Number of days to keep history
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        
        for user_id in list(self.conversation_history.keys()):
            filtered_history = deque(maxlen=self.max_history)
            for item in self.conversation_history[user_id]:
                item_date = datetime.fromisoformat(item["timestamp"])
                if item_date > cutoff_date:
                    filtered_history.append(item)
            self.conversation_history[user_id] = filtered_history


# Global memory instance
assistant_memory = AssistantMemory()
