import sys

def extract_panel(filepath, panel_class):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    in_panel = False
    panel_lines = []
    div_count = 0
    start_idx = -1
    end_idx = -1
    
    for i, line in enumerate(lines):
        if panel_class in line and '<div' in line and not in_panel:
            in_panel = True
            start_idx = i
        
        if in_panel:
            panel_lines.append(line)
            div_count += line.count('<div')
            div_count -= line.count('</div')
            
            if div_count == 0:
                end_idx = i
                break
                
    return ''.join(panel_lines), start_idx, end_idx

teacher_file = '/Volumes/AI_Agent/github/leke_homereport/AI批注/产品原型/作业批注_教师端原型.html'
student_file = '/Volumes/AI_Agent/github/leke_homereport/AI批注/产品原型/作业批注_学生端原型.html'

teacher_panel, ts, te = extract_panel(teacher_file, 'class="panel panel-left"')
student_panel, ss, se = extract_panel(student_file, 'class="panel panel-left"')

print(f'Teacher panel start: {ts}, end: {te}')
print(f'Student panel start: {ss}, end: {se}')

with open('teacher_panel.html', 'w', encoding='utf-8') as f:
    f.write(teacher_panel)
with open('student_panel.html', 'w', encoding='utf-8') as f:
    f.write(student_panel)
