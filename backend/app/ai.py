"""Shared local Qwen transport; serialize requests to bound GPU memory."""
import asyncio, json
import httpx
from fastapi import HTTPException
from .config import settings
_gate=asyncio.Semaphore(1)
async def generate(messages, schema=None):
    if schema:
        example={'correctness':3,'clarity':3,'depth':3,'feedback':'Specific constructive feedback.','next_question':'One relevant follow-up question?'}
        messages=[*messages,{'role':'user','content':'Evaluate the candidate answer above. Return JSON using exactly these keys and value types, with your own values: '+json.dumps(example)+'. Scores are integers from 0 to 5. No markdown.'}]
    try:
        async with httpx.AsyncClient(timeout=180) as client:
            async with _gate:
                response=await client.post(settings.ollama_url+'/api/chat',json={'model':settings.ollama_model,'messages':messages,'stream':False,'format':'json' if schema else '', 'options':{'temperature':0.3,'num_ctx':settings.ollama_context,'num_predict':settings.ollama_predict}})
            response.raise_for_status()
            text=response.json()['message']['content'].strip()
            if not text: raise ValueError('Empty response')
            return text
    except (httpx.HTTPError,KeyError,ValueError): raise HTTPException(503,'Ollama could not answer. Check that it is running and the configured model is installed; your last saved answer is unchanged.')
