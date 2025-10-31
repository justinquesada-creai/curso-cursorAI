# =========================================
# Script de Prueba de API - E-commerce Evolution
# Stage 2: Testing Users & Products endpoints
# =========================================

Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "E-commerce Evolution - API Tests" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

$BaseUrl = "http://localhost:8000"

# Test 1: Health Check
Write-Host "[1/8] Testing Health Check..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "$BaseUrl/health" -Method GET
    Write-Host "SUCCESS - API is healthy" -ForegroundColor Green
    $health | ConvertTo-Json -Depth 3
    Write-Host ""
} catch {
    Write-Host "FAILED: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 2: Root endpoint
Write-Host "[2/8] Testing Root Endpoint..." -ForegroundColor Yellow
try {
    $root = Invoke-RestMethod -Uri "$BaseUrl/" -Method GET
    Write-Host "SUCCESS - API is running" -ForegroundColor Green
    Write-Host "Version: $($root.version)" -ForegroundColor Cyan
    Write-Host "Stage: $($root.stage.name)" -ForegroundColor Cyan
    Write-Host ""
} catch {
    Write-Host "FAILED: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 3: List Products
Write-Host "[3/8] Testing List Products..." -ForegroundColor Yellow
try {
    $products = Invoke-RestMethod -Uri "$BaseUrl/products?limit=3" -Method GET
    Write-Host "SUCCESS - Found $($products.products.Count) products" -ForegroundColor Green
    foreach ($p in $products.products) {
        Write-Host "  - [$($p.id)] $($p.name) - $($p.price)" -ForegroundColor Cyan
    }
    Write-Host ""
} catch {
    Write-Host "FAILED: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 4: Get Single Product
Write-Host "[4/8] Testing Get Product by ID..." -ForegroundColor Yellow
try {
    $product = Invoke-RestMethod -Uri "$BaseUrl/products/1" -Method GET
    Write-Host "SUCCESS - Product found" -ForegroundColor Green
    Write-Host "  Name: $($product.name)" -ForegroundColor Cyan
    Write-Host "  Price: `$$($product.price)" -ForegroundColor Cyan
    Write-Host "  Category: $($product.category)" -ForegroundColor Cyan
    Write-Host ""
} catch {
    Write-Host "FAILED: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 5: Register New User
Write-Host "[5/8] Testing User Registration..." -ForegroundColor Yellow
$timestamp = Get-Date -Format "yyyyMMddHHmmss"
$testEmail = "testuser_$timestamp@example.com"
$newUser = @{
    email = $testEmail
    password = "test123456"
    full_name = "Test User $timestamp"
} | ConvertTo-Json

try {
    $registeredUser = Invoke-RestMethod -Uri "$BaseUrl/users/register" -Method POST -ContentType "application/json" -Body $newUser
    Write-Host "SUCCESS - User registered" -ForegroundColor Green
    Write-Host "  ID: $($registeredUser.id)" -ForegroundColor Cyan
    Write-Host "  Email: $($registeredUser.email)" -ForegroundColor Cyan
    Write-Host "  Name: $($registeredUser.full_name)" -ForegroundColor Cyan
    Write-Host "  Role: $($registeredUser.role)" -ForegroundColor Cyan
    Write-Host ""
    
    $global:testEmail = $testEmail
    $global:testPassword = "test123456"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)" -ForegroundColor Red
    if ($_.ErrorDetails.Message) {
        $errorObj = $_.ErrorDetails.Message | ConvertFrom-Json
        Write-Host "  Detail: $($errorObj.detail)" -ForegroundColor Red
    }
}

# Test 6: Login User
Write-Host "[6/8] Testing User Login..." -ForegroundColor Yellow
if ($global:testEmail) {
    $loginData = @{
        email = $global:testEmail
        password = $global:testPassword
    } | ConvertTo-Json
    
    try {
        $loginResult = Invoke-RestMethod -Uri "$BaseUrl/users/login" -Method POST -ContentType "application/json" -Body $loginData
        Write-Host "SUCCESS - Login successful" -ForegroundColor Green
        Write-Host "  Token: $($loginResult.access_token.Substring(0, 50))..." -ForegroundColor Cyan
        Write-Host "  User: $($loginResult.user.full_name)" -ForegroundColor Cyan
        Write-Host "  Email: $($loginResult.user.email)" -ForegroundColor Cyan
        Write-Host ""
        
        $global:token = $loginResult.access_token
        $global:userId = $loginResult.user.id
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)" -ForegroundColor Red
    }
}

# Test 7: Get User Profile
Write-Host "[7/8] Testing Get User Profile..." -ForegroundColor Yellow
if ($global:userId) {
    try {
        $profile = Invoke-RestMethod -Uri "$BaseUrl/users/profile/$($global:userId)" -Method GET
        Write-Host "SUCCESS - Profile retrieved" -ForegroundColor Green
        Write-Host "  Name: $($profile.full_name)" -ForegroundColor Cyan
        Write-Host "  Email: $($profile.email)" -ForegroundColor Cyan
        Write-Host "  Role: $($profile.role)" -ForegroundColor Cyan
        Write-Host "  Active: $($profile.is_active)" -ForegroundColor Cyan
        Write-Host ""
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)" -ForegroundColor Red
    }
} else {
    Write-Host "SKIPPED - No user ID available" -ForegroundColor Gray
}

# Test 8: Login with Admin
Write-Host "[8/8] Testing Admin Login..." -ForegroundColor Yellow
$adminLogin = @{
    email = "admin@ecommerce.com"
    password = "admin123"
} | ConvertTo-Json

try {
    $adminResult = Invoke-RestMethod -Uri "$BaseUrl/users/login" -Method POST -ContentType "application/json" -Body $adminLogin
    Write-Host "SUCCESS - Admin login successful" -ForegroundColor Green
    Write-Host "  Admin: $($adminResult.user.full_name)" -ForegroundColor Cyan
    Write-Host "  Role: $($adminResult.user.role)" -ForegroundColor Cyan
    Write-Host ""
} catch {
    Write-Host "INFO - Admin account not found (this is normal if not created yet)" -ForegroundColor Gray
    Write-Host ""
}

# Summary
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "Tests Completed!" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "`nQuick Links:" -ForegroundColor Yellow
Write-Host "  - Interactive Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host "  - Alternative Docs: http://localhost:8000/redoc" -ForegroundColor White
Write-Host "  - Frontend: http://localhost:5173`n" -ForegroundColor White

