# ========================================
# Stage 2 Verification Script
# E-commerce Evolution Project
# ========================================

Write-Host "`n" -NoNewline
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  STAGE 2 VERIFICATION - E-COMMERCE EVOLUTION" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

$results = @{
    backend = @()
    frontend = @()
    integration = @()
}

# ========================================
# 1. Backend Verification
# ========================================
Write-Host "[1/3] Verifying BACKEND..." -ForegroundColor Yellow
Write-Host ""

# Check if backend is running
Write-Host "  - Checking backend server..." -NoNewline
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/health" -Method GET -TimeoutSec 3
    Write-Host " OK" -ForegroundColor Green
    $results.backend += "Backend server: ONLINE"
} catch {
    Write-Host " FAILED" -ForegroundColor Red
    $results.backend += "Backend server: OFFLINE"
}

# Check users endpoints
Write-Host "  - Checking /users/register..." -NoNewline
try {
    $testUser = @{
        email = "verify_$(Get-Date -Format 'yyyyMMddHHmmss')@test.com"
        password = "test123"
        full_name = "Test User"
    } | ConvertTo-Json
    
    $user = Invoke-RestMethod -Uri "http://localhost:8000/users/register" -Method POST -ContentType "application/json" -Body $testUser -ErrorAction Stop
    Write-Host " OK" -ForegroundColor Green
    $results.backend += "User registration: WORKING"
} catch {
    Write-Host " FAILED" -ForegroundColor Red
    $results.backend += "User registration: FAILED"
}

# Check products endpoints
Write-Host "  - Checking /products..." -NoNewline
try {
    $products = Invoke-RestMethod -Uri "http://localhost:8000/products" -Method GET -TimeoutSec 3
    if ($products.products.Count -gt 0) {
        Write-Host " OK ($($products.products.Count) products)" -ForegroundColor Green
        $results.backend += "Products endpoint: WORKING"
    } else {
        Write-Host " WARNING (no products)" -ForegroundColor Yellow
        $results.backend += "Products endpoint: NO DATA"
    }
} catch {
    Write-Host " FAILED" -ForegroundColor Red
    $results.backend += "Products endpoint: FAILED"
}

# ========================================
# 2. Frontend Verification
# ========================================
Write-Host "`n[2/3] Verifying FRONTEND..." -ForegroundColor Yellow
Write-Host ""

# Check if frontend is running
Write-Host "  - Checking frontend server..." -NoNewline
try {
    $response = Invoke-WebRequest -Uri "http://localhost:3000" -UseBasicParsing -TimeoutSec 3 -Method Head
    Write-Host " OK" -ForegroundColor Green
    $results.frontend += "Frontend server: ONLINE"
} catch {
    Write-Host " FAILED" -ForegroundColor Red
    $results.frontend += "Frontend server: OFFLINE"
}

# Check file structure
Write-Host "  - Checking file structure..." -NoNewline
$requiredFiles = @(
    "frontend/src/features/products/components/ProductCard.tsx",
    "frontend/src/features/products/components/ProductsList.tsx",
    "frontend/src/features/products/components/pages/ProductsPage.tsx",
    "frontend/src/features/products/components/pages/ProductDetailPage.tsx",
    "frontend/src/features/products/components/pages/hooks/useProducts.ts",
    "frontend/src/shared/services/apiClient.ts",
    "frontend/src/shared/types/index.ts"
)

$missingFiles = @()
foreach ($file in $requiredFiles) {
    if (-not (Test-Path $file)) {
        $missingFiles += $file
    }
}

if ($missingFiles.Count -eq 0) {
    Write-Host " OK" -ForegroundColor Green
    $results.frontend += "File structure: COMPLETE"
} else {
    Write-Host " FAILED" -ForegroundColor Red
    $results.frontend += "File structure: MISSING $($missingFiles.Count) files"
}

# ========================================
# 3. Integration Verification
# ========================================
Write-Host "`n[3/3] Verifying INTEGRATION..." -ForegroundColor Yellow
Write-Host ""

Write-Host "  - Testing API connection..." -NoNewline
try {
    # Simulate what frontend would do
    $products = Invoke-RestMethod -Uri "http://localhost:8000/products?limit=1" -Method GET
    Write-Host " OK" -ForegroundColor Green
    $results.integration += "API connection: WORKING"
} catch {
    Write-Host " FAILED" -ForegroundColor Red
    $results.integration += "API connection: FAILED"
}

# ========================================
# Results Summary
# ========================================
Write-Host "`n" -NoNewline
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  VERIFICATION RESULTS" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan

Write-Host "`nBACKEND:" -ForegroundColor Yellow
foreach ($result in $results.backend) {
    if ($result -match "ONLINE|WORKING|OK") {
        Write-Host "  ✓ $result" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $result" -ForegroundColor Red
    }
}

Write-Host "`nFRONTEND:" -ForegroundColor Yellow
foreach ($result in $results.frontend) {
    if ($result -match "ONLINE|COMPLETE|OK") {
        Write-Host "  ✓ $result" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $result" -ForegroundColor Red
    }
}

Write-Host "`nINTEGRATION:" -ForegroundColor Yellow
foreach ($result in $results.integration) {
    if ($result -match "WORKING|OK") {
        Write-Host "  ✓ $result" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $result" -ForegroundColor Red
    }
}

# Final Status
Write-Host "`n" -NoNewline
Write-Host "================================================" -ForegroundColor Cyan

$allResults = $results.backend + $results.frontend + $results.integration
$successCount = ($allResults | Where-Object { $_ -match "ONLINE|WORKING|COMPLETE|OK" }).Count
$totalCount = $allResults.Count

if ($successCount -eq $totalCount) {
    Write-Host "  STATUS: ALL TESTS PASSED ($successCount/$totalCount)" -ForegroundColor Green
    Write-Host "  Stage 2 is COMPLETE and READY!" -ForegroundColor Green
} elseif ($successCount -ge ($totalCount * 0.75)) {
    Write-Host "  STATUS: MOSTLY WORKING ($successCount/$totalCount)" -ForegroundColor Yellow
    Write-Host "  Stage 2 needs minor fixes" -ForegroundColor Yellow
} else {
    Write-Host "  STATUS: NEEDS ATTENTION ($successCount/$totalCount)" -ForegroundColor Red
    Write-Host "  Stage 2 requires fixes" -ForegroundColor Red
}

Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Quick Links
Write-Host "QUICK LINKS:" -ForegroundColor Cyan
Write-Host "  Backend API: http://localhost:8000" -ForegroundColor White
Write-Host "  API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host "  Frontend: http://localhost:3000" -ForegroundColor White
Write-Host ""

Write-Host "NEXT STEPS:" -ForegroundColor Cyan
if ($successCount -eq $totalCount) {
    Write-Host "  - Stage 2 is complete!" -ForegroundColor Green
    Write-Host "  - Ready to start Stage 3: Orders and Cart" -ForegroundColor Green
    Write-Host "  - Read: docs/stages/STAGE-3-README.md" -ForegroundColor White
} else {
    Write-Host "  - Fix failing tests above" -ForegroundColor Yellow
    Write-Host "  - Make sure backend is running in another terminal" -ForegroundColor White
    Write-Host "  - Make sure frontend is running in another terminal" -ForegroundColor White
}
Write-Host ""

