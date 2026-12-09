from sqlalchemy import select, func
from src.repository.base_repo import BaseRepository
from src.models.monitor import Monitor

class MonitorRepository(BaseRepository):
    model = Monitor

    async def get_user_monitors(self, user_id: int, limit: int, offset: int) -> list[Monitor]:
        query = (
            select(self.model)
            .where(self.model.user_id == user_id)
            .order_by(self.model.created_at.desc())
            .limit(limit)
            .offset(offset)
        )
        result = await self.session.execute(query)
        return list(result.scalars().all())


    async def count_user_monitors(self, user_id: int) -> int:
        result = await self.session.execute(select(func.count()).select_from(self.model).where(self.model.user_id == user_id))
        return result.scalar_one()


    async def get_active_monitors(self,) -> list[Monitor]:
        result = await self.session.execute(select(self.model).where(self.model.is_active == True))
        return result.scalars().all()