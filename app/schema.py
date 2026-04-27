from pydantic import BaseModel, Field
from typing import Annotated


# -------- Heart --------

class HeartInput(BaseModel):
    Chest_Pain: Annotated[int, Field(..., ge=0, le=1)]
    Shortness_of_Breath: Annotated[int, Field(..., ge=0, le=1)]
    Fatigue: Annotated[int, Field(..., ge=0, le=1)]
    Palpitations: Annotated[int, Field(..., ge=0, le=1)]
    Dizziness: Annotated[int, Field(..., ge=0, le=1)]
    Swelling: Annotated[int, Field(..., ge=0, le=1)]
    Pain_Arms_Jaw_Back: Annotated[int, Field(..., ge=0, le=1)]
    Cold_Sweats_Nausea: Annotated[int, Field(..., ge=0, le=1)]
    High_BP: Annotated[int, Field(..., ge=0, le=1)]
    High_Cholesterol: Annotated[int, Field(..., ge=0, le=1)]
    Diabetes: Annotated[int, Field(..., ge=0, le=1)]
    Smoking: Annotated[int, Field(..., ge=0, le=1)]
    Obesity: Annotated[int, Field(..., ge=0, le=1)]
    Sedentary_Lifestyle: Annotated[int, Field(..., ge=0, le=1)]
    Family_History: Annotated[int, Field(..., ge=0, le=1)]
    Chronic_Stress: Annotated[int, Field(..., ge=0, le=1)]
    Gender: Annotated[int, Field(..., ge=0, le=1, example=1)]
    Age: Annotated[int, Field(..., ge=1, le=120, example=45)]

# ['Chest_Pain',
#  'Shortness_of_Breath',
#  'Fatigue',
#  'Palpitations',
#  'Dizziness',
#  'Swelling',
#  'Pain_Arms_Jaw_Back',
#  'Cold_Sweats_Nausea',
#  'High_BP',
#  'High_Cholesterol',
#  'Diabetes',
#  'Smoking',
#  'Obesity',
#  'Sedentary_Lifestyle',
#  'Family_History',
#  'Chronic_Stress',
#  'Gender',
#  'Age']
