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
  for (const file of [
    'scripts/init.py', 'scripts/audit.py', 'templates/project/AGENTS.md',
    'templates/product.md', 'templates/functional.md', 'templates/design.md',
    'standards/workflow.md', 'standards/rebuild.md',
  ]) {
    assert.ok(fs.existsSync(path.join(skill, file)));
  }
  const stages = ['docs-requirements', 'docs-functional', 'docs-design', 'docs-architecture', 'docs-review'];
  const router = fs.readFileSync(path.join(skill, '../ask-zolan/SKILL.md'), 'utf8');
  for (const stage of stages) {
    assert.ok(router.includes(`(../${stage}/SKILL.md)`), stage);
  }
  for (const name of [
    'ask-zolan', 'docs-manager', 'docs-init', 'docs-audit', 'docs-sync', 'docs-migrate', 'docs-upgrade',
    ...stages,
  ]) {
    const entry = path.join(project, '.agents/skills', name, 'SKILL.md');
    const body = fs.readFileSync(entry, 'utf8');
    assert.ok(body.includes('name: ' + name));
    for (const [, link] of body.matchAll(/\]\((\.\.\/[^)]+)\)/g)) {
      assert.ok(fs.existsSync(path.resolve(path.dirname(entry), link)), link);
    }
  }
  const entry = path.join(skill, 'SKILL.md');
  fs.writeFileSync(entry, '项目自定义');
  assert.equal(run('install').status, 1);
  assert.equal(fs.readFileSync(entry, 'utf8'), '项目自定义');
});

test('套件预检在写入前发现冲突，保留已有 Matt 技能', t => {
  const project = fs.mkdtempSync(path.join(os.tmpdir(), 'docs-matt-'));
  t.after(() => fs.rmSync(project, { recursive: true, force: true }));
  const skills = path.join(project, '.agents/skills');
  for (const name of ['ask-matt', 'docs-upgrade']) {
    fs.mkdirSync(path.join(skills, name), { recursive: true });
    fs.writeFileSync(path.join(skills, name, 'SKILL.md'), name);
  }
  const cli = path.resolve(__dirname, '../bin/cli.cjs');
  const run = () => spawnSync(process.execPath, [cli, 'install'], { cwd: project });
  assert.equal(run().status, 1);
  assert.deepEqual(fs.readdirSync(skills).sort(), ['ask-matt', 'docs-upgrade']);
  fs.renameSync(path.join(skills, 'docs-upgrade'), path.join(project, 'backup'));
  assert.equal(run().status, 0);
  assert.equal(fs.readFileSync(path.join(skills, 'ask-matt/SKILL.md'), 'utf8'), 'ask-matt');
});
