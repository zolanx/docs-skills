#!/usr/bin/env node
const fs = require('node:fs');
const path = require('node:path');

const source = path.resolve(__dirname, '../skills');
const usage = '在目标项目根目录运行 project-docs-skill install';

function matchesSource(folder, installed) {
  return fs.readdirSync(folder, { withFileTypes: true }).every(entry => {
    const original = path.join(folder, entry.name);
    const copy = path.join(installed, entry.name);
    const stat = fs.lstatSync(copy, { throwIfNoEntry: false });
    if (entry.isDirectory()) {
      return stat?.isDirectory() && matchesSource(original, copy);
    }
    return stat?.isFile() && fs.readFileSync(original).equals(fs.readFileSync(copy));
  });
}

function install() {
  const project = process.cwd();
  const agents = path.join(project, '.agents');
  const skills = path.join(agents, 'skills');
  const names = fs.readdirSync(source).filter(name =>
    fs.existsSync(path.join(source, name, 'SKILL.md'))
  );
  // Publish the router last so a retry can finish an interrupted install.
  const suite = [...names.filter(name => name !== 'ask-zolan'), 'ask-zolan'];
  const missing = [];
  for (const folder of [agents, skills]) {
    if (fs.lstatSync(folder, { throwIfNoEntry: false })?.isSymbolicLink()) {
      throw new Error('请先核对链接目录的实际位置 ' + folder);
    }
  }
  for (const name of suite) {
    const target = path.join(skills, name);
    const stat = fs.lstatSync(target, { throwIfNoEntry: false });
    if (!stat) {
      missing.push(name);
    } else if (!stat.isDirectory() || !matchesSource(path.join(source, name), target)) {
      throw new Error('已有技能内容不同，已保留原文件。请先比较差异 ' + target);
    }
  }

  if (missing.length) {
    fs.mkdirSync(skills, { recursive: true });
    const stage = fs.mkdtempSync(path.join(skills, '.docs-suite-'));
    try {
      for (const name of missing) {
        fs.cpSync(path.join(source, name), path.join(stage, name), { recursive: true });
      }
      for (const name of missing) {
        fs.renameSync(path.join(stage, name), path.join(skills, name));
      }
    } finally {
      fs.rmSync(stage, { recursive: true, force: true });
    }
  }
  console.log('已安装 ' + suite.join(', '));
  console.log('在项目新会话中输入 $ask-zolan 只读检查当前项目，建议先优化哪一项');
}

const args = process.argv.slice(2);
if (args.length === 1 && args[0] === 'install') {
  try {
    install();
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
} else {
  console.log(usage);
  if (args.length && !['--help', '-h'].includes(args[0])) process.exitCode = 2;
}
