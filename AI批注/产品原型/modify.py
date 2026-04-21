import re

with open('/Volumes/AI_Agent/github/leke_homereport/AI批注/产品原型/作业批注_教师端原型.html', 'r', encoding='utf-8') as f:
    content = f.read()

js_code = """
  function renderClassCorrectCard() {
    const currentQuestion = getCurrentQuestionView();
    const classCorrect = currentQuestion.classCorrect;
    
    document.getElementById('classCorrectValue').innerText = `${classCorrect.rate}%`;
    document.getElementById('classCorrectMeta').innerText = `${classCorrect.answered}人`;
    
    document.getElementById('optionList').innerHTML = classCorrect.options.map(option => `
      <div class="score-band-item" onclick="openDetailsModal()" style="display:grid; grid-template-columns: 80px minmax(0, 1fr) 100px; align-items:center; gap:12px; cursor:pointer; padding:8px 0;">
        <div class="score-band-label" style="font-size:14px; color:#333;">${option.label}</div>
        <div class="score-band-bar" style="height:14px; border-radius:7px; background:#f0f2f5; overflow:hidden;">
          <div class="score-band-bar-fill" style="height:100%; background:#42d385; border-radius:7px; width:${option.ratio}%;"></div>
        </div>
        <div class="score-band-meta" style="display:flex; justify-content:space-between; font-size:13px; color:#666;">
          <span>${option.count}人</span><span>占比${option.ratio}%</span>
        </div>
      </div>
    `).join('');
  }

  function toggleClassCorrectDetails() {
    classCorrectExpanded = !classCorrectExpanded;
    const body = document.getElementById('ccNewBody');
    const text = document.getElementById('ccToggleText');
    const arrow = document.querySelector('.class-correct-toggle .arrow');
    
    if (classCorrectExpanded) {
      body.style.display = 'block';
      text.innerText = '收起';
      arrow.style.transform = 'rotate(180deg)';
    } else {
      body.style.display = 'none';
      text.innerText = '展开';
      arrow.style.transform = 'rotate(0deg)';
    }
  }

  function openDetailsModal() {
    const currentQuestion = getCurrentQuestionView();
    const options = currentQuestion.classCorrect.options;
    
    let html = '';
    options.forEach(opt => {
       if (opt.count === 0) {
          html += `
            <div style="margin-bottom:24px;">
               <div style="font-size:15px; font-weight:bold; color:#333; margin-bottom:12px;">
                 ${opt.label}学生 <span style="margin:0 8px;">${opt.count}人</span> <span style="font-weight:normal; color:#666;">${opt.ratio}%</span>
               </div>
            </div>
          `;
       } else {
          let studentsHtml = opt.students.map(s => `
            <div onclick="openStudentAnswerModal('${opt.label}', '${s.name}')" style="background:#eafff2; color:#2f6f59; padding:6px 16px; border-radius:4px; font-size:13px; cursor:pointer; text-align:center;">
               ${s.name}
            </div>
          `).join('');
          html += `
            <div style="margin-bottom:24px;">
               <div style="font-size:15px; font-weight:bold; color:#333; margin-bottom:12px;">
                 ${opt.label}学生 <span style="margin:0 8px;">${opt.count}人</span> <span style="font-weight:normal; color:#666;">${opt.ratio}%</span>
               </div>
               <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(80px, 1fr)); gap:12px;">
                 ${studentsHtml}
               </div>
            </div>
          `;
       }
    });
    document.getElementById('detailsModalBody').innerHTML = html;
    document.getElementById('detailsModalOverlay').style.display = 'flex';
  }

  function closeDetailsModal() {
    document.getElementById('detailsModalOverlay').style.display = 'none';
  }

  function openStudentAnswerModal(bandLabel, studentName) {
    const currentQuestion = getCurrentQuestionView();
    const options = currentQuestion.classCorrect.options;
    const band = options.find(o => o.label === bandLabel);
    
    document.getElementById('saBandTitle').innerText = `${bandLabel}学生 ${band.count}人 ${band.ratio}%`;
    
    let navHtml = band.students.map(s => `
      <div onclick="switchStudent('${bandLabel}', '${s.name}')" class="sa-stu-pill ${s.name === studentName ? 'active' : ''}" style="padding:6px 16px; border-radius:16px; font-size:14px; cursor:pointer; white-space:nowrap; ${s.name === studentName ? 'background:#42d385; color:#fff;' : 'background:#f0f2f5; color:#666;'}">
         ${s.name}
      </div>
    `).join('');
    document.getElementById('saStudentsNav').innerHTML = navHtml;
    
    document.getElementById('saAnsBody').innerHTML = `
      <div style="display:flex; align-items:center; gap:12px;">
         <div style="width:24px; height:24px; border-radius:50%; background:#42d385; color:#fff; display:flex; align-items:center; justify-content:center; font-size:12px;">1</div>
         <div style="flex:1; border-bottom:1px solid #ccc; padding-bottom:4px; font-size:15px; color:#333;">注视 （${studentName}的作答）</div>
         <div style="color:#e74c3c; font-size:20px; font-weight:bold;">&times;</div>
      </div>
    `;
    
    document.getElementById('studentAnswerModalOverlay').style.display = 'flex';
  }

  function switchStudent(bandLabel, studentName) {
     openStudentAnswerModal(bandLabel, studentName);
  }

  function closeStudentAnswerModal() {
    document.getElementById('studentAnswerModalOverlay').style.display = 'none';
  }

  """

content = re.sub(r'function renderClassCorrectCard\(\) \{.*?(?=function renderQuestionContent)', js_code, content, flags=re.DOTALL)

with open('/Volumes/AI_Agent/github/leke_homereport/AI批注/产品原型/作业批注_教师端原型.html', 'w', encoding='utf-8') as f:
    f.write(content)
