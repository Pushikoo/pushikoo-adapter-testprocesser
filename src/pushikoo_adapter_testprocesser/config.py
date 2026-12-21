from pydantic import BaseModel, Field


class AdapterConfig(BaseModel):
    field1: float = Field(1, description="兼容旧示例的插件级字段，不参与替换")


class InstanceConfig(BaseModel):
    field1: float = Field(1, description="兼容旧示例的实例级字段，不参与替换")
