"""Read Turn Me On's current state. Never checks out, resets or merges a branch."""
from pathlib import Path
import argparse, shutil, subprocess, sys
from importlib.util import find_spec

ROOT = Path(__file__).resolve().parents[1]
REPO = 'shreeraj301/turn-me-on-toggles'
BRANCH = 'work/current'

def git(*args, check=True):
    p = subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True)
    if check and p.returncode:
        raise SystemExit(p.stderr.strip() or 'git command failed')
    return p.stdout.rstrip()

def origin(push=False):
    args = ['remote', 'get-url'] + (['--push'] if push else []) + ['--all','origin']
    url = git(*args)
    if url.removesuffix('.git') not in [prefix + REPO for prefix in
            ('https://github.com/', 'git@github.com:', 'ssh://git@github.com/')]:
        raise SystemExit('Expected only the Turn Me On GitHub origin. Inspect git remote -v locally.')

def refresh():
    origin()
    git('fetch','--no-tags','--prune','origin','+refs/heads/*:refs/remotes/origin/*')
    main = git('rev-parse','refs/remotes/origin/main')
    wip = git('rev-parse','--verify','-q','refs/remotes/origin/'+BRANCH,check=False)
    if not wip or wip == main:
        return 'main', main, wip
    ahead, behind = map(int,git('rev-list','--left-right','--count',main+'...'+wip).split())
    if ahead and behind:
        raise SystemExit('Both remote branches advanced. Read STATE on both and reconcile without overwriting either.')
    return (BRANCH if behind else 'main'), main, wip

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline',action='store_true',help='Local snapshot only. Does not verify GitHub.')
    args = parser.parse_args()
    here = git('branch','--show-current') or 'detached'
    sha = git('rev-parse','HEAD')
    dirty = git('status','--porcelain=v1','--untracked-files=all')
    print('Checkout',here,sha)
    print(dirty or 'Clean worktree')
    print('Python',sys.version.split()[0], 'Node',shutil.which('node') or 'missing',
          'Playwright', 'installed' if find_spec('playwright') else 'missing')
    if not args.offline:
        recommended, stable, wip = refresh()
        print('Remote main',stable,'work/current',wip or 'absent')
        tip = wip if recommended == BRANCH else stable
        if sha != tip or here != recommended:
            print('Review origin/'+recommended,'before continuing. Preserve local edits and unpushed commits.')
            print(git('log','--oneline','--left-right','-8',sha+'...'+tip))
            print(git('show',tip+':docs/STATE.md'))
            raise SystemExit(2)
    else:
        print('Offline read. Remote state unverified.')
    print((ROOT/'docs/STATE.md').read_text(encoding='utf-8'))
    print('Read AGENTS.md, docs/PLAN.md, the newest docs/LOG.md entry and docs/BRIEF.md.')
    if dirty:
        raise SystemExit('Inspect the local changes above before continuing.')

if __name__ == '__main__':
    main()
