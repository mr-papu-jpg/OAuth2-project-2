# OAuth2-project

We created a somewhat complex authentication system in FastAPI, implementing a password creation function to make the program more secure.

## Technologies:

* fastapi

* uvicorn

* passlib

## Updates:

* *20/01/2026*: Basic creation of a project, the basis of the project.

## Comands:

* To turn on the server:

```bash
uvicorn main:app --reload
```

* This command is for going to the profile, but it will give an error if you don't create the TOKEN first:

```bash
http :8000/perfil
```

* Command to create the Token:

```bash
TOKEN=$(http --form POST :8000/token username=Ang password=11092003 | jq -r .access_token)
```

* True command to enter the profile:

```bash
http :8000/perfil "Authorization: Bearer $TOKEN"
```

### All made in Termux

### @User: mr-papu-jpg
