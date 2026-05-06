"""
日志
"""
import logging
import os
from utils.path_tool import get_abs_path
from datetime import datetime
"""
from 查找包：绝对导入sys.path下查找，相对导入：从当前目录下查找
工作目录
"""

# 日志保存的根目录
LOG_ROOT = get_abs_path("logs")

# 确保日志目录存在, 不存在创建
os.makedirs(LOG_ROOT, exist_ok=True)

# 日志的格式配置 levelname: error info(正常信息) debug(废话)
DEFAULT_LOG_FORMAT = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d -  %(message)s'
)


#
def get_logger(
        name: str = "agent",
        console_level: int = logging.INFO,
        file_level: int = logging.DEBUG,
        log_file=None
) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # 避免重复添加Handler, 因为不只一个文件用logger好几个文件都导入logger会导致打印很多次
    if logger.hasHandlers():
        return logger

    # 配置控制台Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(console_handler)

    # 文件Handler
    if not log_file:    # 日志文件的存放路径
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y%m%d%H%M%S')}.log")

    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(file_handler)

    return logger


"""
log对象有两个Handler：控制台Handler、文件Handler
调用log时控制台会显示，文件会保存
"""

# 快捷获取日志器
logger = get_logger()

"""
如何调用：from 文件 import logger
"""


# test
# 通过级别可以控制哪些日志在控制台输出
# if __name__ == '__main__':
#     logger.info("信息日志")
#     logger.error("错误日志")
#     logger.warning("警告日志")
#     logger.debug("调试日志")





