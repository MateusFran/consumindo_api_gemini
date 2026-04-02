import pandas as pd
import google.generativeai as genai

# Substitua pela sua chave do Google AI Studio
GOOGLE_API_KEY = "AIzaSyDza1SO3MCdOVVthCz8OXd-deJgb7BcJIg"
genai.configure(api_key=GOOGLE_API_KEY)

# Usando o gemini-2.5-flash
model = genai.GenerativeModel('gemini-2.5-flash')

def load_users(file_path):
    df = pd.read_csv(file_path, sep=';')
    
    df = df.dropna(axis=1, how='all')
    return df.to_dict(orient='records')

def generate_ai_messages(user):
    # .get() para evitar que o código quebre caso falte algum dado
    name = user.get('name', 'Usuário')
    interests = user.get('interests', 'Tecnologia')
    
    prompt = f"Crie uma mensagem curta e empolgante para o usuário {name} sobre seu interesse em {interests}."
    
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Erro ao gerar conteúdo: {e}"

def insert_messages_into_csv(users):
    for user in users:
        print(f"Processando: {user.get('name')}...")
        messages = generate_ai_messages(user)
        user['messages'] = messages
        print(f"Mensagem gerada: {messages}\n")

    # Salva o resultado
    df_result = pd.DataFrame(users)
    df_result.to_csv('SDW2023_with_messages.csv', index=False, sep=';', encoding='utf-8')
    print("Processo concluído! Arquivo 'SDW2023_with_messages.csv' gerado.")

if __name__ == "__main__":
    users_list = load_users('SDW2023.csv')
    insert_messages_into_csv(users_list)