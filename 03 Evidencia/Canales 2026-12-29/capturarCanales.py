import requests,bs4,json,concurrent.futures,zipfile
urls={"precios":"https://sell.amazon.es/precios","fba":"https://sell.amazon.es/logistica-de-amazon","registro":"https://sell.amazon.es/vender-online/guia-de-registro","kdp1":"https://kdp.amazon.com/es_ES/help/topic/G201834340","kdp2":"https://kdp.amazon.com/es_ES/help/topic/G201834330","borme":"https://www.boe.es/diario_borme/txt.php?id=BORME-C-2026-1139","ce":"https://es.support.webuy.com/support/solutions/articles/43000073254--en-cu%C3%A1nto-tiempo-tendr%C3%A9-que-enviar-mis-productos-a-cex-una-vez-haya-realizado-el-pedido-","cept":"https://es.support.webuy.com/support/solutions/articles/43000073245--se-pueden-vender-m%C3%BAltiples-art%C3%ADculos-del-mismo-tipo-","box":"https://papeleriagarrido.es/1362-982866-bic-boligrafo-4-colores-original-recargable-caja-12-ud-3086123233829.html","bic":"https://www.webcartucho.com/boligrafos-multicolor/bic-4-colours-original-caja-12-uds","garr":"https://papeleriagarrido.es/content/1-entrega","prep":"https://fbapinatar.com/","ret":"https://sellercentral.amazon.es/help/hub/reference/external/G200678710?locale=en-ES","pago":"https://sellercentral.amazon.es/help/hub/reference/external/G19321?locale=ca-ES","w":"https://marketplacelearn.walmart.com/guides/Taxes%2520%26%2520payments/Tax%2520information/Tax-classifications-and-documentation","iva":"https://sede.agenciatributaria.gob.es/Sede/iva/calculo-iva-repercutido-clientes/tipos-impositivos-iva.html"}
def fetch(k):
 try:
  r=requests.get(urls[k],timeout=12)
  t=bs4.BeautifulSoup(r.content,'html.parser').get_text(' ',strip=True)
  return f'{r.status_code} {r.url}\n'+t
 except Exception as e:return str(e)
with concurrent.futures.ThreadPoolExecutor(8) as pool, zipfile.ZipFile('FuentesCanales.zip','w',8) as z:
 for k,t in zip(urls,pool.map(fetch,urls)):
  print(k,len(t),t[:3])
  z.writestr(k+'.txt',t)
