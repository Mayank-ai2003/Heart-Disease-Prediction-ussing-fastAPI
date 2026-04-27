import os
import onnxruntime as rt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_model(model_name):
    path = os.path.join(BASE_DIR, "models", model_name)

    print(f"Loading model from: {path}")  # DEBUG

    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Model not found at {path}")

    return rt.InferenceSession(path, providers=["CPUExecutionProvider"])


session_xgb = load_model("heart_xgb.onnx")
input_name_xgb = session_xgb.get_inputs()[0].name





# import os
# import onnxruntime as rt

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# def load_model(model_name):
#     path = os.path.join(BASE_DIR, "models", model_name)

#     if not os.path.exists(path):
#         raise FileNotFoundError(f"Model not found at {path}")

#     return rt.InferenceSession(path, providers=["CPUExecutionProvider"])

# session = load_model("heart_xgb.onnx")
# input_name = session.get_inputs()[0].name