"""Tạo tài liệu, khởi tạo GitHub Issues và báo cáo. Dùng Python 3.10+."""
from pathlib import Path
import collections, json, os, re, subprocess, sys, time

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs'
groups = {'E1':'Tra cứu và công bố tour', 'E2':'Đặt chỗ', 'E3':'Điều hành đơn', 'E4':'Chất lượng'}
goals = {'BR-01':'Tìm đúng tour', 'BR-02':'Đặt đúng giá và số chỗ', 'BR-03':'Xử lý và đối soát đơn', 'BR-04':'Quyền riêng tư và khả năng sử dụng'}
stages = {'M1':'Khám phá tour','M2':'Đặt và tra cứu đơn','M3':'Vận hành sau đặt chỗ'}
states = {'Backlog':'rm:backlog','Đang phân tích':'rm:analysis','Sẵn sàng rà soát':'rm:review','Đã duyệt':'rm:approved'}
priority = {'Must':'Bắt buộc', 'Should':'Nên có','Could':'Có thể bổ sung'}
colors = ['A9B8CB','F8CC64','8BDAE4','77D1A0']
labels = {v:(col,k) for (k,v),col in zip(states.items(),colors)}
labels.update({'rm:'+k.lower():(c,v) for (k,v),c in zip(priority.items(),['B52A41','F19750','BCD6FF'])})
labels.update({'rm:'+k.lower():('604291',v) for k,v in groups.items()})
labels.update({'rm:fr':('12699B','Yêu cầu chức năng'),'rm:nfr':('00786D','Yêu cầu phi chức năng'),'rm:change':('F4BFCE','Đề nghị thay đổi')})

def read():
    items = json.loads((DOC/'yeu-cau.json').read_text(encoding='utf-8'))
    ids = [r['id'] for r in items]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Danh sách trống hoặc bị trùng mã')
    seen=set()
    for r in items:
        key=r['id']
        if not re.fullmatch(r'N?FR-[0-9]{2,}',key) or key in r['depends']:
            raise ValueError(key)
        if not all(r[x].strip() for x in ['title','actor','need','value']):
            raise ValueError('Thiếu thông tin '+key)
        for field,choices in [('epic',groups),('source',goals),('priority',priority),('milestone',stages),('status',states)]:
            if r[field] not in choices:
                raise ValueError(key+' '+field)
        if len(r['tests']) < 2 or not all(t[x].strip() for t in r['tests'] for x in ['given','when','then']):
            raise ValueError('Thiếu ca kiểm thử '+key)
        if not set(r['depends']) <= set(ids):
            raise ValueError('Sai mã phụ thuộc '+key)
    byid={r['id']:r for r in items}
    def visit(i,path):
        if i in path:
            raise ValueError('Phụ thuộc vòng tại '+i)
        if i in seen:
            return
        for d in byid[i]['depends']:
            if byid[d]['milestone']>byid[i]['milestone']:
                raise ValueError('Phụ thuộc mốc sau tại '+i)
            visit(d,path+[i])
        seen.add(i)
    for k in ids:
        visit(k,[])
    return items

def tc(r,n):
    return f"TC-{r['id']}-{n:02d}"

def story(r):
    return f"Với vai trò **{r['actor'].lower()}**, tôi muốn {r['need']} để {r['value']}."

def detail(r,issue=False,base=''):
    key=r['id']
    deps=', '.join(r['depends']) or 'Không'
    fields = [story(r),'',f"**Nguồn** {r['source']} · {goals[r['source']]}  ",f"**Nhóm** {r['epic']} · {groups[r['epic']]}  ",f"**Ưu tiên** {r['priority']}  ",f"**Mốc** {r['milestone']} · {stages[r['milestone']]}  ",f"**Phụ thuộc** {deps}",'']
    if not issue:
        fields += ['**Trạng thái đặc tả** '+r['status'],'']
    fields += ['### Tiêu chí nghiệm thu','']
    for n,t in enumerate(r['tests'],1):
        fields.append(('- [ ] ' if issue else '- ')+f"**AC{n}** · {t['then']} " + f"([{tc(r,n)}]({base}kiem-thu.md#{tc(r,n).lower()}))")
    if issue:
        fields += ['','Chỉ đánh dấu sau khi đã kiểm tra và ghi bằng chứng trong bình luận. Trạng thái phân tích yêu cầu được theo dõi bằng nhãn rm.','',f"[Đặc tả]({base}dac-ta.md#{key.lower()}) · [Quy tắc nghiệp vụ]({base}pham-vi.md) · [Quy trình]({base}quy-trinh.md)",'',f'<!-- rm-id:{key} -->']
    return '\n'.join(fields)

