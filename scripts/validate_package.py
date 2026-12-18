#!/usr/bin/env python3
"""Offline checks of the FDE catalog's required file graph and skill contracts."""
from pathlib import Path
import re
import sys
ROOT = Path(__file__).resolve().parents[1]
SKILLS = ('first-agentic-automation', 'agentic-workflows', 'issue-to-draft-pr', 'ghas-remediation', 'dotnet-modernization', 'workflow-observability', 'close-the-loop')
REQUIRED = ('README.md', 'AGENTS.md', '.github/copilot-instructions.md', '.github/agents/learning-companion.agent.md', '.github/agents/learning-companion-setup.md', '.github/workflows/catalog-ci.yml', '.github/workflows/lab-bug-intake.yml', '.github/workflows/lab-agent.md', '.github/workflows/lab-agent.lock.yml', '.github/aw/actions-lock.json', '.gitattributes', 'Dockerfile', '.dockerignore', 'global.json', 'CONTRIBUTING.md', '.gitignore', 'VALIDATION.md', 'learning/progress.template.md', 'learning/findings.template.md', 'examples/sample-app/README.md', 'examples/sample-app/FactoryLab.csproj', 'examples/sample-app/Program.cs', 'examples/sample-app/probe.py', 'examples/sample-app/bug_intake.py', 'examples/sample-app/tests/test_lab_loop.py', 'references/issue-handoff.md', 'references/agentic-extension.md', 'references/software-factory-principles.md', 'references/github-capabilities.md', 'references/security-landscape.md', 'references/modernization-landscape.md', 'references/observability-landscape.md')
errors=[]
def check(cond, why):
    if not cond: errors.append(why)
def frontmatter(markdown):
    parts = markdown.split('---',2)
    if len(parts)<3 or parts[0].strip(): return {}
    return dict(line.split(':',1) for line in (t.strip() for t in parts[1].splitlines()) if ':' in line)
for f in REQUIRED: check((ROOT/f).is_file(), f'missing {f}')
for slug in SKILLS:
    folder=ROOT/'.github/skills'/slug
    for f in ('SKILL.md','exercise.md','agents/ui_metadata.yaml'):
        check((folder/f).is_file(), f'missing {slug}/{f}')
    if (folder/'SKILL.md').exists():
        text=(folder/'SKILL.md').read_text()
        meta={k.strip():v.strip() for k,v in frontmatter(text).items()}
        check(meta.get('name')==slug, f'wrong name {slug}')
        check(len(meta.get('description',''))>=60, f'weak description {slug}')
        check(set(meta)=={'name','description'},f'unsupported metadata {slug}')
        check('[exercise.md](exercise.md)' in text,f'no exercise link {slug}')
agent=ROOT/'.github/agents/learning-companion.agent.md'
if agent.exists():
    t=agent.read_text()
    check(frontmatter(t).get('name','').strip()=='learning-companion','agent metadata name mismatch')
    for slug in SKILLS: check(f'.github/skills/{slug}/SKILL.md' in t, f'agent missing route {slug}')
    check('learning/progress.template.md' in t,'agent missing progress template')
    check('learning-companion-setup.md' in t,'agent missing sandbox setup guide')
for f in ROOT.rglob('*.md'):
    text=f.read_text(encoding='utf-8')
    for _,link in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',text):
        if link.startswith(('https://','http://','#','mailto:')):continue
        target=link.split('#')[0]
        if target: check((f.parent/target).exists(), f'broken link: {f.relative_to(ROOT)} -> {link}')
    check('[TODO' not in text and '[PLACEHOLDER' not in text, f'placeholder {f.relative_to(ROOT)}')
check(not list(ROOT.rglob('*.env')), 'packaged .env file')
package_mode = '--package' in sys.argv[1:]
allowed_locks = {ROOT/'.github/workflows/lab-agent.lock.yml'}
unexpected_locks = set(ROOT.glob('.github/workflows/*.lock.yml')) - allowed_locks
check(not package_mode or not unexpected_locks, 'unexpected packaged agentic lock workflow')
check(not package_mode or not (ROOT/'.git').exists(), 'packaged .git metadata')
if errors:
    for error in errors: print('FAIL',error)
    sys.exit(1)
print(f'PASS: {len(SKILLS)} skills, agent routes, references, learning templates, sample, CI, relative links and review safety')
