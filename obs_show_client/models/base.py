from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class Model(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,  # 允许通过别名或实际字段名设置值
        alias_generator=to_camel,  # 自动将下划线命名转换为小驼峰命名
    )