def render(items):
    spec=['# Đặc tả yêu cầu','','[Tổng quan](../README.md) · [Ma trận truy vết](truy-vet.md) · [Điều kiện áp dụng](pham-vi.md)','','Mỗi AC được đọc cùng với dữ liệu và thao tác của ca kiểm thử liên kết. Các trạng thái mô tả mức độ hoàn thiện của tài liệu mẫu.','']
    cases=['# Kế hoạch kiểm thử chấp nhận','','[Tổng quan](../README.md) · [Ma trận truy vết](truy-vet.md)','','Mọi ca bên dưới là kịch bản dự kiến cho website. Chưa có kết quả chạy trên sản phẩm. Dùng dữ liệu giả lập, khôi phục dữ liệu ban đầu giữa các ca và lưu kết quả thực tế theo [quy trình](quy-trinh.md).','']
    trace=['# Ma trận truy vết','','[Tổng quan](../README.md) · [Mục tiêu](pham-vi.md) · [Bảng yêu cầu](bang.md)','','Trong mỗi hàng, các ca được liệt kê theo thứ tự AC1, AC2 và các AC tiếp theo, nếu có.','','| Mục tiêu | Nhóm | Mã và đặc tả | Phụ thuộc | Mốc | Ca kiểm thử |','|---|---|---|---|---|---|']
    board=['# Bảng theo dõi yêu cầu','','[Tổng quan](../README.md) · [Truy vết](truy-vet.md) · [Quy trình](quy-trinh.md)','','Đây là ảnh chụp trạng thái theo phiên bản dữ liệu. Xem nhãn trên GitHub Issues và báo cáo trong Actions để biết thay đổi sau khi khởi tạo.','']
    for r in items:
        key=r['id']
        spec += ['## '+key,'','**'+r['title']+'**','',detail(r),'']
        links=[]
        for n,t in enumerate(r['tests'],1):
            code=tc(r,n)
            links.append(f'[{code}](kiem-thu.md#{code.lower()})')
            cases += ['## '+code,'',f"[{key}](dac-ta.md#{key.lower()}) · AC{n} · {r['title']}",'',f"- **Cho trước** {t['given']}",f"- **Thao tác** {t['when']}",f"- **Kết quả mong đợi** {t['then']}",'']
        deps=', '.join(f'[{x}](dac-ta.md#{x.lower()})' for x in r['depends']) or '—'
        trace += [f"| {r['source']} | {r['epic']} | [{key}](dac-ta.md#{key.lower()}) | {deps} | {r['milestone']} | "+' · '.join(links)+' |']
    board+=['| Mốc | '+' | '.join(states)+' | Tổng |','|---|'+'---:|'*(len(states)+1)]
    for code,name in list(stages.items())+[('','Tất cả')]:
        group=[r for r in items if not code or r['milestone']==code]
        counts=collections.Counter(r['status'] for r in group)
        board+=['| '+(code+' '+name).strip()+' | '+' | '.join(str(counts[s]) for s in states)+' | '+str(len(group))+' |']
    for s in states:
        batch=[r for r in items if r['status']==s]
        board+=['',f'## {s} ({len(batch)})','']
        board += [f"- [{r['id']} · {r['title']}](dac-ta.md#{r['id'].lower()}) · {r['priority']} · {r['milestone']}" for r in batch] or ['Chưa có yêu cầu trong trạng thái này.']
    board+=['','## Báo cáo phạm vi','']
    for field,choices in [('priority',priority),('source',goals)]:
        for key,name in choices.items():
            selected=[r for r in items if r[field]==key]
            board += [f"- **{key}** · {name} — {len(selected)} yêu cầu, {sum(len(r['tests']) for r in selected)} ca dự kiến."]
        board.append('')
    board+=['Tỷ lệ yêu cầu đã có kịch bản kiểm thử đạt 100%. Chỉ số này đo độ phủ tài liệu. Chưa có số liệu về tỷ lệ kiểm thử thành công.']
    return {name:'\n'.join(lines).strip()+'\n' for name,lines in [('dac-ta.md',spec),('kiem-thu.md',cases),('truy-vet.md',trace),('bang.md',board)]}

def call(endpoint,payload=None):
    args=['gh','api',endpoint]
    if payload is not None:
        time.sleep(1.2)
        args += ['--method','POST','--input','-']
    proc=subprocess.run(args,input=json.dumps(payload,ensure_ascii=False).encode() if payload is not None else None,stdout=subprocess.PIPE,check=True)
    return json.loads(proc.stdout)

