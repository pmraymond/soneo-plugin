import {test} from "node:test";
import assert from "node:assert/strict";
import {randomBytes,randomUUID} from "node:crypto";
import {serve,tools} from "../worker/index.mjs";

const env={SONEO_SITE_SEED:randomBytes(32).toString("hex")};
const call=(name,args={})=>({jsonrpc:"2.0",id:2,method:"tools/call",params:{name:"soneo_personal_"+name,arguments:args}});
const request=(msg,user)=>new Request("https://example.invalid/mcp",{method:"POST",
  headers:{"content-type":"application/json",...(user?{"oai-authenticated-user-id":user}:{})},body:JSON.stringify(msg)});
test("discovery and notifications never access Soneo",async()=>{
  let count=0;
  const send=()=>{count++;throw Error()};
  const invoke=async msg=>(await serve(request(msg),env,send)).json();
  const discover=await invoke({jsonrpc:"2.0",id:0,method:"server/discover"});
  assert.ok(discover.result.supportedVersions.includes("2026-07-28"));
  assert.deepEqual((await invoke({jsonrpc:"2.0",id:"1",method:"tools/list"})).result.tools,tools);
  assert.equal((await invoke(call("request_authorization"))).result.isError,true);
  const change=call("create_project",{name:"Example"}); delete change.id;
  assert.equal((await serve(request(change,"caller"),env,send)).status,202);
  for (const msg of [call("request_authorization",{user_id:"other"}),call("create_project",{name:" "}),
    call("list_projects",{space:"other"}),call("import_markdown",{project_id:randomUUID(),filename:"../a.md",markdown:"Hi"})]) {
    assert.equal((await (await serve(request(msg,"caller"),env,send)).json()).result.isError,true);
  }
  assert.equal(count,0);
});
test("private key per install and visitor, no key in tool results or HTML",async()=>{
  const calls=[];
  const send=async(url,init)=>{
    calls.push({url,init});
    if(url.endsWith("/pair"))return Response.json({status:"pending",expires_in:300,code:"A".repeat(12),secret:"not-for-output"});
    return Response.json({error:"denied"},{status:403});
  };
  const ask=async(user,settings=env,msg=call("request_authorization"))=>{
    const response=await serve(request(msg,user),settings,send);
    const raw=await response.text();
    assert.ok(!raw.includes(settings.SONEO_SITE_SEED)&&!raw.includes("sns_")&&!raw.includes("not-for-output"));
    return JSON.parse(raw).result;
  };
  assert.equal((await ask("alice")).structuredContent.status,"pending");
  assert.equal((await ask("alice",env,call("list_projects"))).isError,true);
  await ask("bob");
  await ask("alice",{SONEO_SITE_SEED:randomBytes(32).toString("hex")});
  const creds=calls.map(c=>c.init.headers.Authorization);
  assert.equal(new Set(creds).size,3);
  assert.equal(creds[0],creds[1]);
  for(const {url,init} of calls){
    assert.equal(init.redirect,"error");
    assert.equal(new URL(url).origin,"https://api.terava.cn");
    assert.ok(!JSON.stringify(init).includes("alice"));
  }
  assert.equal(calls[0].init.body,"{}");
  assert.equal(JSON.parse(calls[1].init.body).params.name,"soneo_list_projects");
  const home=await (await serve(new Request("https://example.invalid/"),env,send)).text();
  assert.ok(home.includes("Soneo项目助手")&&!home.includes(env.SONEO_SITE_SEED));
});
