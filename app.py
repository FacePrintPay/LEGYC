from fastapi import FastAPI
app=FastAPI(title='LEGYC')
@app.get('/api/health')
def h(): return {'status':'ok','node':'LEGYC'}
