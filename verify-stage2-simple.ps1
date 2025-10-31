# Stage 2 Verification Script - Simple Version
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "STAGE 2 VERIFICATION" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

$passed = 0
$failed = 0

# Backend Check
Write-Host "[1/5] Checking Backend Server..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/health" -Method GET -TimeoutSec 3
    Write-Host "  SUCCESS - Backend is running" -ForegroundColor Green
    $passed++
} catch {
    Write-Host "  FAILED - Backend is not running" -ForegroundColor Red
    $failed++
}

# Users Endpoint Check
Write-Host "`n[2/5] Checking Users Registration..." -ForegroundColor Yellow
try {
    $testUser = @{
        email = "verify_$(Get-Date -Format 'yyyyMMddHHmmss')@test.com"
        password = "test123"
        full_name = "Test User"
    } | ConvertTo-Json
    
    $user = Invoke-RestMethod -Uri "http://localhost:8000/users/register" -Method POST -ContentType "application/json" -Body $testUser -ErrorAction Stop
    Write-Host "  SUCCESS - User registration working" -ForegroundColor Green
    $passed++
} catch {
    Write-Host "  FAILED - User registration not working" -ForegroundColor Red
    $failed++
}

# Products Endpoint Check
Write-Host "`n[3/5] Checking Products Endpoint..." -ForegroundColor Yellow
try {
    $products = Invoke-RestMethod -Uri "http://localhost:8000/products" -Method GET -TimeoutSec 3
    Write-Host "  SUCCESS - Products endpoint working ($($products.products.Count) products)" -ForegroundColor Green
    $passed++
} catch {
    Write-Host "  FAILED - Products endpoint not working" -ForegroundColor Red
    $failed++
}

# Frontend Check
Write-Host "`n[4/5] Checking Frontend Server..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:3000" -UseBasicParsing -TimeoutSec 3 -Method Head
    Write-Host "  SUCCESS - Frontend is running" -ForegroundColor Green
    $passed++
} catch {
    Write-Host "  FAILED - Frontend is not running" -ForegroundColor Red
    $failed++
}

# File Structure Check
Write-Host "`n[5/5] Checking File Structure..." -ForegroundColor Yellow
$requiredFiles = @(
    "frontend\src\features\products\components\ProductCard.tsx",
    "frontend\src\features\products\components\ProductsList.tsx",
    "frontend\src\features\products\components\pages\ProductsPage.tsx",
    "frontend\src\features\products\components\pages\ProductDetailPage.tsx",
    "frontend\src\shared\services\apiClient.ts",
    "frontend\src\shared\types\index.ts"
)

$allExist = $true
foreach ($file in $requiredFiles) {
    if (-not (Test-Path $file)) {
        $allExist = $false
        break
    }
}

if ($allExist) {
    Write-Host "  SUCCESS - All required files exist" -ForegroundColor Green
    $passed++
} else {
    Write-Host "  FAILED - Some files are missing" -ForegroundColor Red
    $failed++
}

# Summary
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "RESULTS: $passed passed, $failed failed" -ForegroundColor $(if ($failed -eq 0) { "Green" } else { "Yellow" })
Write-Host "============================================" -ForegroundColor Cyan

if ($failed -eq 0) {
    Write-Host "`nSTATUS: STAGE 2 IS COMPLETE!" -ForegroundColor Green
    Write-Host "Ready to continue to Stage 3`n" -ForegroundColor Green
} else {
    Write-Host "`nSTATUS: Some components need attention" -ForegroundColor Yellow
    Write-Host "Please check the failed items above`n" -ForegroundColor Yellow
}

Write-Host "Quick Links:" -ForegroundColor Cyan
Write-Host "  Backend:  http://localhost:8000" -ForegroundColor White
Write-Host "  API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host "  Frontend: http://localhost:3000`n" -ForegroundColor White

