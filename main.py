import sqlite3
import hashlib

DB_NAME = 'users.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()
    print("База данных инициализирована")

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password, role='user'):
    if role not in ['admin', 'user']:
        print(f"Ошибка: недопустимая роль '{role}'. Используйте 'admin' или 'user'")
        return False
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        password_hash = hash_password(password)
        cursor.execute(
            'INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)',
            (username, password_hash, role)
        )
        conn.commit()
        print(f"Пользователь '{username}' с ролью '{role}' успешно зарегистрирован")
        return True
    except sqlite3.IntegrityError:
        print(f"Ошибка: пользователь с именем '{username}' уже существует")
        return False
    finally:
        conn.close()

def authenticate_user(username, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    password_hash = hash_password(password)
    cursor.execute(
        'SELECT * FROM users WHERE username = ? AND password_hash = ?',
        (username, password_hash)
    )
    
    user = cursor.fetchone()
    conn.close()
    
    if user:
        print(f"Аутентификация успешна! Пользователь: {user['username']}, Роль: {user['role']}")
        return dict(user)
    else:
        print("Ошибка аутентификации: неверное имя пользователя или пароль")
        return None

def check_user_role(username):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT role FROM users WHERE username = ?', (username,))
    result = cursor.fetchone()
    conn.close()
    
    if result:
        role = result['role']
        print(f"Роль пользователя '{username}': {role}")
        return role
    else:
        print(f"Пользователь '{username}' не найден")
        return None

def main():
    print("=" * 50)
    print("Система управления пользователями")
    print("=" * 50)
    print()
    
    init_database()
    print()
    
    print("--- ПРИМЕР 1: Регистрация пользователей ---")
    register_user('admin1', 'admin_password_123', 'admin')
    register_user('user1', 'user_password_456', 'user')
    register_user('user2', 'another_password_789', 'user')
    register_user('admin1', 'duplicate_test', 'admin')
    print()
    
    print("--- ПРИМЕР 2: Аутентификация пользователей ---")
    print("\nВерный логин (admin1):")
    user = authenticate_user('admin1', 'admin_password_123')
    
    print("\nВерный логин (user1):")
    user = authenticate_user('user1', 'user_password_456')
    
    print("\nНеверный пароль:")
    user = authenticate_user('user1', 'wrong_password')
    
    print("\nНесуществующий пользователь:")
    user = authenticate_user('nonexistent', 'password')
    print()
    
    print("--- ПРИМЕР 3: Проверка ролей пользователей ---")
    check_user_role('admin1')
    check_user_role('user1')
    check_user_role('user2')
    check_user_role('nonexistent')
    print()
    
    print("=" * 50)
    print("Демонстрация завершена")
    print("=" * 50)

if __name__ == '__main__':
    main()
