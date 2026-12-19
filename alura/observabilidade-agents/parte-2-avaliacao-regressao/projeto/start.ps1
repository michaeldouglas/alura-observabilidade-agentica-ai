param([switch]$Down, [switch]$Evaluate, [switch]$Test, [switch]$RemoveVolumes, [switch]$PrepareOnly)

$ErrorActionPreference = "Stop"
$courseRoot = Get-Item $PSScriptRoot
while ($courseRoot -and -not (
    (Test-Path (Join-Path $courseRoot.FullName "parte-1-observabilidade")) -and
    (Test-Path (Join-Path $courseRoot.FullName "parte-2-avaliacao-regressao")) -and
    (Test-Path (Join-Path $courseRoot.FullName "parte-3-producao-confiabilidade"))
)) {
    $courseRoot = $courseRoot.Parent
    if (-not $courseRoot) { throw "Não encontrei a raiz do curso (pastas das três partes)." }
}
$runtimeDir = Join-Path $courseRoot.FullName ".runtime\langfuse"
$composeFile = Join-Path $runtimeDir "docker-compose.yml"
$infraEnv = Join-Path $runtimeDir ".env"
$courseEnv = Join-Path $PSScriptRoot ".env"
$langfuseTag = "v4.101.0"
$langfuseComposeUrl = "https://raw.githubusercontent.com/langfuse/langfuse/$langfuseTag/docker-compose.yml"

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    throw "Docker Desktop e Docker Compose v2 precisam estar instalados e ativos."
}

New-Item -ItemType Directory -Force -Path $runtimeDir | Out-Null
if (-not (Test-Path $composeFile)) {
    Write-Host "Baixando o Compose oficial do Langfuse $langfuseTag..."
    Invoke-WebRequest -Uri $langfuseComposeUrl -OutFile $composeFile
}

if (-not (Test-Path $infraEnv)) {
    function New-Secret([int]$bytes) {
        $buffer = New-Object byte[] $bytes
        $rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
        $rng.GetBytes($buffer)
        $rng.Dispose()
        return [BitConverter]::ToString($buffer).Replace("-", "").ToLowerInvariant()
    }
    $postgres = New-Secret 16
    $minio = New-Secret 16
    @(
        "NEXTAUTH_URL=http://localhost:3000"
        "LANGFUSE_IMAGE_TAG=4.101.0"
        "DATABASE_URL=postgresql://postgres:$postgres@postgres:5432/postgres"
        "POSTGRES_PASSWORD=$postgres"
        "SALT=$(New-Secret 16)"
        "ENCRYPTION_KEY=$(New-Secret 32)"
        "NEXTAUTH_SECRET=$(New-Secret 32)"
        "CLICKHOUSE_PASSWORD=$(New-Secret 16)"
        "REDIS_AUTH=$(New-Secret 16)"
        "MINIO_ROOT_PASSWORD=$minio"
        "LANGFUSE_S3_EVENT_UPLOAD_SECRET_ACCESS_KEY=$minio"
        "LANGFUSE_S3_MEDIA_UPLOAD_SECRET_ACCESS_KEY=$minio"
        "LANGFUSE_S3_BATCH_EXPORT_SECRET_ACCESS_KEY=$minio"
    ) | Set-Content -Path $infraEnv -Encoding ascii
}

if (-not (Test-Path $courseEnv)) {
    Copy-Item (Join-Path $PSScriptRoot ".env.example") $courseEnv
}

$arguments = @(
    "compose", "--project-name", "curso-agentes",
    "--project-directory", $PSScriptRoot,
    "--env-file", $infraEnv,
    "--env-file", $courseEnv,
    "-f", $composeFile,
    "-f", (Join-Path $PSScriptRoot "docker-compose.yml")
)

if ($PrepareOnly) {
    Write-Host "Preparação concluída. Na pasta projeto, execute este comando para subir a stack:"
    Write-Host "docker compose --project-name curso-agentes --project-directory . --env-file ..\..\.runtime\langfuse\.env --env-file .env -f ..\..\.runtime\langfuse\docker-compose.yml -f docker-compose.yml up --build -d"
    return
}

if ($Down) {
    $arguments += "down"
    if ($RemoveVolumes) { $arguments += "-v" }
} elseif ($Evaluate) {
    $arguments += @("run", "--rm", "-e", "AGENT_MODE=mock", "agente", "python", "-m", "app.evaluate")
} elseif ($Test) {
    $arguments += @("run", "--rm", "-e", "AGENT_MODE=mock", "agente", "python", "-m", "pytest", "-q")
} else {
    $arguments += @("up", "--build", "-d")
}

Push-Location $PSScriptRoot
try {
    & docker @arguments
    if ($LASTEXITCODE -ne 0) { throw "docker compose terminou com código $LASTEXITCODE" }
} finally {
    Pop-Location
}

if (-not ($Down -or $Evaluate -or $Test)) {
    Write-Host ""
    Write-Host "Langfuse: http://localhost:3000"
    Write-Host "API:      http://localhost:8000/docs"
    Write-Host "Jaeger:   http://localhost:16686"
    Write-Host ""
    Write-Host "Configure OPENAI_API_KEY em .env. Crie uma conta e um projeto no Langfuse, copie as chaves de API para .env e rode .\start.ps1 novamente para habilitar os traces do agente."
}
