// Run the real page adapter with synthetic responses, without loading the UI.
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const root = path.resolve(process.argv[2], "frontend");
const ts = require(path.join(root, "node_modules/typescript"));
const src = fs.readFileSync(path.join(root, "src/pages/meeting/index.tsx"), "utf8");
const adapter = src.match(/const loadData = async[\s\S]*?\n  };/);
assert(adapter && src.includes("request={loadData}"));
const js = ts.transpileModule(adapter[0], {
  compilerOptions: { target: ts.ScriptTarget.ES2022 },
}).outputText;
const requests = [];
let response;
const load = new Function("queryMeetingPage", js + "\nreturn loadData;")(async args => {
  requests.push(args);
  return response;
});

(async () => {
  response = { data: { records: [{ id: 2 }], totalRow: 11 } };
  assert.deepEqual(await load({ current: 2, pageSize: 5, keyword: "例会" }),
    { data: [{ id: 2 }], success: true, total: 11 });
  assert.deepEqual(requests[0], { pageNum: 2, pageSize: 5, keyword: "例会" });
  response = { data: { records: [], total: 0, totalRow: 11 } };
  assert.deepEqual(await load({ keyword: "" }), { data: [], success: true, total: 0 });
  assert.deepEqual(requests[1], { pageNum: 1, pageSize: 10, keyword: undefined });
  response = { error: true };
  assert.deepEqual(await load({}), { data: [], success: false, total: 0 });
  assert.equal(requests.length, 3);
  const permissions = JSON.parse(fs.readFileSync(path.join(root,
    "../backend/src/main/resources/resources.json"), "utf8")).permissions;
  assert(permissions.some(p => p.api_path?.split(",").includes("POST:/api/meeting/meeting/page")));
  console.log("OK meeting adapter and permission mapping");
})();
