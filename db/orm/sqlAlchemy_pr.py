"""
    [파이썬 Warmup]
    ORM 코드 정리
"""

# SQLAlchemy
from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column, Session

engine = create_engine("sqlite://~~", echo=True) # echo True를 활용하여 실제로 수행하는 작업에 대해 상세한 정보를 알 수 있다.

class Base(DeclarativeBase) : 
    """
        공통 설정을 넣을 수 있음 
        ex) created_at : Mapped[datetime]
    """
    pass

class User(Base) : 
    # table 이름 설정
    __tablename__ = "user"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(50), nullable=False)
    email : Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password : Mapped[str] = mapped_column(String(500), nullable=False)
    
    def __repr__(self) -> str: 
        return f"<User(id={self.id}, name={self.name}, email={self.email}, password={self.password})"
    

    
"""
    이미 table이 생성되어 있다면 create_all은 사용하지 않음
    그냥 Session을 열어 기존 테이블에 조회/삽입/수정을 하면 된다.
"""
Base.metadata.create_all(engine)

"""
    create : 데이터 생성
"""
with Session(engine) as session: 
    anthony = User(name="anthony", email="anthony@naver.com", password="1234")
    johnson = User(name="johnson", email="johnson@naver.com", password="1234")
    
    # 하나씩 
    #session.add(anthony)
    #session.add(johnson)
    
    # 한번에
    session.add_all(
        [
            User(name="anthony", email="anthony@naver.com", password="1234"),
            User(name="johnson", email="johnson@naver.com", password="1234")
        ]
    )
    
    session.commit()
    
    
"""
    함수화 
    session 관리는 어디서? -> 클래스 초기화(생성) 시 전달받기
"""

class sql_repo : 
    def __init__(self, session: Session) : 
        self.session = session
        
    def add_user(self, session: Session, user: User) :
        session.add(user)