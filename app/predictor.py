from app.model_loader import session_xgb, input_name_xgb
from app.config import THRESHOLD_XGB, COLUMNS
from app.preprocessing import preprocess


def predict_heart(data):
    try:
        values = []
        for col in COLUMNS:
            if col not in data:
                raise ValueError(f"Missing column: {col}")
            values.append(data[col])

        arr = preprocess(values)

        output = session_xgb.run(None, {input_name_xgb: arr})

        outputs_info = session_xgb.get_outputs()

        if "prob" in outputs_info[1].name.lower():
            prob = float(output[1][0][1])
            label = int(output[0][0])
        else:
            prob = float(output[0][0][1])
            label = int(output[1][0])

        risk = "High Risk" if prob > THRESHOLD_XGB else "Low Risk"

        return {
            "prediction": label,
            "probability": prob,
            "risk": risk
        }

    except Exception as e:
        return {"error": str(e)}
    




# from app.model_loader import session, input_name
# from app.config import COLUMNS, THRESHOLD
# from app.preprocessing import preprocess

# def predict_heart(data_dict):
#     try:
#         values = [data_dict[col] for col in COLUMNS]

#         arr = preprocess(values)

#         output = session.run(None, {input_name: arr})

#         # Handle ONNX output safely
#         try:
#             label = int(output[0][0])
#             prob = float(output[1][0][1])
#         except:
#             prob = float(output[0][0][1])
#             label = int(prob > THRESHOLD)

#         risk = "High Risk 🔴" if prob > THRESHOLD else "Low Risk 🟢"

#         return {
#             "prediction": label,
#             "probability": prob,
#             "risk": risk
#         }

#     except Exception as e:
#         return {"error": str(e)}