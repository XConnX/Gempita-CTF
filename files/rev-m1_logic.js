function check(flag) {
  const target = [74,113,118,82,64,68,86,125,17,10,40,34,14,26,48,1,76,179,227,205,233,207,212,199,193,213,172,164,142,179,236,159,178,195,201,50,107,109];
  if (flag.length !== target.length) return false;
  for (let i=0;i<flag.length;i++) if ((flag.charCodeAt(i) ^ ((i*7+13)&0xff)) !== target[i]) return false;
  return true;
}
module.exports = check;