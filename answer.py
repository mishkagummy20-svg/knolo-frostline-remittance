"""Rule-bound answers for the fictional Frostline case, not a general accountant."""
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

NEEDED = {
    'balance': ('invoice_a','invoice_b','remittance','matched_posting','policy'),
    'unapplied': ('unallocated_posting','policy'),
}

def answer(question, evidence):
    roles = NEEDED.get(question)
    if not roles or any(r not in evidence for r in roles):
        return {'status':'unknown','why':'Unsupported question or required source missing.'}
    text = {r:evidence[r]['hit']['excerpt'] for r in roles}
    money = lambda s: Decimal(s.replace(',', ''))
    if question == 'balance':
        a = re.search(r'FL-A-17 is for ([0-9.]+) KGS', text['invoice_a'])
        b = re.search(r'FL-B-29 is for ([0-9.]+) KGS', text['invoice_b'])
        rem = re.search(r'references bank trace ([\w-]+)\. It applies ([0-9.]+) KGS to FL-A-17 and ([0-9.]+) KGS to FL-B-29', text['remittance'])
        bank = re.search(r'credits ([0-9.,]+) KGS\. Its bank trace is ([\w-]+)', text['matched_posting'])
        if not all((a,b,rem,bank)) or rem[1] != bank[2] or money(rem[2])+money(rem[3]) != money(bank[1]):
            return {'status':'unknown','why':'No consistent trace and amount match.'}
        value = {'FL-A-17':str(money(a[1])-money(rem[2])), 'FL-B-29':str(money(b[1])-money(rem[3]))}
    else:
        bank = re.search(r'BK-2 credits ([0-9.,]+) KGS\. No remittance or invoice reference exists in the supplied records',text['unallocated_posting'])
        if not bank:
            return {'status':'unknown','why':'Cannot establish the unapplied posting in this case.'}
        value = {'BK-2_unapplied':str(money(bank[1])), 'invoice_assignment':None}
    return {'status':'supported_in_synthetic_case','currency':'KGS','value':value,
            'evidence':[{'role':r,'locator':text[r].splitlines()[:2], 'receipt':evidence[r]['receipt']} for r in roles]}

if __name__ == '__main__':
    print(json.dumps(answer(sys.argv[1],json.loads(Path(sys.argv[2]).read_text())),indent=2))
