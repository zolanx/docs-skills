const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const { spawnSync } = require('node:child_process');

test('项目安装、重复执行和本地修改保护', t => {
  const project = fs.mkdtempSync(path.join(os.tmpdir(), '文档 项目-'));
  t.after(() => fs.rmSync(project, { recursive: true, force: true }));
  const cli = path.resolve(__dirname, '../bin/cli.cjs');
  const run = arg => spawnSync(process.execPath, [cli, arg], { cwd: project, encoding: 'utf8' });
  const skill = path.join(project, '.agents/skills/docs-manager');
  assert.equal(run('--help').status, 0);
  assert.equal(fs.existsSync(skill), false);
  assert.equal(run('install').status, 0);
  assert.equal(run('install').status, 0);
  assert.deepEqual(fs.readdirSync(project), ['.agents']);
  for (const file of ['scripts/init.py', 'scripts/audit.py', 'templates/project/AGENTS.md']) {
    assert.ok(fs.existsSync(path.join(skill, file)));
  }
  const entry = path.join(skill, 'SKILL.md');
  fs.writeFileSync(entry, '项目自定义');
  assert.equal(run('install').status, 1);
  assert.equal(fs.readFileSync(entry, 'utf8'), '项目自定义');
});
