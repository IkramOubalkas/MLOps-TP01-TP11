# rejoue l'integralite du TP en une commande
Write-Host "=== TP1 MLOps - rejeu automatique ==="

Write-Host "`n--- Etape 1 : generation des donnees ---"
python donnees.py

Write-Host "`n--- Etape 4 : serie de 5 entrainements ---"
foreach ($p in '100 4', '200 8', '300 12', '500 16', '600 24') {
    $a = $p -split ' '
    python src/train.py $a[0] $a[1]
}

Write-Host "`n=== TP1 termine - consultez http://127.0.0.1:5000 ==="
