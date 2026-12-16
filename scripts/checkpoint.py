"""Prepare a reviewed Turn Me On checkpoint. Only explicitly staged paths are eligible."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from resume import ROOT, REPO, BRANCH, git, origin, refresh

DOCS = ['docs/STATE.md', 'docs/PLAN.md', 'docs/LOG.md']
BLOCKED = re.compile(r'(^|/)(private|node_modules|__pycache__|\.venv|\.env[^/]*|\.ssh|\.aws|\.npmrc|\.netrc|credentials[^/]*|id_rsa|id_ed25519|\.gitmodules|studio/art/A\.png|06-Reference/selected-study\.png|references/remove|desktop-d0[01]\.png|source/src/template|owner-brief\.md|source-conversation\.md|approved-plan\.md)(/|$)|\.(zip|7z|tar|gz|pem|key|p12|pfx)$',re.I)
PRIVATE = re.compile(rb'https?://(?:chatgpt\.com|chat\.openai\.com)/(?:c/|g/|share/|library\?)|/mnt[/]data/|/workspace[/]scratch/|/Users[/][^/]+/|github_pat_[\w]{16,}|gh[pousr]_[\w]{24,}|sk-[\w-]{32,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',re.I)

def check_paths(paths):
    for p in paths:
        if BLOCKED.search(p) or '\n' in p or '\r' in p:
            raise SystemExit('Review restricted path outside this checkpoint: '+p)
        data = git('ls-files','-s','--',p)
        if not data:
            if p in DOCS or p in ('START-HERE.md','AGENTS.md'):
                raise SystemExit('Missing required record: '+p)
            continue  # deletion
        if not data.startswith(('100644 ','100755 ')):
            raise SystemExit('Unexpected type: '+p)
        raw = subprocess.check_output(['git','show',':'+p],cwd=ROOT)
        if p in DOCS and not raw.strip():
            raise SystemExit('Empty handoff record: '+p)
        if PRIVATE.search(raw):
            raise SystemExit('Possible private content. Inspect locally: '+p)

def staged_docs(paths, emergency=False):
    needed = DOCS[:1] if emergency else DOCS
    for p in needed:
        if p not in paths:
            raise SystemExit('Update and explicitly stage '+p)
    state = git('show',':docs/STATE.md')
    for field in ('Status','Scope','Progress','Checks','Open','Next'):
        if not re.search('^'+field+r':[ \t]*\S[^\n]*$',state,re.M):
            raise SystemExit('Supply the state field '+field)
    if emergency and 'Status: interrupted' not in state:
        raise SystemExit('Emergency saves need Status: interrupted in STATE.')
    return state

def snapshot(tree, browser):
    # Test exactly what would be committed, including binary inputs.
    with tempfile.TemporaryDirectory(prefix='turn-me-on-check-') as d:
        index = str(Path(d)/'index')
        folder = Path(d)/'snapshot'
        folder.mkdir()
        env = {**os.environ,'GIT_INDEX_FILE':index}
        for cmd in (['read-tree',tree],['checkout-index','-a','--prefix='+folder.as_posix()+'/']):
            subprocess.run(['git',*cmd],cwd=ROOT,env=env,check=True)
        subprocess.run([sys.executable,'scripts/verify.py']+(['--browser'] if browser else []),
                       cwd=folder,check=True)

def publish(branch, sha):
    ref = 'refs/heads/'+branch
    if git('rev-parse','HEAD') != sha:
        raise SystemExit('Local branch moved. Inspect before pushing.')
    git('push','--no-follow-tags','origin',sha+':'+ref)
    head = git('ls-remote','--exit-code','origin',ref).split()[0]
    if head != sha:
        raise SystemExit('Remote changed. Inspect before reporting completion.')
    print('Verified https://github.com/'+REPO+'/commit/'+head)
    print('Branch',branch)

def run(handoff=False):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser',action='store_true',help='Run the offline Playwright checks too')
    parser.add_argument('--emergency',action='store_true',help='Incomplete work on work/current only')
    parser.add_argument('--push',action='store_true',help='Commit and push the reviewed staged snapshot')
    parser.add_argument('-m','--message')
    args = parser.parse_args()
    branch = git('branch','--show-current')
    if branch not in ('main',BRANCH) or (args.emergency and branch!=BRANCH):
        raise SystemExit('Use main for stable work or work/current for unfinished work.')
    if git('ls-files','-u'):
        raise SystemExit('Resolve conflicts first.')
    paths = git('diff','--cached','--name-only','--no-renames','-z').strip('\0').split('\0')
    if not paths[0]:
        raise SystemExit('No staged changes. Check status and compare HEAD with GitHub before retrying.')
    if git('diff','--name-only') or git('ls-files','--others','--exclude-standard'):
        raise SystemExit('Review remaining worktree changes first. No automatic staging.')
    ignored = git('ls-files','-c','-i','--exclude-standard','-z').split('\0')
    if set(ignored).intersection(paths):
        raise SystemExit('An ignored file is staged. Inspect the public boundary first.')
    print(git('diff','--cached','--stat'))
    tree = git('write-tree')
    parent = git('rev-parse','HEAD')
    check_paths(paths)
    state = staged_docs(paths,args.emergency)
    if 'Status: interrupted' in state and branch!='work/current':
        raise SystemExit('Interrupted work belongs on work/current.')
    if not args.emergency:
        snapshot(tree,args.browser)
    else:
        print('Emergency checkpoint. Build and browser checks deferred.')
    if tree != git('write-tree') or git('rev-parse','HEAD') != parent:
        raise SystemExit('Revision or staged files changed during verification. Recheck.')
    print('Checked staged tree',tree)
    if not args.push:
        print('Preview only. No commit or remote changes.')
        return
    if PRIVATE.search((args.message or '').encode()):
        raise SystemExit('Review the public commit message for private data.')
    if not args.message:
        raise SystemExit('Supply a short public commit message with -m.')
    origin(push=True)
    active,stable,wip = refresh()
    if parent != (wip if active==BRANCH else stable):
        raise SystemExit('Base differs from active remote. Inspect commits before continuing.')
    if git('branch','--show-current') != branch or git('write-tree') != tree or git('rev-parse','HEAD') != parent:
        raise SystemExit('Local branch moved during preflight.')
    commit = git('commit','-m',args.message)
    sha = git('rev-parse','HEAD')
    print(commit)
    if git('rev-parse','HEAD^{tree}') != tree or git('rev-parse','HEAD^') != parent:
        raise SystemExit('Local commit differs from reviewed snapshot. No push.')
    publish(branch,sha)
    if handoff:
        print('Session Handoff — Turn Me On')
        print('https://github.com/'+REPO+'/blob/'+sha+'/docs/PLAN.md')
        print(state)
        print('Report the verified SHA, tests, open risks and exact next action in chat.')

if __name__ == '__main__':
    run()
