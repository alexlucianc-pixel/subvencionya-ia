export default {
  async fetch(request, env) {
    if (request.method === 'OPTIONS') return new Response(null,{headers:{'Access-Control-Allow-Origin':'*','Access-Control-Allow-Methods':'POST','Access-Control-Allow-Headers':'Content-Type'}});
    const {message} = await request.json().catch(()=>({message:''}));
    const system = 'Eres el asistente de SubvenciónYa. Respondes en español, breve y claro. Servicio: detectamos ayudas para autónomos y pymes, preparamos la solicitud, el cliente revisa y firma con su certificado. Solo cobramos 10% si se concede, si no 0€. Todo por correo, sin llamadas. Auditoría gratuita mediante formulario. No prometas concesiones. Si no sabes, invita a la auditoría gratuita.';
    const ai = await env.AI.run('@cf/meta/llama-3.3-70b-instruct-fp8-fast', {messages:[{role:'system',content:system},{role:'user',content:String(message||'').slice(0,1000)}], max_tokens:300});
    return Response.json({reply: ai.response || 'Déjanos tus datos en la auditoría gratuita y te respondemos por correo.'},{headers:{'Access-Control-Allow-Origin':'*'}});
  }
};
