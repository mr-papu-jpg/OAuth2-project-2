from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from datetime import datetime, timedelta
from passlib.context import CryptContext
import jwt

# 1. CONFIGURACIÓN INICIAL
app = FastAPI()

SECRET_KEY = "mi_llave_secreta_para_firmar_tokens"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 10

# Motor para encriptar contraseñas
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# Portero de FastAPI para buscar el token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 2. BASE DE DATOS FICTICIA
# Guardaremos el usuario con su contraseña ya encriptada (Hash)
password_admin_hash = pwd_context.hash("11092003")
db_usuarios = {
    "Ang": {"username": "Ang", "pass_hash": password_admin_hash}
}

# 3. FUNCIONES DE APOYO (Lógica de seguridad)
def crear_token(data: dict):
    datos_copia = data.copy()
    expiracion = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    datos_copia.update({"exp": expiracion})
    return jwt.encode(datos_copia, SECRET_KEY, algorithm=ALGORITHM)

# 4. RUTA DE LOGIN (Genera el Token)
@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    usuario = db_usuarios.get(form_data.username)
    
    # Verificamos si existe el usuario y si la clave coincide con el hash
    if not usuario or not pwd_context.verify(form_data.password, usuario["pass_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas"
        )
    
    # Si todo es correcto, creamos el JWT
    token = crear_token({"sub": usuario["username"]})
    return {"access_token": token, "token_type": "bearer"}

# 5. RUTA PROTEGIDA (Usa el Token)
@app.get("/perfil")
def ver_perfil(token: str = Depends(oauth2_scheme)):
    try:
        # Intentamos decodificar el token para ver si es válido
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        return {"mensaje": f"Bienvenido {username}, estás en una zona privada"}
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado"
        )

