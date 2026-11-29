# Reproduce the paper's experiments and regenerate the draft.
# Usage: powershell -ExecutionPolicy Bypass -File run_all.ps1
$ErrorActionPreference = "Stop"

python tests/test_basic.py

# Scaled protocol from README; re-runs until ALL DONE (resumable).
for ($i = 0; $i -lt 80; $i++) {
    $out = python run_experiments.py --net grid2x2 --episodes 40 --episode-len 900 --warmup 90 `
        --budget 280 --seeds 0 1 --eval-seeds 101 102 103 --results results 2>&1
    Write-Output "call $i : $($out[-1])"
    if ($out -match 'ALL DONE') { break }
}

python coordination_demo.py --episodes 6 --results results_pair
python analyze.py --results results

Push-Location paper
python fill_results.py
pandoc draft_filled.md -f markdown -t latex --standalone --citeproc --bibliography=references.bib -o main.tex
pandoc draft_filled.md -f markdown -t html5 --standalone --citeproc --bibliography=references.bib --embed-resources -o draft.html
& 'C:\Program Files\Google\Chrome\Application\chrome.exe' --headless --disable-gpu --no-pdf-header-footer `
    --print-to-pdf="$PWD\draft.pdf" "file:///$($PWD -replace '\\','/')/draft.html"
Pop-Location
