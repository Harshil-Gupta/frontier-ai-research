[CmdletBinding()]
param([Parameter(Mandatory)][ValidatePattern('^[a-z][a-z0-9-]{0,47}$')][string]$Task)
$ErrorActionPreference = 'Stop'
if (!(Test-Path -LiteralPath '.\inference\worker.py' -PathType Leaf) -or
    !(Test-Path -LiteralPath '.\inference\__init__.py' -PathType Leaf)) {
    throw 'Run only from a trusted project with its own inference.worker module.'
}
python -I -B -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_module('inference.worker',run_name='__main__')" $Task --confirm-synthetic
exit $LASTEXITCODE
