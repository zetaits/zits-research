"""Comprueba los 27 flujos desde los extractos públicos guardados. Python 3, sin red."""
from pathlib import Path
import json, csv, zipfile, collections
p = Path(__file__).resolve().parent
recipient = '0x0012a1543c7b2b8b42c8fdfee40a96acf110e3f5'
contract = '0x94d456a424758162298d3b70be68ed9d18659fb9'
def check():
    totals = collections.Counter()
    with zipfile.ZipFile(p/'Extractos.zip') as archive, (p/'Pagos27.csv').open(encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f, delimiter=';'))
        assert len({r['Hash'] for r in rows}) == 27
        for row in rows:
            h = row['Hash']
            data = json.loads(archive.read(h+'.json'))
            tx, rec, moves = (data[key] for key in ['transaction','receipt','internal'])
            assert tx['hash'] == rec['transactionHash'] == h and int(rec['status'],16) == 1
            assert tx['to']==contract and int(tx['value'],16)==0 and len(moves)==3
            received = sum(int(t['value']) for t in moves if t['to']==contract)
            paid = sum(int(t['value']) for t in moves if t['from']==contract and t['to']==recipient)
            tip = sum(int(t['value']) for t in moves if t['from']==contract and t['to']!=recipient)
            assert received == paid + tip
            packed = int(tx['input'][138:202],16)
            reserve, rate = divmod(packed,256)
            assert tip == (received-reserve)*rate//100
            gas = int(rec['effectiveGasPrice'],16)*int(rec['gasUsed'],16)
            eur = (paid-gas)*data['priceEUR']/10**18
            assert abs(eur-float(row['Transferencia al receptor menos gas EUR'].replace(',','.')))<0.00001
            totals[row['UTC'][:7]] += eur
    for month, value in sorted(totals.items()):
        print(month,round(value,2),'EUR')
    print('2026',round(sum(v for k,v in totals.items() if k.startswith('2026')),2),'EUR')
if __name__ == '__main__':
    check()
