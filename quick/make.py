"""Build a self-contained CYS301 tutorial from a small, local JSON task list."""
import json
from pathlib import Path
import sys

# Reuse the illustrated instructions without putting the entire guide in an LLM prompt.
BLOCKS = {
    "收件": ("image",0,2), "建案": ("image",2,11), "文件夹": ("folder",0,9),
    "采集": ("ftk",0,15), "查文件": ("image",11,15), "照片": ("pictures",0,4),
    "删除": ("deleted",0,4), "注册表": ("windows",0,4), "Linux": ("linux",0,4),
    "关联": ("timeline",0,5), "导出": ("image",15,18), "证据表": ("report",0,1),
    "交接": ("report",1,2), "复核": ("report",2,3),
}
BEGIN='<script type="application/json" id="lesson-data">'
END='</script>'

def string(obj, field):
    val = obj.get(field)
    if not isinstance(val, str) or not val.strip():
        raise ValueError("请补充文本字段 "+field)
    return val.strip()

def task(guide, q):
    if not isinstance(q,dict):
        raise ValueError("每题必须是一个对象。")
    no,goal,shot,out = [string(q,k) for k in ("题号","任务","截图","交付")]
    if not isinstance(q.get("步骤"),list) or not q["步骤"]:
        raise ValueError(no+" 没有步骤。")
    steps=[]
    for part in q["步骤"]:
        if isinstance(part,dict):
            where,click,action,check,fix=[string(part,k) for k in ("窗口","点击","操作","核对","排错")]
            steps.append(dict(title=click,where=where,why=goal,steps=[action],
                cues=[where,click],focus=1,kind="dialog",check=check,fix=fix,
                save=part.get("截图") or shot,ref=no+" · 按题面定制"))
        elif isinstance(part,str) and part in BLOCKS:
            k,lo,hi=BLOCKS[part]
            steps.extend([dict(item) for item in guide[k]["items"][lo:hi]])
        else:
            raise ValueError(no+" 有未知步骤 "+str(part)+"。可用 "+"、".join(BLOCKS))
    if not steps:
        raise ValueError("未找到可复用的步骤。")
    if shot in ["无","不需要","不截图","禁止截图"]:
        for item in steps:
            if "截" in item["save"]:
                item["save"]="请按本题要求记录必要的依据，无需截图。"
    else:
        steps.append(dict(title="按题目要求保存截图",where="目标软件与 Windows 截图工具",
            why="请先把需要证明的那一条记录显示在屏幕上，再按老师允许的方式截图。",
            steps=[shot,"请你先遮住无关的个人信息。若你使用 Windows，请同时按下 Win、Shift 和 S，再用鼠标拖出要保留的区域。",
              "请你打开截图通知，选择保存，或者粘贴到老师指定的文档中。请用题号标识这张图，再重新打开它检查文字是否清楚。"],
            cues=["显示本题记录","Win + Shift + S","保存后重新打开"],focus=1,kind="flow",
            check="读者可以根据画面找到正确的数据来源和支持你判断的字段。",
            fix="如果没有弹出通知，请打开系统截图工具，用“新建”重新截取。若不准截图，请按题面要求用文字记录。",
            save=shot,ref=no+" · 仅按题面允许的范围截图"))
    steps.append(dict(title="核对本题要交的内容",where=no+" · 交付检查",why=goal,
        steps=["请你按原题重新检查这项交付要求。"+out,"请从准备交付的位置重新打开文件，沿着记录找到原始依据，并注明无法核实的部分。"],
        cues=["题面要求","实际产物","核对依据"],focus=1,kind="compare",check="你能为每项交付指出文件、位置和对应依据。",
        fix="如果你缺少一项结果，请返回对应步骤。你也可以选择复制代办提示词，把未完成的部分交给 Agent。",
        save=out,ref=no+" · 本次练习要求"))
    return dict(name=no,summary=goal,source=str(q.get("输入","")).strip(),deliverable=out,shot=shot,items=steps)

def build(plan, base=None):
    plan=Path(plan).resolve(strict=True)
    base=base or Path(__file__).resolve().parents[1]
    template=next((base/n for n in ("Guide.html","00_可视化操作指南.html") if (base/n).is_file()),None)
    if not template:
        raise ValueError("找不到同包的通用操作指南。请直接按题面生成单文件 HTML。")
    raw=template.read_text(encoding="utf-8-sig")
    head,sep,tail=raw.partition(BEGIN)
    head=head.replace(">课件地图</button>",">本题要求</button>").replace(">练习路线</label>",">选择题号</label>")
    block,_,foot=tail.partition(END)
    old=json.loads(block)
    qs=json.loads(plan.read_text(encoding="utf-8-sig"))
    if not isinstance(qs,list) or not qs:
        raise ValueError("请输入非空题目数组。")
    routes={"q"+str(i+1):task(old["routes"],q) for i,q in enumerate(qs)}
    data=dict(title="CYS301  本次练习",version="v3.0",start="q1",intro="请按老师本次题目的要求完成练习。下方是相关的操作参考。",
       sources=[dict(name=r["name"],status=r["summary"],note="需要交付的内容为 "+r["deliverable"]) for r in routes.values()],routes=routes)
    payload=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    for i in range(1,1000):
        dest=plan.with_name(plan.stem+"-图解-"+str(i).zfill(2)+".html")
        try:
            with dest.open("x",encoding="utf-8") as f: f.write(head+sep+payload+END+foot)
        except FileExistsError:
            continue
        return dest
    raise ValueError("请换一个任务文件名。")

if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("python make.py 本题.json")
    try:print(build(sys.argv[1]))
    except (OSError,ValueError,KeyError) as e:raise SystemExit(str(e))
