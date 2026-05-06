"""
为整个工程提供统一的绝对路径
"""
import os


def get_project_root():
    """
    获取工程所在的根目录（因为后面要一直用到）
    :return:字符串根目录
    输出根目录的绝对路径：
    D:\workplace\pythonProject\ai\RAG\P5_Agent项目案例
    """

    # 获取当前文件的绝对路径
    current_file = os.path.abspath(__file__)

    # 获取文件所在的文件夹
    current_dir = os.path.dirname(current_file)

    # 获取工程的根目录：P5_Agent项目案例
    project_root = os.path.dirname(current_dir)

    return project_root


def get_abs_path(relative_path: str) -> str:
    """
    传递相对路径得到绝对路径
    :param relative_path: 相对
    :return:文件的绝对路径
    绝对路径：D:\workplace\pythonProject\ai\RAG\P5_Agent项目案例\config/config.txt
    """
    project_root = get_project_root()

    # 工程根目录与相对路径整合 = 绝对路径
    return os.path.join(project_root, relative_path)


"""
config/config.txt 与 /config/config.txt 的核心区别在于路径类型不同：前者是相对路径，后者是绝对路径，导致它们的起点和解析方式完全不同

"""


# if __name__ == '__main__':
#     re = get_project_root()
#     print("根目录：" + re)
#
#     rs = get_abs_path("logs")
#     print("绝对路径：" + rs)
