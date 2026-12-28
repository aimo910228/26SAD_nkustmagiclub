// 保留舊入口，統一由同一份排程資料計算與繪圖。
require('child_process').execFileSync(process.env.PYTHON || 'python', [require('path').join(__dirname, 'schedule.py')], {stdio:'inherit'});
