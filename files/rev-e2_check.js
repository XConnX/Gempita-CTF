// returns true for exactly one input
function check(flag) {
  const t = [71,101,109,112,105,116,97,67,84,70,123,99,104,52,114,99,48,100,51,53,95,49,110,95,106,52,118,52,53,99,114,49,112,55,95,101,53,50,57,125];
  if (flag.length !== t.length) return false;
  for (let i=0;i<t.length;i++) if (flag.charCodeAt(i)!==t[i]) return false;
  return true;
}
module.exports = check;
