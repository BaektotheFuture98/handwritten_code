import logging

def setup_logging():
    logging.basicConfig(
        level=logging.INFO, # INFO 이상만 출력 (INFO, WARNING, ERROR, CRITICAL)
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s" # asctime:로그 발생 시간, levelname:로그 레벨, name: 로거 이름, message: 메시지
    )