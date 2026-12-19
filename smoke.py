"""Local, deterministic MCP smoke. No model or external services."""
import json
import os
from pathlib import Path
import subprocess
import sys

def main():
    binary, config, output = sys.argv[1:]
    with subprocess.Popen([binary, '--config', config], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=os.environ) as server:
        def call(method, params=None, id=None):
            request = dict(jsonrpc='2.0', method=method)
            if params is not None:
                request['params'] = params
            if id is not None:
                request['id'] = id
            server.stdin.write(json.dumps(request) + '\n')
            server.stdin.flush()
            if id is None:
                return
            for line in server.stdout:
                reply = json.loads(line)
                if reply.get('id') == id:
                    assert 'error' not in reply, reply
                    return reply['result']
            raise RuntimeError('MCP server closed the pipe')
        try:
            call('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'synthetic-smoke','version':'1.0'}}, 1)
            call('notifications/initialized')
            requests = [
                ('invoice_a','FL-A-17',"INV-A"),
                ('invoice_b','FL-B-29',"INV-B"),
                ('remittance','RM-1',"RM-1"),
                ('matched_posting','FROST-TR1',"BK-1"),
                ('unallocated_posting','BK-2',"BK-2"),
                ('policy','POLICY-1',"POLICY-1"),
            ]
            records = {}
            for i,(role, query, expected) in enumerate(requests,2):
                result=call('tools/call',{'name':'knolo_search','arguments':{'query':query,'imageIds':['skills']}},i)
                assert not result.get('isError'), result
                data=result['structuredContent']
                hit=next((h for h in data['hits'] if f'# {expected} ' in h['excerpt']),None)
                assert hit, (query, data)
                assert data['receipts'], data
                records[role]={'query': query, 'hit': hit, 'receipt': data['receipts'][0]['receiptId']}
            Path(output).write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
        finally:
            server.terminate()

if __name__ == '__main__':
    main()
