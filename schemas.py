from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    goal_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    goal_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Foods(BaseModel):
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fat_g: Optional[Union[int, float]]=None


class ReadFoods(BaseModel):
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fat_g: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[datetime.date]=None
    meal_slot: Optional[str]=None
    quantity_servings: Optional[float]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[datetime.date]=None
    meal_slot: Optional[str]=None
    quantity_servings: Optional[float]=None
    class Config:
        from_attributes = True


class WeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[float]=None
    logged_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None


class ReadWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[float]=None
    logged_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    week_start_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoods(BaseModel):
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fat_g: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutFoodsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fat_g: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_slot: Optional[str]=None
    quantity_servings: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_slot: Optional[str]=None
    quantity_servings: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    goal_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    goal_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[Any]=None
    logged_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWeightLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[Any]=None
    logged_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    id: Union[int, float] = Field(...)
    daily_calorie_target: Union[int, float] = Field(...)
    goal_type: str = Field(..., max_length=100)
    created_at_dt: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodsIdQueryParams(BaseModel):
    """Query parameter validation for get_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodsIdQueryParams(BaseModel):
    """Query parameter validation for delete_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
