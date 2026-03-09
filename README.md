# Factorial Docker image

Build the Docker image:

```sh
docker build -t factorial-app .
```

Run the container (prints 5! by default):

```sh
docker run --rm factorial-app
```

Pass a different integer to compute another factorial:

```sh
docker run --rm factorial-app 10
```

If you prefer to use the Python inside the venv locally, activate PowerShell with:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
