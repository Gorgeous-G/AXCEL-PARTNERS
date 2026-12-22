import argparse, json, os, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent
ROLES = ['sourcing','analysis','investment','growth','matching','operation','coo']
def demo(role,d):
    margin=(d['revenue']-d['variable_cost'])/d['revenue']
    profit=d['revenue']-d['variable_cost']-d['fixed_cost']
    repeat=d['repeat_customers']/d['customers']
    stake=d['investment']/(d['pre_money']+d['investment'])
    return {
      'sourcing':f"{d['product']} 기업으로 B2B 제조·유통 고객 검증 대상. 인증 및 고객 계약 확인 필요.",
      'analysis':f"재주문율 {repeat:.0%}. 반복 수요 신호이나 표본이 작아 유지율 일반화 불가. 원가 및 인증 리스크 확인.",
      'investment':f"고객 매출 {d['revenue']:,}원, 지원금 {d['grant']:,}원 별도. 공헌이익률 {margin:.0%}, 지원금 제외 영업손익 {profit:,}원, 신규 투자자 지분 {stake:.0%}. 조건부 검토 권고.",
      'growth':'30일 원가 분석, 60일 고객 인터뷰 및 샘플 검증, 90일 유료 발주 협의. 목표: 원가 10% 절감(가정).',
      'matching':'가상 식품 제조사와 포장재 PoC 제안. 기존 포장 대비 성능 동등 이상, 원가 10% 절감 목표(가정). 실제 매칭 아님.',
      'operation':'30/60/90일 단위 원가표, 인터뷰 기록, 시험성적서 및 발주서 확인. 담당: 기업 대표 및 AI 운영총괄.',
      'coo':f"공헌이익률 {margin:.0%}, 영업손익 {profit:,}원, 투자자 지분 {stake:.0%} 재확인. 인증·원가·고객 검증 우선. 투자 및 PoC는 CEO 승인 대기."
    }[role]
def live(role,d,history):
    prompt=(ROOT/'agents'/f'{role}.md').read_text(encoding='utf-8')
    payload={'model':os.environ.get('OPENAI_MODEL','gpt-4.1-mini'),'input':[{'role':'developer','content':prompt},{'role':'user','content':json.dumps({'company':d,'prior_results':history},ensure_ascii=False)}]}
    req=urllib.request.Request('https://api.openai.com/v1/responses',data=json.dumps(payload).encode(),headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY'],'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=120) as r: result=json.load(r)
    output='\n'.join(c['text'] for item in result.get('output',[]) for c in item.get('content',[]) if c.get('type')=='output_text')
    if not output: raise RuntimeError('No model output')
    return output
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--mode',choices=['demo','live'],default='demo'); ap.add_argument('--input',type=Path,default=ROOT/'examples/startup.json'); ap.add_argument('--output',type=Path); a=ap.parse_args()
    d=json.loads(a.input.read_text(encoding='utf-8'))
    if d['revenue']<=0 or d['customers']<=0 or d['pre_money']+d['investment']<=0: raise ValueError('Invalid denominator')
    if a.mode=='live' and not os.environ.get('OPENAI_API_KEY'): ap.error('OPENAI_API_KEY required')
    history={}
    for role in ROLES: history[role]=demo(role,d) if a.mode=='demo' else live(role,d,history)
    out=a.output or ROOT/'outputs'/('final_report.md' if a.mode=='demo' else 'live_report.md')
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text('# 액셀러레이팅 전략보고서\n\n기업: '+d['name']+'\n\n실행 모드: '+a.mode+' (demo는 규칙 기반 시뮬레이션)\n\n'+'\n\n'.join('## '+k+'\n\n'+v for k,v in history.items())+'\n\n최종 상태: CEO 승인 대기\n',encoding='utf-8')
    print(out)
if __name__=='__main__': main()
