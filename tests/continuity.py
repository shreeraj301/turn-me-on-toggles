"""Offline checks for the session protocol. No writes to the user's repository."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import checkpoint
import resume

class Continuity(unittest.TestCase):
    def tips(self,counts,work='b'):
        def local(*args,**kwargs):
            if args[0]=='remote': return 'https://github.com/'+resume.REPO+'.git'
            if args[0]=='fetch': return ''
            if args[0]=='rev-parse': return 'a' if args[-1].endswith('/main') else work
            if args[0]=='rev-list': return counts
            self.fail(args)
        with patch.object(resume,'git',local):
            return resume.refresh()[0]

    def test_recovery(self):
        self.assertEqual(self.tips('',work=''),'main')
        self.assertEqual(self.tips('',work='a'),'main')
        self.assertEqual(self.tips('1 0'),'main')
        self.assertEqual(self.tips('0 1'),'work/current')
        with self.assertRaises(SystemExit): self.tips('1 1')

    def test_public_boundary(self):
        with patch.object(resume,'git',return_value='https://github.com/other/example'):
            with self.assertRaises(SystemExit): resume.origin(push=True)
        for path in ['private/data.md','test.zip','.env.local','src/secret.key','path/node_modules/x']:
            with self.assertRaises(SystemExit): checkpoint.check_paths([path])

    def test_state(self):
        state=(resume.ROOT/'docs/STATE.md').read_text(encoding='utf-8')
        with patch.object(checkpoint,'git',return_value=state):
            self.assertEqual(checkpoint.staged_docs(checkpoint.DOCS),state)
            with self.assertRaises(SystemExit): checkpoint.staged_docs(['docs/STATE.md'])
        with patch.object(checkpoint,'git',return_value=state.replace('Next:', 'Unset:')):
            with self.assertRaises(SystemExit): checkpoint.staged_docs(checkpoint.DOCS)
        with patch.object(checkpoint,'git',return_value='Status: interrupted\n'+state):
            checkpoint.staged_docs(['docs/STATE.md'],emergency=True)

    def test_remote_readback(self):
        with patch.object(checkpoint,'git',side_effect=['a','','b refs/heads/main']):
            with self.assertRaises(SystemExit): checkpoint.publish('main','a')
        with patch.object(checkpoint,'git',side_effect=['a','','a refs/heads/main']) as call:
            with patch('builtins.print'):
                checkpoint.publish('main','a')
            self.assertEqual(call.call_args_list[1].args,('push','--no-follow-tags','origin','a:refs/heads/main'))

if __name__=='__main__':
    unittest.main()