def getall(root,kind):
    found=[]
    for page in range(1,1001):
        state='' if kind=='labels' else 'state=all&'
        batch=call(f'{root}/{kind}?{state}per_page=100&page={page}')
        found.extend(batch)
        if len(batch)<100:
            return found
    raise RuntimeError('Vượt giới hạn phân trang')

def existing(root):
    result={}
    for i in getall(root,'issues'):
        if 'pull_request' in i:
            continue
        match=re.search(r'<!-- rm-id:(N?FR-\d+) -->',i.get('body') or '') or re.match(r'^\[(N?FR-\d+)\]',i['title'])
        if match:
            key=match[1]
            if key in result:
                raise ValueError('Đã có nhiều Issue cùng mã '+key)
            result[key]=i
    return result

def sync(items,create):
    repo=os.environ['GITHUB_REPOSITORY']
    root='repos/'+repo
    url='https://github.com/'+repo
    base=url+'/blob/'+os.environ['GITHUB_SHA']+'/docs/'
    issues=existing(root)
    created=0
    if create:
        known={x['name'].lower() for x in getall(root,'labels')}
        for name,(color,text) in labels.items():
            if name not in known:
                call(root+'/labels',dict(name=name,color=color,description=text))
        milestones={x['title']:x['number'] for x in getall(root,'milestones')}
        for k,v in stages.items():
            name=k+' - '+v
            if name not in milestones:
                milestones[name]=call(root+'/milestones',dict(title=name))['number']
        for r in items:
            key=r['id']
            if key in issues:
                continue
            m=r['milestone']
            tags=[states[r['status']]]+['rm:'+x.lower() for x in [r['epic'],key.split('-')[0],r['priority']]]
            body=dict(title=f"[{key}] {r['title']}",body=detail(r,True,base),milestone=milestones[m+' - '+stages[m]],labels=tags)
            issues[key]=call(root+'/issues',body)
            created+=1
            print('Đã tạo', key,flush=True)
        issues=existing(root)
    cols={s:[] for s in [*states,'Cần kiểm tra nhãn','Đã đóng','Chưa tạo']}
    problems=[]
    for r in items:
        key=r['id']
        i=issues.get(key)
        if not i:
            cols['Chưa tạo'].append(key)
            continue
        tagset={x['name'].lower() for x in i['labels']}
        stage=[s for s,t in states.items() if t in tagset]
        if not i.get('milestone') or len(stage)!=1 or any(sum('rm:'+p.lower() in tagset for p in group)!=1 for group in [priority,groups,['fr','nfr']]):
            problems.append(key)
        state='Đã đóng' if i['state']=='closed' else stage[0] if len(stage)==1 else 'Cần kiểm tra nhãn'
        cols[state].append(f"[{key}]({url}/issues/{i['number']})")
    report=['## Báo cáo quản lý yêu cầu','',f"Đã tạo thêm {created} Issue. Có {len(items)-len(cols['Chưa tạo'])}/{len(items)} yêu cầu trong danh mục được liên kết với Issue.",'','| Trạng thái | Số lượng | Liên kết |','|---|---:|---|']
    report+=[f"| {s} | {len(v)} | {', '.join(v) or '—'} |" for s,v in cols.items()]
    report+=['','Cần kiểm tra mốc hoặc nhãn của các mã sau — '+(', '.join(problems) or 'không có')+'.','',f'[Mở Issues]({url}/issues) · [Xem mốc]({url}/milestones)','Báo cáo chỉ tính mã trong danh mục. Issue đóng chưa đủ để kết luận sản phẩm đã qua kiểm thử.']
    print('\n'.join(report))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a',encoding='utf-8') as f:
            f.write('\n'.join(report)+'\n')
    if create and (problems or cols['Chưa tạo']):
        raise RuntimeError('Kiểm tra mốc, nhãn và quyền ghi Issues trong báo cáo.')

def main():
    mode=sys.argv[1] if len(sys.argv)>1 else 'check'
    if mode not in {'build','check','seed','report'}:
        raise SystemExit('Dùng build, check, seed hoặc report')
    records=read()
    for name,data in render(records).items():
        path=DOC/name
        if mode=='build':
            path.write_text(data,encoding='utf-8')
        elif path.read_text(encoding='utf-8')!=data:
            raise ValueError('Cần chạy python tools/rm.py build để cập nhật '+name)
    print(len(records),'yêu cầu,',sum(len(r['tests']) for r in records),'ca kiểm thử.')
    if mode in {'seed','report'}:
        sync(records,mode=='seed')

if __name__=='__main__':
    main()
