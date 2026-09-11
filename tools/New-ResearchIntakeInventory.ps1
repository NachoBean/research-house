param(
    [string]$OutputDirectory = (Join-Path $PSScriptRoot '..\private-intake\generated')
)

$roots = @(
    'D:\JY_Research',
    'D:\LexarMemoryStick',
    'D:\NET',
    'D:\New project',
    'D:\ProfessorYost',
    'D:\ResearchWorkbook',
    'D:\Thesis_Data_All',
    'D:\z_DONOTTOUCH'
)

$textualExtensions = @('.pdf', '.docx', '.pptx', '.md', '.txt', '.rtf', '.bib', '.html', '.rmd', '.r', '.py')
$output = [IO.Path]::GetFullPath($OutputDirectory)
New-Item -ItemType Directory -Force -Path $output | Out-Null

function Get-ResearchRole([string]$path, [string]$extension) {
    $p = $path.ToLowerInvariant()
    if ($p -match 'participant|raw.?data|tracking|\.avi$|\.wav$|\.bin$|\.idf$|\.rmf$|\.xml$|\.sav$') { return 'research-data-private' }
    if ($p -match 'z_donottouch') { return 'protected-reference-private' }
    if ($p -match 'lit.rev|article|reference|citation|bibliograph') { return 'literature-candidate' }
    if ($p -match 'method|analysis|code|script|notebook' -or $extension -in @('.r', '.rmd', '.py')) { return 'methods-analysis-candidate' }
    if ($p -match 'professoryost|chapter|exam|answerkey|handout|course|class') { return 'teaching-material-private-review' }
    if ($p -match 'researchworkbook|website|docs') { return 'application-site-source' }
    return 'unclassified-private-review'
}

$records = foreach ($root in $roots) {
    if (-not (Test-Path -LiteralPath $root)) { continue }
    foreach ($file in Get-ChildItem -LiteralPath $root -Recurse -File -ErrorAction SilentlyContinue) {
        $extension = $file.Extension.ToLowerInvariant()
        $role = Get-ResearchRole $file.FullName $extension
        [pscustomobject]@{
            source_root = $root
            full_path = $file.FullName
            relative_path = $file.FullName.Substring($root.Length).TrimStart('\')
            name = $file.Name
            extension = $extension
            bytes = $file.Length
            modified = $file.LastWriteTime.ToString('s')
            research_role = $role
            public_eligibility = 'private-review-required'
            extraction_status = 'not-reviewed'
            destination_status = 'not-assigned'
        }
    }
}

$records | Sort-Object source_root, relative_path | Export-Csv -LiteralPath (Join-Path $output 'file-inventory.csv') -NoTypeInformation -Encoding UTF8

$hashRecords = foreach ($record in $records | Where-Object { $_.extension -in $textualExtensions }) {
    try {
        $hash = (Get-FileHash -LiteralPath $record.full_path -Algorithm SHA256 -ErrorAction Stop).Hash
        [pscustomobject]@{ sha256=$hash; bytes=$record.bytes; extension=$record.extension; research_role=$record.research_role; full_path=$record.full_path }
    } catch {
        [pscustomobject]@{ sha256=''; bytes=$record.bytes; extension=$record.extension; research_role=$record.research_role; full_path=$record.full_path }
    }
}

$hashRecords | Sort-Object sha256, full_path | Export-Csv -LiteralPath (Join-Path $output 'content-hashes.csv') -NoTypeInformation -Encoding UTF8
$duplicateHashes = $hashRecords | Where-Object { $_.sha256 } | Group-Object sha256 | Where-Object Count -gt 1
$duplicates = foreach ($group in $duplicateHashes) {
    foreach ($item in $group.Group) {
        [pscustomobject]@{ sha256=$group.Name; copies=$group.Count; bytes=$item.bytes; extension=$item.extension; full_path=$item.full_path }
    }
}
$duplicates | Sort-Object sha256, full_path | Export-Csv -LiteralPath (Join-Path $output 'duplicate-content.csv') -NoTypeInformation -Encoding UTF8

$records | Group-Object source_root, research_role | ForEach-Object {
    [pscustomobject]@{ source_root=$_.Group[0].source_root; research_role=$_.Group[0].research_role; files=$_.Count; bytes=($_.Group | Measure-Object bytes -Sum).Sum }
} | Sort-Object source_root, research_role | Export-Csv -LiteralPath (Join-Path $output 'intake-summary.csv') -NoTypeInformation -Encoding UTF8

Write-Output "Inventory records: $($records.Count)"
Write-Output "Hash records: $($hashRecords.Count)"
Write-Output "Duplicate hash groups: $($duplicateHashes.Count)"
Write-Output "Output: $output"
