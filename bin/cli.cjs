#!/usr/bin/env node
const fs = require('node:fs');
const path = require('node:path');

const source = path.resolve(__dirname, '../skills/docs-manager');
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
  const target = path.join(skills, 'docs-manager');
  for (const folder of [agents, skills, target]) {
    if (fs.lstatSync(folder, { throwIfNoEntry: false })?.isSymbolicLink()) {
      throw new Error('请先核对链接目录的实际位置 ' + folder);
    }
  }
  if (fs.existsSync(target)) {
    if (!matchesSource(source, target)) {
      throw new Error('已有技能内容不同，已保留原文件。请先比较差异 ' + target);
    }
    console.log('已安装 ' + target);
    return;
  }

  fs.mkdirSync(skills, { recursive: true });
  const stage = fs.mkdtempSync(path.join(skills, '.docs-manager-'));
  try {
    fs.cpSync(source, stage, { recursive: true });
    fs.renameSync(stage, target);
  } catch (error) {
    fs.rmSync(stage, { recursive: true, force: true });
    throw error;
  }
  console.log('已安装 ' + target);
  console.log('在项目新会话中输入 $docs-manager 按 L2 初始化当前项目');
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
