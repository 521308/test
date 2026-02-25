from sqlalchemy import select
from database.BaseModel import session, Nomenclature

class SQL:
    @staticmethod
    async def GET_MONENCLATURES_LIST():
        async with session() as ses:
            query = select(Nomenclature)
            request = await ses.execute(query)
            res = request.scalars().all()
        return res


