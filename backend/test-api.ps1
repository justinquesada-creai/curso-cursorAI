# =========================================
# Script de Prueba de API - E-commerce Evolution
# Stage 2: Testing Users & Products endpoints
# =========================================

Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "🚀 E-commerce Evolution - API Tests" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

# Función auxiliar para mostrar resultados
function Show-Result {
    param($Title, $Result)
    Write-Host "`n✅ $Title" -ForegroundColor Green
    Write-Host "----------------------------------------" -ForegroundColor Gray
    $Result | ConvertTo-Json -Depth 5
    Write-Host "----------------------------------------`n" -ForegroundColor Gray
}

function Show-Error {
    param($Title, $Error)
    Write-Host "`n❌ $Title" -ForegroundColor Red
    Write-Host "----------------------------------------" -ForegroundColor Gray
    Write-Host $Error -ForegroundColor Red
    Write-Host "----------------------------------------`n" -ForegroundColor Gray
}

# Test 1: Health Check
Write-Host "📊 Test 1: Health Check" -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/health" -Method GET
    Show-Result "Health Check" $health
} catch {
    Show-Error "Health Check Failed" $_.Exception.Message
}

# Test 2: Root endpoint
Write-Host "🏠 Test 2: Root Endpoint" -ForegroundColor Yellow
try {
    $root = Invoke-RestMethod -Uri "http://localhost:8000" -Method GET
    Show-Result "Root Info" $root
} catch {
    Show-Error "Root Endpoint Failed" $_.Exception.Message
}

# Test 3: List Products
Write-Host "📦 Test 3: List Products" -ForegroundColor Yellow
try {
    $products = Invoke-RestMethod -Uri "http://localhost:8000/products?limit=5" -Method GET
    Show-Result "Products List (First 5)" $products
} catch {
    Show-Error "Products List Failed" $_.Exception.Message
}

# Test 4: Get Single Product
Write-Host "🔍 Test 4: Get Product by ID (ID=1)" -ForegroundColor Yellow
try {
    $product = Invoke-RestMethod -Uri "http://localhost:8000/products/1" -Method GET
    Show-Result "Product Details" $product
} catch {
    Show-Error "Get Product Failed" $_.Exception.Message
}

# Test 5: Register New User
Write-Host "👤 Test 5: Register New User" -ForegroundColor Yellow
$timestamp = Get-Date -Format "yyyyMMddHHmmss"
$newUser = @{
    email = "testuser_$timestamp@example.com"
    password = "test123456"
    full_name = "Test User $timestamp"
} | ConvertTo-Json

try {
    $registeredUser = Invoke-RestMethod -Uri "http://localhost:8000/users/register" -Method POST -ContentType "application/json" -Body $newUser
    Show-Result "User Registered" $registeredUser
    
    # Guardar email para login test
    $global:testEmail = "testuser_$timestamp@example.com"
} catch {
    Show-Error "User Registration Failed" $_.Exception.Message
}

# Test 6: Login User
Write-Host "🔐 Test 6: Login User" -ForegroundColor Yellow
if ($global:testEmail) {
    $loginData = @{
        email = $global:testEmail
        password = "test123456"
    } | ConvertTo-Json
    
    try {
        $loginResult = Invoke-RestMethod -Uri "http://localhost:8000/users/login" -Method POST -ContentType "application/json" -Body $loginData
        Show-Result "Login Success" $loginResult
        
        # Guardar token y user_id
        $global:token = $loginResult.access_token
        $global:userId = $loginResult.user.id
        
        Write-Host "🎫 Token: $($global:token.Substring(0, 50))..." -ForegroundColor Magenta
    } catch {
        Show-Error "Login Failed" $_.Exception.Message
    }
}

# Test 7: Get User Profile
Write-Host "👥 Test 7: Get User Profile" -ForegroundColor Yellow
if ($global:userId) {
    try {
        $profile = Invoke-RestMethod -Uri "http://localhost:8000/users/profile/$($global:userId)" -Method GET
        Show-Result "User Profile" $profile
    } catch {
        Show-Error "Get Profile Failed" $_.Exception.Message
    }
}

# Test 8: Login with Admin (if exists)
Write-Host "🔑 Test 8: Login with Admin Account" -ForegroundColor Yellow
$adminLogin = @{
    email = "admin@ecommerce.com"
    password = "admin123"
} | ConvertTo-Json

try {
    $adminResult = Invoke-RestMethod -Uri "http://localhost:8000/users/login" -Method POST -ContentType "application/json" -Body $adminLogin
    Show-Result "Admin Login Success" $adminResult
} catch {
    Show-Error "Admin Login Failed (might not exist yet)" $_.Exception.Message
}

# Summary
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "📋 Tests Completed!" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "`nTip: Open http://localhost:8000/docs for interactive API documentation`n" -ForegroundColor Yellow

