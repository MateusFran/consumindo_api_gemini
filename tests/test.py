import google.generativeai as genai
genai.configure(api_key="AIzaSyDza1SO3MCdOVVthCz8OXd-deJgb7BcJIg")
for m in genai.list_models():
  if 'generateContent' in m.supported_generation_methods:
    print(m.name)